from typing import Literal

from ...base import ORTBBaseModel
from .publisher import Publisher


class Site(ORTBBaseModel):
    id: str | None = None
    name: str | None = None

    domain: str | None = None
    page: str | None = None
    ref: str | None = None

    cat: list[str] | None = None
    sectioncat: list[str] | None = None
    pagecat: list[str] | None = None

    mobile: Literal[0, 1] | None = None
    privacypolicy: Literal[0, 1] | None = None

    publisher: Publisher | None = None