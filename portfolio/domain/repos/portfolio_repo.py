from abc import abstractmethod
from uuid import UUID

from portfolio.core.db_repo import DbRepo
from portfolio.domain.entities.portfolio_entity import PortfolioListEntity


class PortfolioRepo(DbRepo):
    @abstractmethod
    async def create_portfolio(
        self,
        user_id: str,
        name: str,
    ) -> None:
        """
        Create portfolio

        Args:
        - name (str): The name of the portfolio.
        """

    @abstractmethod
    async def get_portfolio(self, user_id: UUID) -> PortfolioListEntity:
        """
        Get portfolio

        Args:
        - user_id (str): The user id of the portfolio.
        """
