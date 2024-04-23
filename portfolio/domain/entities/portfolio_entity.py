from uuid import UUID

from portfolio.core.entity import Entity


class PortfolioEntity(Entity):
    id: UUID
    name: str


class PortfolioListEntity(Entity):
    data: list[PortfolioEntity]
