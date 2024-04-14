from abc import abstractmethod

from portfolio.core.db_repo import DbRepo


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
