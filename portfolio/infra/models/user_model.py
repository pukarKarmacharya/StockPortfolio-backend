from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column

from portfolio.infra.models.db_model import DbModel

if TYPE_CHECKING:
    pass


class UserDbModel(DbModel):
    __tablename__ = "users"

    email: Mapped[str | None] = mapped_column(unique=True, index=True)
    phone: Mapped[str] = mapped_column(unique=True, index=True)
    username: Mapped[str] = mapped_column(unique=True, index=True)
    first_name: Mapped[str] = mapped_column()
    last_name: Mapped[str] = mapped_column()
    password: Mapped[str] = mapped_column()
    telephone: Mapped[str | None] = mapped_column()

    is_verified: Mapped[bool] = mapped_column(default=False, server_default="f")

    # portfolios: Mapped[list["PortfolioDbModel"]] = relationship(
    #     secondary=UserPortfolioDbModel.__table__, back_populates="users"
    # )
