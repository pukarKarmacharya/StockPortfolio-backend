from datetime import datetime

from sqlalchemy.orm import Mapped, mapped_column

from portfolio.infra.models.db_model import DbModel


class StockDbModel(DbModel):
    __tablename__ = "stocks"

    symbol: Mapped[str] = mapped_column()
    name: Mapped[str] = mapped_column()
    sector: Mapped[str] = mapped_column()
    low: Mapped[float] = mapped_column()
    high: Mapped[float] = mapped_column()
    open: Mapped[float] = mapped_column()
    close: Mapped[float] = mapped_column()
    volume: Mapped[float] = mapped_column()
    date: Mapped[datetime] = mapped_column()
