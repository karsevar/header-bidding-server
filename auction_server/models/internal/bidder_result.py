from enum import StrEnum

from pydantic import BaseModel, Field

from shared.ortb.response.bid_response import BidResponse


class BidderStatus(StrEnum):
    SUCCESS = "success"
    NO_BID = "no_bid"
    TIMEOUT = "timeout"
    HTTP_ERROR = "http_error"
    INVALID_RESPONSE = "invalid_response"


class BidderResult(BaseModel):
    bidder_id: str
    status: BidderStatus

    latency_ms: float = Field(ge=0)

    response: BidResponse | None = None

    http_status: int | None = None
    error: str | None = None