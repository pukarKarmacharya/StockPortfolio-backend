from uuid import UUID

from portfolio.api.schemas.auth_schemas import JWTPayload, SuccessSchema
from portfolio.api.schemas.watchlist_schemas import (
    AddStockToWatchlistSchema,
    CreateWatchlistSchema,
    WatchlistListSchema,
    WatchlistStockListSchema,
)
from portfolio.core.api_response import APIResponse, api_response
from portfolio.usecases.watchlist_usecase import WatchlistUsecase


class WatchlistController:
    def __init__(self, watchlist_usecase: WatchlistUsecase) -> None:
        self.watchlist_usecase = watchlist_usecase

    async def create_watchlist(
        self,
        payload: JWTPayload,
        input: CreateWatchlistSchema,
    ) -> APIResponse[SuccessSchema]:
        await self.watchlist_usecase.create_watchlist(payload, input)
        return api_response(SuccessSchema(message="Watchlist created successfully."))

    async def get_watchlist(self, payload: JWTPayload) -> APIResponse[WatchlistListSchema]:
        watchlist = await self.watchlist_usecase.get_watchlist(payload)
        return api_response(watchlist)

    async def add_to_watchlist(
        self,
        payload: JWTPayload,
        input: AddStockToWatchlistSchema,
    ) -> APIResponse[SuccessSchema]:
        await self.watchlist_usecase.add_to_watchlist(payload, input)
        return api_response(SuccessSchema(message="Stock added to watchlist successfully."))

    async def get_watchlist_stocks(
        self, payload: JWTPayload, watchlist_id: UUID
    ) -> APIResponse[WatchlistStockListSchema]:
        watchlist_stocks = await self.watchlist_usecase.get_watchlist_stocks(payload, watchlist_id)
        return api_response(watchlist_stocks)
