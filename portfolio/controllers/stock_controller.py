from portfolio.api.schemas.auth_schemas import JWTPayload, SuccessSchema
from portfolio.api.schemas.stock_schemas import CreateStockSchema
from portfolio.core.api_response import APIResponse, api_response
from portfolio.usecases.stock_usecase import StockUsecase


class StockController:
    def __init__(self, stock_usecase: StockUsecase) -> None:
        self.stock_usecase = stock_usecase

    async def create_stock(self, payload: JWTPayload, input: CreateStockSchema) -> APIResponse[SuccessSchema]:
        await self.stock_usecase.create_stock(payload, input)
        return api_response(SuccessSchema(message="Stock created successfully."))
