from typing import Self

from pydantic import Field, model_validator

from ...base import ORTBBaseModel
from .seat_bid import SeatBid
from .bid import Bid


class BidResponse(ORTBBaseModel):
    id: str = Field(min_length=1)

    seatbid: list[SeatBid] = Field(default_factory=list)

    bidid: str | None = None
    cur: str = "USD"

    customdata: str | None = None
    nbr: int | None = None


    @model_validator(mode="after")
    def validate_response(self) -> Self:
        if not self.seatbid and self.nbr is None:
            raise ValueError(
                "Response must contain bids or a no-bid reason"
            )
        
        return self

    def get_bids(self) -> list[Bid]:
        return [
            bid for seat in self.seatbid
            for bid in seat.bid
        ]

    def get_first_bid(self) -> Bid:
        return self.seatbid[0].bid