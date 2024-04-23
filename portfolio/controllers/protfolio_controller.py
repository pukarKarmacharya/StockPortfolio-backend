from portfolio.api.schemas.auth_schemas import JWTPayload, SuccessSchema
from portfolio.api.schemas.portfolio_schemas import CreatePortfolioSchema, PortfolioListSchema
from portfolio.core.api_response import APIResponse, api_response
from portfolio.usecases.portfolio_usecase import PortfolioUsecase


class PortfolioController:
    def __init__(self, portfolio_usecase: PortfolioUsecase) -> None:
        self.portfolio_usecase = portfolio_usecase

    async def create_portfolio(self, payload: JWTPayload, input: CreatePortfolioSchema) -> APIResponse[SuccessSchema]:
        await self.portfolio_usecase.create_portfolio(payload, input)
        return api_response(SuccessSchema(message="Portfolio created successfully."))

    async def get_portfolio(self, payload: JWTPayload) -> APIResponse[PortfolioListSchema]:
        portfolio = await self.portfolio_usecase.get_portfolio(payload)
        return api_response(portfolio)
