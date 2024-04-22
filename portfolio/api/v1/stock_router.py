from typing import Annotated

from fastapi import APIRouter, Depends
from wireup import Wire

from portfolio.api.schemas.auth_schemas import JWTPayload, SuccessSchema
from portfolio.api.schemas.stock_schemas import CreateStockSchema
from portfolio.controllers.stock_controller import StockController
from portfolio.core.api_response import APIResponse
from portfolio.util.jwt import JWTBearer

StockRouter = APIRouter(
    prefix="/stock",
    tags=["stocks"],
)


@StockRouter.post("")
async def create_stock(
    input: CreateStockSchema,
    stock_controller: Annotated[StockController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SuccessSchema]:
    return await stock_controller.create_stock(payload, input)
