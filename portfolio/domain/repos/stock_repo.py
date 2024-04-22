from abc import abstractmethod
from datetime import datetime
from uuid import UUID

from portfolio.core.db_repo import DbRepo


class StockRepo(DbRepo):
    @abstractmethod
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
        """
        Create stock

        Args:
            symbol (str): stock symbol
            sector (str): stock sector
            name (str): stock name
            low (float): stock low
            high (float): stock high
            open (float): stock open
            close (float): stock close
            volume (float): stock volume
            date (datetime): stock date
        """
