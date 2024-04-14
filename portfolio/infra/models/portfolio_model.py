from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.infra.models.db_model import DbModel
from portfolio.infra.models.user_model import UserDbModel

if TYPE_CHECKING:
    pass


class PortfolioDbModel(DbModel):
    __tablename__ = "portfolios"

    name: Mapped[str] = mapped_column()

    # users: Mapped[list["UserDbModel"]] = relationship(secondary=UserPortfolioDbModel.__table__, back_populates="users")
    owner_id: Mapped[UUID | None] = mapped_column(ForeignKey("users.id", onupdate="CASCADE", ondelete="SET NULL"))
    owner: Mapped[UserDbModel] = relationship(
        foreign_keys=[owner_id],
    )
