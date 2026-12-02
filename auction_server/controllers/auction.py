import asyncio
import logging
from tornado import gen
from tornado.ioloop import IOLoop

from pydantic import ValidationError
from redis.exceptions import RedisError
from tornado.httpclient import (
    AsyncHTTPClient,
    HTTPError,
)
from collections import defaultdict

from auction_server.adapters.base import BaseBidderAdapter
from auction_server.adapters.registry import BidderRegistry
from shared.ortb.request.bid_request import BidRequest
from shared.ortb.response.bid_response import BidResponse
from auction_server.auction.evaluator import AuctionEvaluator
from auction_server.services.auction import AuctionService
from auction_server.models.internal.bidder_config import BidderConfig
from shared.ortb.response.bid import Bid
from shared.ortb.response.seat_bid import SeatBid
from auction_server.models.internal.auction_result import WinningBid
from auction_server.models.internal.auction_config import AuctionConfig
from shared.ortb.request.impression import Impression


logger = logging.getLogger(__name__)


class AuctionController:

    def __init__(
        self,
        http_client: AsyncHTTPClient,
        evaluator: AuctionEvaluator,
        config: AuctionConfig,
        auction_service: AuctionService,
    ):
        self.http_client = http_client
        self.evaluator = evaluator
        self.config = config
        self.auction_service = auction_service

    async def request_bid(
        self,
        adapter: BaseBidderAdapter,
        bid_request: BidRequest,
        deadline: float,
    ) -> BidResponse | None:

        remaining = (
            deadline - IOLoop.current().time()
        )

        timeout = min(
            remaining,
            adapter.config.timeout_ms / 1000
        )

        if timeout <= 0:
            return None

        try:
            request = adapter.build_request(
                bid_request,
                timeout,
            )

            response = await self.http_client.fetch(
                request,
                raise_error=False,
            )

            bid_response = adapter.parse_response(response)
            if bid_response is None:
                return None

            requested_ids = {imp.id for imp in bid_request.imp}
            seats = []
            for seat in bid_response.seatbid:
                bids = [bid for bid in seat.bid if bid.impid in requested_ids]
                if bids:
                    seats.append(seat.model_copy(update={"bid": bids}))
            return bid_response.model_copy(update={"seatbid": seats}) if seats else None

        except (
            HTTPError,
            ValidationError,
            ValueError,
            OSError,
        ):
            return None

    async def collect_bids(
        self,
        bidder_requests: dict[str, tuple[BaseBidderAdapter, BidRequest]],
        deadline: float,
    ) -> dict[str, BidResponse]:

        loop = asyncio.get_running_loop()
        requests = {
            bidder_id: loop.create_task(
                self.request_bid(adapter, bid_request, deadline),
            )
            for bidder_id, (adapter, bid_request) in bidder_requests.items()
        }

        iterator = gen.WaitIterator(**requests)

        responses = {}

        while not iterator.done():

            try:
                response = await gen.with_timeout(
                    deadline,
                    iterator.next()
                )

                bidder_id = iterator.current_index

                if response is not None:
                    responses[bidder_id] = response

            except gen.TimeoutError:
                for task in requests.values():
                    task.cancel()
                break

        return responses

    async def run_auction(
        self,
        bid_request: BidRequest,
    ) -> BidResponse | None:

        if bid_request.app is None or not bid_request.app.id:
            return None

        if len(bid_request.imp) != 1:
            return None

        impression = bid_request.imp[0]

        if not impression.tagid:
            return None

        app_id = bid_request.app.id
        placement_id = impression.tagid

        # Calculate auction deadline.
        timeout_ms = min(
            bid_request.tmax or self.config.default_timeout_ms,
            self.config.max_timeout_ms,
        )

        budget = (
            timeout_ms - self.config.response_buffer_ms
        ) / 1000

        if budget <= 0:
            return None

        deadline = IOLoop.current().time() + budget

        # Resolve bidder configurations from Redis.
        try:
            async with asyncio.timeout(budget):
                resolved_configs = (
                    await self.auction_service.resolve_bidders(
                        app_id,
                        placement_id,
                    )
                )

        except (TimeoutError, RedisError, ValidationError) as exc:
            logger.warning(
                "Auction bidder configuration lookup failed: %s",
                type(exc).__name__,
            )
            return None

        if not resolved_configs:
            return None

        # Validate currency and resolve the placement bid floor.
        placement_config = resolved_configs[0]

        if impression.bidfloorcur != placement_config.currency:
            return None

        priced_imp = impression.model_copy(update={
            "bidfloor": max(
                impression.bidfloor,
                placement_config.bidfloor,
            ),
        })

        # Construct bidder-specific requests.
        bidder_requests = {}

        for config in resolved_configs:

            adapter = BidderRegistry.create_adapter(
                BidderConfig(
                    id=config.bidder_id,
                    name=config.bidder_id,
                    adapter=config.adapter,
                    endpoint=config.endpoint,
                    ortb_version=config.ortb_version,
                    timeout_ms=config.timeout_ms,
                    params={"app_id": config.app_id},
                )
            )

            request = bid_request.model_copy(deep=True)

            request.app.id = config.app_id

            request.imp = [
                priced_imp.model_copy(
                    deep=True,
                    update={
                        "tagid": config.placement_id,
                    },
                )
            ]

            bidder_requests[config.bidder_id] = (
                adapter,
                request,
            )

        # Execute concurrent bidder requests.
        responses = await self.collect_bids(
            bidder_requests,
            deadline,
        )

        if not responses:
            return None

        # Evaluate bids against the original impression
        # with the resolved bid floor.
        evaluation_request = bid_request.model_copy(update={
            "imp": [priced_imp],
        })

        winners = self.evaluator.evaluate(
            evaluation_request,
            responses,
        )

        if not winners:
            return None

        return self.build_bid_response(
            bid_request,
            winners,
        )
        

    def build_bid_response(
        self,
        bid_request: BidRequest,
        winners: list[WinningBid],
    ) -> BidResponse:

        grouped_bids: dict[
            tuple[str, str | None],
            list[Bid],
        ] = defaultdict(list)

        for winner in winners:

            key = (
                winner.bidder_id,
                winner.seat,
            )

            bid = winner.bid.model_copy(
                update={
                    "price": winner.clearing_price
                }
            )

            grouped_bids[key].append(bid)

        seatbids = [
            SeatBid(
                seat=seat or bidder_id,
                bid=bids,
            )
            for (bidder_id, seat), bids
            in grouped_bids.items()
        ]

        return BidResponse(
            id=bid_request.id,
            cur="USD",
            seatbid=seatbids,
        )
