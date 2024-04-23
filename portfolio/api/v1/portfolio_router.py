from typing import Annotated

from fastapi import APIRouter, Depends
from wireup import Wire

from portfolio.api.schemas.auth_schemas import JWTPayload, SuccessSchema
from portfolio.api.schemas.portfolio_schemas import CreatePortfolioSchema, PortfolioListSchema
from portfolio.controllers.protfolio_controller import PortfolioController
from portfolio.core.api_response import APIResponse
from portfolio.util.jwt import JWTBearer

PortfolioRouter = APIRouter(
    prefix="/portfolio",
    tags=["portfolios"],
)


@PortfolioRouter.post("")
async def create_portfolio(
    input: CreatePortfolioSchema,
    portfolio_controller: Annotated[PortfolioController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SuccessSchema]:
    return await portfolio_controller.create_portfolio(payload, input)


@PortfolioRouter.get("")
async def get_portfolio(
    portfolio_controller: Annotated[PortfolioController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[PortfolioListSchema]:
    return await portfolio_controller.get_portfolio(payload)
