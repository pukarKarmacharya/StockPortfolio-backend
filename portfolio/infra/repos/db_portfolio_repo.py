from typing import override

from portfolio.domain.repos.portfolio_repo import PortfolioRepo
from portfolio.infra.models.portfolio_model import PortfolioDbModel
from portfolio.infra.models.portfolio_user_model import UserPortfolioDbModel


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
            )
            session.add(portfolio)
            await session.commit()
            session.add(
                UserPortfolioDbModel(
                    user_id=user_id,
                    portfolio_id=portfolio.id,
                )
            )
            await session.commit()
