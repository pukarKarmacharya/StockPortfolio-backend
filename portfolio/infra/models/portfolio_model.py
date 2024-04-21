from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.infra.models.db_model import DbModel
from portfolio.infra.models.portfolio_user_model import UserPortfolioDbModel
from portfolio.infra.models.user_model import UserDbModel


class PortfolioDbModel(DbModel):
    __tablename__ = "portfolios"

    name: Mapped[str] = mapped_column()

    users: Mapped[list["UserDbModel"]] = relationship(
        secondary=UserPortfolioDbModel.__table__, back_populates="portfolios"
    )
