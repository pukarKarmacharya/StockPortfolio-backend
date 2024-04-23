from uuid import UUID

from pydantic import Field

from portfolio.core.schema import Schema


class CreatePortfolioSchema(Schema):
    name: str = Field(..., description="")


class PortfolioSchema(Schema):
    id: UUID
    name: str


class PortfolioListSchema(Schema):
    data: list[PortfolioSchema]
