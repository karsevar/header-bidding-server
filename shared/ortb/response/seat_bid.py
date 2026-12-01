from typing import Literal 

from pydantic import Field

from ...base import ORTBBaseModel
from .bid import Bid


class SeatBid(ORTBBaseModel):
    bid: list[Bid] = Field(min_length=1)
    seat: str | None = None

    group: Literal[0, 1] = 0