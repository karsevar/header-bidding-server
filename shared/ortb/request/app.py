from typing import Literal 

from ...base import ORTBBaseModel 
from .publisher import Publisher


class App(ORTBBaseModel):
    id: str | None = None
    name: str | None = None

    bundle: str | None = None
    domain: str | None = None
    storeurl: str | None = None

    cat: list[str] | None = None
    sectioncat: list[str] | None = None
    pagecat: list[str] | None = None

    ver: str | None = None
    privacypolicy: Literal[0, 1] | None = None
    paid: Literal[0, 1] | None = None

    publisher: Publisher | None = None