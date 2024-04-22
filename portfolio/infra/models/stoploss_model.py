from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.infra.models.db_model import DbModel

if TYPE_CHECKING:
    from portfolio.infra.models.portfolio_model import PortfolioDbModel
    from portfolio.infra.models.stock_model import StockDbModel


class StopLossDbModel(DbModel):
    __tablename__ = "stoplosses"

    stoploss: Mapped[float] = mapped_column()

    stock_id: Mapped[UUID | None] = mapped_column(ForeignKey("stocks.id", onupdate="CASCADE", ondelete="SET NULL"))
    stock: Mapped["StockDbModel"] = relationship(foreign_keys=[stock_id])

    portfolio_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("portfolios.id", onupdate="CASCADE", ondelete="SET NULL")
    )
    portfolio: Mapped["PortfolioDbModel"] = relationship(foreign_keys=[portfolio_id])
