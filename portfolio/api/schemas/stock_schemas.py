from datetime import datetime
from uuid import UUID

from pydantic import Field

from portfolio.core.enums.buy_type import BuyType
from portfolio.core.enums.capital_gain_tax import CapitalGain
from portfolio.core.schema import Schema


class CreateStockSchema(Schema):
    symbol: str = Field(..., description="Stock symbol")
    name: str = Field(..., description="Stock name")
    sector: str = Field(..., description="Stock sector")


class BuyStockSchema(Schema):
    paid_price: float = Field(..., description="Stock price")
    date: datetime = Field(..., description="Stock date")
    qty: int = Field(..., description="Stock quantity")
    type: BuyType = Field(..., description="Stock type")
    stock_id: UUID = Field(..., description="Stock id")
    portfolio_id: UUID = Field(..., description="Portfolio id")


class StockSchema(Schema):
    id: UUID
    symbol: str
    name: str
    sector: str


class StockListSchema(Schema):
    data: list[StockSchema]


class BoughtSchema(Schema):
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
    stock: StockSchema


class BoughtListSchema(Schema):
    data: list[BoughtSchema]


class SoldSchema(Schema):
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
    stock: StockSchema


class SoldListSchema(Schema):
    data: list[SoldSchema]


class SellStockSchema(Schema):
    price: float = Field(..., description="Stock price")
    date: datetime = Field(..., description="Stock date")
    qty: int = Field(..., description="Stock quantity")
    capital_gain_tax: CapitalGain = Field(..., description="Stock capital_gain_tax")
    stock_id: UUID = Field(..., description="Stock id")
    portfolio_id: UUID = Field(..., description="Portfolio id")


class TargetStockSchema(Schema):
    target: float = Field(..., description="Stock target")
    stock_id: UUID = Field(..., description="Stock id")
    portfolio_id: UUID = Field(..., description="Portfolio id")


class StopLossStockSchema(Schema):
    risk_reward: float = Field(..., description="Stock stop_loss")
    stock_id: UUID = Field(..., description="Stock id")
    portfolio_id: UUID = Field(..., description="Portfolio id")


class StoplossSchema(Schema):
    id: UUID
    stoploss: float
    stock: StockSchema


class StoplossListSchema(Schema):
    data: list[StoplossSchema]


class BalanceSchema(Schema):
    id: UUID
    symbol: str
    qty: int
    wacc: float
    total: float
    profit_loss: float


class BalanceListSchema(Schema):
    data: list[BalanceSchema]
