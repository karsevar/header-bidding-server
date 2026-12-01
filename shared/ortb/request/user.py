from ...base import ORTBBaseModel
from .geo import Geo


class User(ORTBBaseModel):
    id: str | None = None
    buyeruid: str | None = None

    yob: int | None = None
    gender: str | None = None
    keywords: str | None = None

    customdata: str | None = None
    geo: Geo | None = None