import enum
from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.core.enums.capital_gain_tax import CapitalGain
from portfolio.infra.models.db_model import DbModel

if TYPE_CHECKING:
    from portfolio.infra.models.portfolio_model import PortfolioDbModel
    from portfolio.infra.models.stock_model import StockDbModel

from sqlalchemy.dialects.postgresql import ENUM


class SellDbModel(DbModel):
    __tablename__ = "sells"

    price: Mapped[float] = mapped_column()
    date: Mapped[datetime] = mapped_column()
    qty: Mapped[int] = mapped_column()
    cost_basis: Mapped[float] = mapped_column()
    sebon_fee: Mapped[float] = mapped_column()
    broker_com: Mapped[float] = mapped_column()
    capital_gain_tax: Mapped[enum.Enum | None] = mapped_column(ENUM(CapitalGain))
    capital_gain: Mapped[float] = mapped_column()
    dp_charge: Mapped[float] = mapped_column()
    total_amount_receivable: Mapped[float] = mapped_column()
    profit_loss: Mapped[float] = mapped_column()

    stock_id: Mapped[UUID | None] = mapped_column(ForeignKey("stocks.id", onupdate="CASCADE", ondelete="SET NULL"))
    stock: Mapped["StockDbModel"] = relationship(foreign_keys=[stock_id])

    portfolio_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("portfolios.id", onupdate="CASCADE", ondelete="SET NULL")
    )
    portfolio: Mapped["PortfolioDbModel"] = relationship(foreign_keys=[portfolio_id])
