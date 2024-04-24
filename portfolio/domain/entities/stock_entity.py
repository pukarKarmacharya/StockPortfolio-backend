from datetime import datetime
from uuid import UUID

from portfolio.core.entity import Entity
from portfolio.core.enums.buy_type import BuyType


class StockEntity(Entity):
    id: UUID
    symbol: str
    name: str
    sector: str


class StockListEntity(Entity):
    data: list[StockEntity]


class BoughtEntity(Entity):
    id: UUID
    paid_price: float
    date: datetime
    qty: int
    cost_basis: float
    sebon_fee: float
    broker_com: float
    dp_charge: float
    total: float
    wacc: float
    type: BuyType
    stock: StockEntity


class BoughtListEntity(Entity):
    data: list[BoughtEntity]


class SoldEntity(Entity):
    id: UUID
    price: float
    date: datetime
    qty: int
    cost_basis: float
    sebon_fee: float
    broker_com: float
    capital_gain: float
    dp_charge: float
    total_amount_receivable: float
    profit_loss: float
    stock: StockEntity


class SoldListEntity(Entity):
    data: list[SoldEntity]


class BalanceEntity(Entity):
    id: UUID
    symbol: str
    qty: int
    wacc: float
    total: float
    profit_loss: float


class BalanceListEntity(Entity):
    data: list[BalanceEntity]


class StoplossEntity(Entity):
    id: UUID
    stoploss: float
    stock: StockEntity


class StoplossListEntity(Entity):
    data: list[StoplossEntity]
