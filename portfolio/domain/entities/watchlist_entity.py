from uuid import UUID

from portfolio.core.entity import Entity
from portfolio.domain.entities.stock_entity import StockEntity


class WatchlistEntity(Entity):
    id: UUID
    name: str


class WatchlistListEntity(Entity):
    data: list[WatchlistEntity]


class WatchlistStockEntity(Entity):
    stock: StockEntity


class WatchlistStockListEntity(Entity):
    data: list[WatchlistStockEntity]
