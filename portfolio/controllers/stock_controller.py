from http.client import HTTPException
from uuid import UUID

import httpx
from fastapi import status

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
from portfolio.core.api_response import APIResponse, api_response
from portfolio.core.exceptions.api_exception import api_exception
from portfolio.usecases.stock_usecase import StockUsecase


class StockController:
    def __init__(self, stock_usecase: StockUsecase) -> None:
        self.stock_usecase = stock_usecase

    async def create_stock(self, payload: JWTPayload, input: CreateStockSchema) -> APIResponse[SuccessSchema]:
        await self.stock_usecase.create_stock(payload, input)
        return api_response(SuccessSchema(message="Stock created successfully."))

    async def buy_stock(self, payload: JWTPayload, input: BuyStockSchema) -> APIResponse[SuccessSchema]:
        await self.stock_usecase.buy_stock(payload, input)
        return api_response(SuccessSchema(message="Stock bought successfully."))

    async def sell_stock(self, payload: JWTPayload, input: SellStockSchema) -> APIResponse[SuccessSchema]:
        await self.stock_usecase.sell_stock(payload, input)
        return api_response(SuccessSchema(message="Stock sold successfully."))

    async def set_target(self, payload: JWTPayload, input: TargetStockSchema) -> APIResponse[SuccessSchema]:
        await self.stock_usecase.set_target(payload, input)
        return api_response(SuccessSchema(message="Stock target set successfully."))

    async def set_stoploss(self, payload: JWTPayload, input: StopLossStockSchema) -> APIResponse[SuccessSchema]:
        await self.stock_usecase.set_stoploss(payload, input)
        return api_response(SuccessSchema(message="Stock stoploss set successfully."))

    async def get_stock(self, payload: JWTPayload) -> APIResponse[StockListSchema]:
        stock = await self.stock_usecase.get_stock(payload)
        return api_response(stock)

    async def nepse_price(self):
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get("https://the-value-crew.github.io/nepse-api/data/date/latest.json")
                response.raise_for_status()
                data = response.json()
                if "data" not in data or not data["data"]:
                    raise HTTPException(status_code=500, detail="Invalid response from external API")
                return {"status": "success", "data": data}
            except httpx.HTTPError as e:
                raise HTTPException(status_code=e.response.status_code, detail=str(e))

    async def nepse_price_by_symbol(self, symbol: str):
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get("https://the-value-crew.github.io/nepse-api/data/date/latest.json")
                response.raise_for_status()
                data = response.json()["data"]
                for company_data in data:
                    if company_data["company"]["code"] == symbol.upper():
                        return {"status": "success", "data": company_data}
                raise api_exception(
                    "Symbol not found.",
                    status_code=status.HTTP_404_NOT_FOUND,
                )
            except httpx.HTTPError as e:
                raise HTTPException(status_code=e.response.status_code, detail=str(e))

    async def history_price_by_symbol(self, symbol: str):
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"https://the-value-crew.github.io/nepse-api/data/company/{symbol.upper()}.json"
                )
                response.raise_for_status()
                data = response.json()
                return {"status": "success", "data": data}
            except httpx.HTTPError as e:
                raise HTTPException(status_code=e.response.status_code, detail=str(e))

    async def get_bought_stocks_by_portfolio(
        self, payload: JWTPayload, portfolio_id: UUID
    ) -> APIResponse[BoughtListSchema]:
        bought_stocks = await self.stock_usecase.get_bought_stocks_by_portfolio(payload, portfolio_id)
        return api_response(bought_stocks)

    async def get_sold_stocks_by_portfolio(
        self, payload: JWTPayload, portfolio_id: UUID
    ) -> APIResponse[SoldListSchema]:
        sold_stocks = await self.stock_usecase.get_sold_stocks_by_portfolio(payload, portfolio_id)
        return api_response(sold_stocks)

    async def get_stoploss(self, payload: JWTPayload, portfolio_id: UUID) -> APIResponse[StoplossListSchema]:
        stoploss = await self.stock_usecase.get_stoploss(payload, portfolio_id)
        return api_response(stoploss)

    async def get_balance_by_portfolio(self, payload: JWTPayload, portfolio_id: UUID) -> APIResponse[BalanceListSchema]:
        balance = await self.stock_usecase.get_balance_by_portfolio(payload, portfolio_id)
        return api_response(balance)
