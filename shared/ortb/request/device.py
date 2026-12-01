from typing import Literal

from ...base import ORTBBaseModel
from .geo import Geo


class Device(ORTBBaseModel):
    ua: str | None = None
    geo: Geo | None = None

    dnt: Literal[0, 1] | None = None
    lmt: Literal[0, 1] | None = None

    ip: str | None = None
    ipv6: str | None = None

    devicetype: int | None = None

    make: str | None = None
    model: str | None = None

    os: str | None = None
    osv: str | None = None
    hwv: str | None = None

    h: int | None = None
    w: int | None = None
    ppi: int | None = None
    pxratio: float | None = None

    js: Literal[0, 1] | None = None

    language: str | None = None
    carrier: str | None = None
    mccmnc: str | None = None
    connectiontype: int | None = None

    ifa: str | None = None