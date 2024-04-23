from sqlalchemy.orm import Mapped, mapped_column

from portfolio.infra.models.db_model import DbModel


class StockDbModel(DbModel):
    __tablename__ = "stocks"

    symbol: Mapped[str] = mapped_column()
    name: Mapped[str] = mapped_column()
    sector: Mapped[str] = mapped_column()
