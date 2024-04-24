from uuid import UUID

from fastapi import status

from portfolio.api.schemas.auth_schemas import JWTPayload
from portfolio.api.schemas.stock_schemas import (
    BuyStockSchema,
    CreateStockSchema,
    SellStockSchema,
    StopLossStockSchema,
    TargetStockSchema,
)
from portfolio.core.exceptions.api_exception import api_exception
from portfolio.domain.entities.stock_entity import (
    BalanceListEntity,
    BoughtListEntity,
    SoldListEntity,
    StockListEntity,
    StoplossListEntity,
)
from portfolio.domain.repos.stock_repo import StockRepo


class StockUsecase:
    def __init__(self, stock_repo: StockRepo) -> None:
        self.stock_repo = stock_repo

    async def create_stock(self, payload: JWTPayload, input: CreateStockSchema) -> None:
        try:
            await self.stock_repo.create_stock(payload.user_id, **input.model_dump())
        except Exception as e:
            raise api_exception(
                "Unable to create stock due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def buy_stock(self, payload: JWTPayload, input: BuyStockSchema) -> None:
        try:
            await self.stock_repo.buy_stock(payload.user_id, **input.model_dump())
        except Exception as e:
            raise api_exception(
                "Unable to buy stock due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def sell_stock(self, payload: JWTPayload, input: SellStockSchema) -> None:
        try:
            wacc = await self.stock_repo.get_wacc(payload.user_id, input.stock_id, input.portfolio_id)
            print(">>>>>>>>>>>>>>>>>>>>>>>WACC", wacc)
            await self.stock_repo.sell_stock(payload.user_id, **input.model_dump(), wacc=wacc)
        except Exception as e:
            raise api_exception(
                "Unable to sell stock due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def set_target(self, payload: JWTPayload, input: TargetStockSchema) -> None:
        try:
            await self.stock_repo.set_target(payload.user_id, **input.model_dump())
        except Exception as e:
            raise api_exception(
                "Unable to set target due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def set_stoploss(self, payload: JWTPayload, input: StopLossStockSchema) -> None:
        try:
            await self.stock_repo.set_stoploss(payload.user_id, **input.model_dump())
        except Exception as e:
            raise api_exception(
                "Unable to set stoploss due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def get_stock(self, payload: JWTPayload) -> StockListEntity:
        try:
            return await self.stock_repo.get_stock(payload.user_id)
        except Exception as e:
            raise api_exception(
                "Unable to get stock due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def get_bought_stocks_by_portfolio(self, payload: JWTPayload, portfolio_id: UUID) -> BoughtListEntity:
        try:
            return await self.stock_repo.get_bought_stocks_by_portfolio(payload.user_id, portfolio_id)
        except Exception as e:
            raise api_exception(
                "Unable to get bought stocks due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def get_sold_stocks_by_portfolio(self, payload: JWTPayload, portfolio_id: UUID) -> SoldListEntity:
        try:
            return await self.stock_repo.get_sold_stocks_by_portfolio(payload.user_id, portfolio_id)
        except Exception as e:
            raise api_exception(
                "Unable to get sold stocks due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def get_balance_by_portfolio(self, payload: JWTPayload, portfolio_id: UUID) -> BalanceListEntity:
        try:
            return await self.stock_repo.get_balance_by_portfolio(payload.user_id, portfolio_id)
        except Exception as e:
            raise api_exception(
                "Unable to get balance due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def get_stoploss(self, payload: JWTPayload, portfolio_id: UUID) -> StoplossListEntity:
        try:
            return await self.stock_repo.get_stoploss(payload.user_id, portfolio_id)
        except Exception as e:
            raise api_exception(
                "Unable to get stoploss due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )
