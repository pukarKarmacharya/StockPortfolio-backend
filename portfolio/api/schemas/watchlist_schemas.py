from uuid import UUID

from pydantic import Field

from portfolio.api.schemas.stock_schemas import StockSchema
from portfolio.core.schema import Schema


class CreateWatchlistSchema(Schema):
    name: str = Field(..., description="Watchlist name")


class AddStockToWatchlistSchema(Schema):
    stock_id: UUID = Field(..., description="Stock ID")
    watchlist_id: UUID = Field(..., description="Watchlist ID")


class WatchlistSchema(Schema):
    id: UUID
    name: str


class WatchlistListSchema(Schema):
    data: list[WatchlistSchema]


class WhichWatchlistSchema(Schema):
    watchlist_id: UUID = Field(..., description="Watchlist ID")


class WatchlistStockSchema(Schema):
    stock: StockSchema


class WatchlistStockListSchema(Schema):
    data: list[WatchlistStockSchema]
