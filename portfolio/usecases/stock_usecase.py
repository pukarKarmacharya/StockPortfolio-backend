from fastapi import status

from portfolio.api.schemas.auth_schemas import JWTPayload
from portfolio.api.schemas.stock_schemas import CreateStockSchema
from portfolio.core.exceptions.api_exception import api_exception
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
