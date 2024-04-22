from datetime import datetime

from pydantic import Field

from portfolio.core.schema import Schema


class CreateStockSchema(Schema):
    symbol: str = Field(..., description="Stock symbol")
    name: str = Field(..., description="Stock name")
    sector: str = Field(..., description="Stock sector")
    low: float = Field(..., description="Stock low")
    high: float = Field(..., description="Stock high")
    open: float = Field(..., description="Stock open")
    close: float = Field(..., description="Stock close")
    volume: float = Field(..., description="Stock volume")
    date: datetime = Field(..., description="Stock date")
