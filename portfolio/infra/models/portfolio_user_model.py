from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.infra.models.db_model import DbModel

if TYPE_CHECKING:
    from portfolio.infra.models.portfolio_model import PortfolioDbModel
    from portfolio.infra.models.user_model import UserDbModel


class UserPortfolioDbModel(DbModel):
    __tablename__ = "user_portfolios"

    portfolio_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("portfolios.id", onupdate="CASCADE", ondelete="SET NULL")
    )
    portfolio: Mapped["PortfolioDbModel"] = relationship(foreign_keys=[portfolio_id])
    user_id: Mapped[UUID | None] = mapped_column(ForeignKey("users.id", onupdate="CASCADE", ondelete="SET NULL"))
    user: Mapped["UserDbModel"] = relationship(foreign_keys=[user_id])
