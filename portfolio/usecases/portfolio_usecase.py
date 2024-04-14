from fastapi import status

from portfolio.api.schemas.auth_schemas import JWTPayload
from portfolio.api.schemas.portfolio_schemas import CreatePortfolioSchema
from portfolio.core.exceptions.api_exception import api_exception
from portfolio.domain.repos.portfolio_repo import PortfolioRepo


class PortfolioUsecase:
    def __init__(self, portfolio_repo: PortfolioRepo) -> None:
        self.portfolio_repo = portfolio_repo

    async def create_portfolio(self, payload: JWTPayload, input: CreatePortfolioSchema) -> None:
        try:
            await self.portfolio_repo.create_portfolio(payload.user_id, **input.model_dump())
        except Exception as e:
            raise api_exception(
                "Unable to create portfolio due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )
