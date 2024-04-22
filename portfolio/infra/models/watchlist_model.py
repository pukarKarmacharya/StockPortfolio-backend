from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.infra.models.db_model import DbModel
from portfolio.infra.models.user_model import UserDbModel
from portfolio.infra.models.watchlist_user_model import UserWatchlistDbModel


class WatchlistDbModel(DbModel):
    __tablename__ = "watchlists"

    name: Mapped[str] = mapped_column()

    users: Mapped[list["UserDbModel"]] = relationship(
        secondary=UserWatchlistDbModel.__table__, back_populates="watchlists"
    )
