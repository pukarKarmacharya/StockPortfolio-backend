from typing import override

from portfolio.domain.repos.portfolio_repo import PortfolioRepo
from portfolio.infra.models.portfolio_model import PortfolioDbModel


class DbPortfolioRepo(PortfolioRepo):
    @override
    async def create_portfolio(
        self,
        user_id: str,
        name: str,
    ) -> None:
        async with self.session() as session:
            portfolio = PortfolioDbModel(
                name=name,
                owner_id=user_id,
            )
            session.add(portfolio)
            await session.commit()
