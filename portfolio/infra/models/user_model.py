from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.infra.models.db_model import DbModel
from portfolio.infra.models.portfolio_user_model import UserPortfolioDbModel
from portfolio.infra.models.question_user_model import UserQuestionDbModel
from portfolio.infra.models.watchlist_user_model import UserWatchlistDbModel

if TYPE_CHECKING:
    from portfolio.infra.models.portfolio_model import PortfolioDbModel
    from portfolio.infra.models.question_model import QuestionDbModel
    from portfolio.infra.models.watchlist_model import WatchlistDbModel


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

    portfolios: Mapped[list["PortfolioDbModel"]] = relationship(
        secondary=UserPortfolioDbModel.__table__, back_populates="users"
    )

    questions: Mapped[list["QuestionDbModel"]] = relationship(
        secondary=UserQuestionDbModel.__table__, back_populates="users"
    )

    watchlists: Mapped[list["WatchlistDbModel"]] = relationship(
        secondary=UserWatchlistDbModel.__table__, back_populates="users"
    )
