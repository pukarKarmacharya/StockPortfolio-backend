from datetime import datetime
from typing import override
from uuid import UUID

from portfolio.domain.repos.stock_repo import StockRepo
from portfolio.infra.models.stock_model import StockDbModel


class DbStockRepo(StockRepo):
    @override
    async def create_stock(
        self,
        user_id: UUID,
        symbol: str,
        name: str,
        sector: str,
        low: float,
        high: float,
        open: float,
        close: float,
        volume: float,
        date: datetime,
    ) -> None:
        async with self.session() as session:
            stock = StockDbModel(
                symbol=symbol,
                name=name,
                sector=sector,
                low=low,
                high=high,
                open=open,
                close=close,
                volume=volume,
                date=date,
            )
            session.add(stock)
            await session.commit()
