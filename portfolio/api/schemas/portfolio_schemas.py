from pydantic import Field

from portfolio.core.schema import Schema


class CreatePortfolioSchema(Schema):
    name: str = Field(..., description="")
