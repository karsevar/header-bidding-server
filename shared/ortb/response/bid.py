from pydantic import Field

from ...base import ORTBBaseModel


class Bid(ORTBBaseModel):
    id: str = Field(min_length=1)
    impid: str = Field(min_length=1)

    price: float = Field(ge=0)

    #Notification URLS
    nurl: str | None = None
    burl: str | None = None
    lurl: str | None = None

    # Creative information
    adm: str | None = None
    adid: str | None = None
    adomain: list[str] | None = None
    bundle: str | None = None
    iurl: str | None = None

    cid: str | None = None
    crid: str | None = None
    tactic: str | None = None

    cat: list[str] | None = None
    attr: list[int] | None = None

    api: int | None = None
    protocol: int | None = None
    qagmediarating: int | None = None

    dealid: str | None = None

    w: int | None = None
    h: int | None = None
    wratio: int | None = None
    hratio: int | None = None

    exp: int | None = None