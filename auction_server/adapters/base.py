from abc import ABC, abstractmethod

from tornado.httpclient import HTTPRequest, HTTPResponse

from shared.ortb.request.bid_request import BidRequest
from shared.ortb.response.bid_response import BidResponse
from auction_server.models.internal.bidder_config import BidderConfig


class BaseBidderAdapter(ABC):
    
    def __init__(self, config: BidderConfig):
        self.config = config

    @abstractmethod
    def build_request(
        self,
        bid_request: BidRequest,
        timeout: float,
    ) -> HTTPRequest:
        pass

    @abstractmethod
    def parse_response(
        self,
        response: HTTPResponse,
    ) -> BidResponse | None:
        pass