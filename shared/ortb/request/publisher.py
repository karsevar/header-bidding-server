from ...base import ORTBBaseModel


class Publisher(ORTBBaseModel):
    id: str | None = None
    name: str | None = None
    cat: list[str] | None = None
    domain: str | None = None