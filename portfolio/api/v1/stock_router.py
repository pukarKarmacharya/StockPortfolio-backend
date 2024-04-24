from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends
from wireup import Wire

from portfolio.api.schemas.auth_schemas import JWTPayload, SuccessSchema
from portfolio.api.schemas.stock_schemas import (
    BalanceListSchema,
    BoughtListSchema,
    BuyStockSchema,
    CreateStockSchema,
    SellStockSchema,
    SoldListSchema,
    StockListSchema,
    StoplossListSchema,
    StopLossStockSchema,
    TargetStockSchema,
)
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


@StockRouter.get("")
async def get_stock(
    stock_controller: Annotated[StockController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[StockListSchema]:
    return await stock_controller.get_stock(payload)


@StockRouter.post("/buy")
async def buy_stock(
    input: BuyStockSchema,
    stock_controller: Annotated[StockController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SuccessSchema]:
    return await stock_controller.buy_stock(payload, input)


@StockRouter.post("/sell")
async def sell_stock(
    input: SellStockSchema,
    stock_controller: Annotated[StockController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SuccessSchema]:
    return await stock_controller.sell_stock(payload, input)


@StockRouter.post("/target")
async def set_target(
    input: TargetStockSchema,
    stock_controller: Annotated[StockController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SuccessSchema]:
    return await stock_controller.set_target(payload, input)


@StockRouter.post("/stoploss")
async def predict_stoploss(
    input: StopLossStockSchema,
    stock_controller: Annotated[StockController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SuccessSchema]:
    return await stock_controller.set_stoploss(payload, input)


@StockRouter.get("/nepse")
async def nepse_price(
    stock_controller: Annotated[StockController, Wire()],
) -> None:
    return await stock_controller.nepse_price()


@StockRouter.get("/nepse/{symbol}")
async def nepse_price_by_symbol(
    stock_controller: Annotated[StockController, Wire()],
    symbol: str,
) -> None:
    return await stock_controller.nepse_price_by_symbol(symbol)


@StockRouter.get("/bought/{portfolio_id}")
async def get_bought_stocks_by_portfolio(
    stock_controller: Annotated[StockController, Wire()],
    portfolio_id: UUID,
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[BoughtListSchema]:
    return await stock_controller.get_bought_stocks_by_portfolio(payload, portfolio_id)


@StockRouter.get("/sold/{portfolio_id}")
async def get_sold_stocks_by_portfolio(
    stock_controller: Annotated[StockController, Wire()],
    portfolio_id: UUID,
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SoldListSchema]:
    return await stock_controller.get_sold_stocks_by_portfolio(payload, portfolio_id)


@StockRouter.get("/stoploss/{portfolio_id}")
async def get_stoploss(
    stock_controller: Annotated[StockController, Wire()],
    portfolio_id: UUID,
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[StoplossListSchema]:
    return await stock_controller.get_stoploss(payload, portfolio_id)


@StockRouter.get("/balance/{portfolio_id}")
async def get_balance_by_portfolio(
    stock_controller: Annotated[StockController, Wire()],
    portfolio_id: UUID,
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[BalanceListSchema]:
    return await stock_controller.get_balance_by_portfolio(payload, portfolio_id)


@StockRouter.get("/nepse/history/{symbol}")
async def history_price_by_symbol(
    stock_controller: Annotated[StockController, Wire()],
    symbol: str,
) -> None:
    return await stock_controller.history_price_by_symbol(symbol)
