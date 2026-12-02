from pydantic import BaseModel, Field

from shared.ortb.response.bid import Bid
from .bidder_result import BidderResult


class WinningBid(BaseModel):
    bidder_id: str
    seat: str | None = None
    currency: str

    bid: Bid
    clearing_price: float = Field(ge=0)


class AuctionResult(BaseModel):
    auction_id: str

    duration_ms: float = Field(ge=0)

    bidder_results: list[BidderResult] = Field(
        default_factory=list
    )

    winning_bids: list[WinningBid] = Field(
        default_factory=list
    )