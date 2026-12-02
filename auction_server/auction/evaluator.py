from shared.ortb.request.bid_request import BidRequest
from shared.ortb.response.bid_response import BidResponse
from auction_server.models.internal.auction_result import WinningBid


class AuctionEvaluator:

    def evaluate(
        self,
        request: BidRequest,
        responses: dict[str, BidResponse],
    ) -> list[WinningBid]:

        winners = {}

        impressions = {
            imp.id: imp
            for imp in request.imp
        }

        for bidder_id, response in responses.items():

            if response.id != request.id:
                continue

            # Initially support USD only.
            if response.cur != "USD":
                continue

            for seatbid in response.seatbid:

                # Grouped bids aren't supported yet.
                if seatbid.group == 1:
                    continue

                for bid in seatbid.bid:

                    imp = impressions.get(
                        bid.impid
                    )

                    if imp is None:
                        continue

                    if imp.bidfloorcur != "USD":
                        continue

                    if bid.price < imp.bidfloor:
                        continue

                    current_winner = winners.get(
                        bid.impid
                    )

                    if (
                        current_winner is None
                        or bid.price >
                        current_winner.bid.price
                    ):
                        winners[bid.impid] = WinningBid(
                            bidder_id=bidder_id,
                            seat=seatbid.seat,
                            currency=response.cur,
                            bid=bid,
                            clearing_price=bid.price,
                        )

        return list(winners.values())