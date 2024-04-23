from abc import abstractmethod
from uuid import UUID

from portfolio.core.db_repo import DbRepo
from portfolio.domain.entities.watchlist_entity import WatchlistListEntity, WatchlistStockListEntity


class WatchlistRepo(DbRepo):
    @abstractmethod
    async def create_watchlist(self, user_id: UUID, name: str) -> None:
        """
        Create watchlist

        Args:
            name (str): watchlist name
        """

    @abstractmethod
    async def get_watchlist(self, user_id: UUID) -> WatchlistListEntity:
        """
        Get watchlist

        Args:
            user_id (UUID): user id
        """

    @abstractmethod
    async def add_to_watchlist(self, user_id: UUID, watchlist_id: UUID, stock_id: UUID) -> None:
        """
        Add stock to watchlist

        Args:
            user_id (UUID): user id
            watchlist_id (UUID): watchlist id
            stock_id (UUID): stock id
        """

    @abstractmethod
    async def get_watchlist_stocks(self, user_id: UUID, watchlist_id: UUID) -> WatchlistStockListEntity:
        """
        Get watchlist stocks

        Args:
            user_id (UUID): user id
            watchlist_id (UUID): watchlist id
        """
