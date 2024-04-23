from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.infra.models.db_model import DbModel

if TYPE_CHECKING:
    from portfolio.infra.models.stock_model import StockDbModel
    from portfolio.infra.models.user_model import UserDbModel
    from portfolio.infra.models.watchlist_model import WatchlistDbModel


class UserWatchlistDbModel(DbModel):
    __tablename__ = "user_watchlists"

    watchlist_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("watchlists.id", onupdate="CASCADE", ondelete="SET NULL")
    )
    watchlist: Mapped["WatchlistDbModel"] = relationship(foreign_keys=[watchlist_id])

    stock_id: Mapped[UUID | None] = mapped_column(ForeignKey("stocks.id", onupdate="CASCADE", ondelete="SET NULL"))
    stock: Mapped["StockDbModel"] = relationship(foreign_keys=[stock_id])

    user_id: Mapped[UUID | None] = mapped_column(ForeignKey("users.id", onupdate="CASCADE", ondelete="SET NULL"))
    user: Mapped["UserDbModel"] = relationship(foreign_keys=[user_id])
