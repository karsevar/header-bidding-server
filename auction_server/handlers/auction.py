from pydantic import ValidationError
from tornado.web import RequestHandler

from shared.ortb.request.bid_request import BidRequest
from auction_server.controllers.auction import AuctionController


class AuctionHandler(RequestHandler):

    def initialize(
        self,
        controller: AuctionController,
    ):
        self.controller = controller

    async def post(self):

        try:
            bid_request = (
                BidRequest.model_validate_json(
                    self.request.body
                )
            )

        except ValidationError:
            self.set_status(400)
            self.finish({
                "error": "Invalid bid request"
            })
            return

        bid_response = await (
            self.controller.run_auction(
                bid_request
            )
        )

        if bid_response is None:
            self.set_status(204)
            self.finish()
            return

        self.set_header(
            "Content-Type",
            "application/json",
        )

        self.finish(
            bid_response.model_dump_json(
                exclude_none=True
            )
        )