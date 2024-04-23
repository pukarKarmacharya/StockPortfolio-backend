from typing import override
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import contains_eager

from portfolio.domain.entities.portfolio_entity import PortfolioEntity, PortfolioListEntity
from portfolio.domain.repos.portfolio_repo import PortfolioRepo
from portfolio.infra.models.portfolio_model import PortfolioDbModel
from portfolio.infra.models.portfolio_user_model import UserPortfolioDbModel
from portfolio.infra.models.user_model import UserDbModel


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

    @override
    async def get_portfolio(self, user_id: UUID) -> PortfolioListEntity:
        async with self.session() as session:
            query = (
                select(PortfolioDbModel)
                .join(PortfolioDbModel.users, isouter=True)
                .options(contains_eager(PortfolioDbModel.users))
                .filter(UserDbModel.id == user_id)
            )
            result = (await session.scalars(query)).unique()
            return PortfolioListEntity(
                data=[PortfolioEntity.model_validate(portfolio, from_attributes=True) for portfolio in result]
            )
