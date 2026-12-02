from tornado.httpclient import HTTPRequest, HTTPResponse

from shared.ortb.request.bid_request import BidRequest
from shared.ortb.response.bid_response import BidResponse

from .base import BaseBidderAdapter


class OpenRTBAdapter(BaseBidderAdapter):

    def build_request(
        self,
        bid_request: BidRequest,
        timeout: float,
    ) -> HTTPRequest:
        return HTTPRequest(
            url=self.config.endpoint,
            method="POST",
            headers={
                "Content-Type": "application/json",
                "x-openrtb-version": self.config.ortb_version,
            },
            body=bid_request.model_dump_json(
                exclude_none=True
            ),
            request_timeout=timeout,
            connect_timeout=min(timeout, 0.05),
            follow_redirects=False,
        )

    
    def parse_response(
        self,
        response: HTTPResponse,
    ) -> BidResponse | None:
        if response.code == 204:
            return None

        if response.code != 200:
            raise ValueError(
                f"Unexpected state: {response.code}"
            )

        return BidResponse.model_validate_json(
            response.body
        )