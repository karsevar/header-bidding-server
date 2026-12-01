from typing import Literal, Self

from pydantic import Field, model_validator

from ...base import ORTBBaseModel

from .impression import Impression
from .app import App
from .site import Site
from .device import Device
from .user import User
from .regulations import Regs


class BidRequest(ORTBBaseModel):
    id: str = Field(min_length=1)
    imp: list[Impression] = Field(min_length=1)

    app: App | None = None
    site: Site | None = None

    device: Device | None = None
    user: User | None = None
    regs: Regs | None = None

    test: Literal[0, 1] = 0

    at: int = 2
    tmax: int | None = Field(default=None, gt=0)

    wseat: list[str] | None = None
    bseat: list[str] | None = None

    allimps: Literal[0, 1] = 0

    cur: list[str] | None = None
    wlang: list[str] | None = None

    bcat: list[str] | None = None
    badv: list[str] | None = None
    bapp: list[str] | None = None


    @model_validator(mode="after")
    def validate_request(self) -> Self:
        if self.app is not None and self.site is not None:
            raise ValueError(
                "Request cannot contain both app and site"
            )

        impression_ids = [imp.id for imp in self.imp]

        if len(impression_ids) != len(set(impression_ids)):
            raise ValueError(
                "Impression IDs must be unique"
            )

        return self