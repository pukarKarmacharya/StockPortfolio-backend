import enum
from datetime import datetime
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import ENUM
from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.core.enums.buy_type import BuyType
from portfolio.infra.models.db_model import DbModel
from portfolio.infra.models.portfolio_model import PortfolioDbModel
from portfolio.infra.models.stock_model import StockDbModel


class BuyDbModel(DbModel):
    __tablename__ = "buys"

    paid_price: Mapped[float] = mapped_column()
    date: Mapped[datetime] = mapped_column()
    qty: Mapped[int] = mapped_column()
    cost_basis: Mapped[float] = mapped_column()
    sebon_fee: Mapped[float] = mapped_column()
    broker_com: Mapped[float] = mapped_column()
    dp_charge: Mapped[float] = mapped_column()
    total: Mapped[float] = mapped_column()
    wacc: Mapped[float] = mapped_column()

    type: Mapped[enum.Enum] = mapped_column(ENUM(BuyType))

    stock_id: Mapped[UUID | None] = mapped_column(ForeignKey("stocks.id", onupdate="CASCADE", ondelete="SET NULL"))
    stock: Mapped["StockDbModel"] = relationship(foreign_keys=[stock_id])

    portfolio_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("portfolios.id", onupdate="CASCADE", ondelete="SET NULL")
    )
    portfolio: Mapped["PortfolioDbModel"] = relationship(foreign_keys=[portfolio_id])
