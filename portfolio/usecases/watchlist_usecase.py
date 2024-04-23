from uuid import UUID

from fastapi import status

from portfolio.api.schemas.auth_schemas import JWTPayload
from portfolio.api.schemas.watchlist_schemas import (
    AddStockToWatchlistSchema,
    CreateWatchlistSchema,
)
from portfolio.core.exceptions.api_exception import api_exception
from portfolio.domain.entities.watchlist_entity import WatchlistListEntity, WatchlistStockListEntity
from portfolio.domain.repos.watchlist_repo import WatchlistRepo


class WatchlistUsecase:
    def __init__(self, watchlist_repo: WatchlistRepo) -> None:
        self.watchlist_repo = watchlist_repo

    async def create_watchlist(self, payload: JWTPayload, input: CreateWatchlistSchema) -> None:
        try:
            await self.watchlist_repo.create_watchlist(payload.user_id, **input.model_dump())
        except Exception as e:
            raise api_exception(
                "Unable to create watchlist due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def get_watchlist(self, payload: JWTPayload) -> WatchlistListEntity:
        try:
            return await self.watchlist_repo.get_watchlist(payload.user_id)
        except Exception as e:
            raise api_exception(
                "Unable to get watchlist due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def add_to_watchlist(self, payload: JWTPayload, input: AddStockToWatchlistSchema) -> None:
        try:
            await self.watchlist_repo.add_to_watchlist(payload.user_id, **input.model_dump())
        except Exception as e:
            raise api_exception(
                "Unable to add stock to watchlist due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def get_watchlist_stocks(self, payload: JWTPayload, watchlist_id: UUID) -> WatchlistStockListEntity:
        try:
            return await self.watchlist_repo.get_watchlist_stocks(payload.user_id, watchlist_id)
        except Exception as e:
            raise api_exception(
                "Unable to get watchlist stocks due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )
