from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends
from wireup import Wire

from portfolio.api.schemas.auth_schemas import JWTPayload, SuccessSchema
from portfolio.api.schemas.watchlist_schemas import (
    AddStockToWatchlistSchema,
    CreateWatchlistSchema,
    WatchlistListSchema,
    WatchlistStockListSchema,
)
from portfolio.controllers.watchlist_controller import WatchlistController
from portfolio.core.api_response import APIResponse
from portfolio.util.jwt import JWTBearer

WatchlistRouter = APIRouter(
    prefix="/watchlist",
    tags=["watchlists"],
)


@WatchlistRouter.post("")
async def create_watchlist(
    input: CreateWatchlistSchema,
    watchlist_controller: Annotated[WatchlistController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SuccessSchema]:
    return await watchlist_controller.create_watchlist(payload, input)


@WatchlistRouter.get("")
async def get_watchlist(
    watchlist_controller: Annotated[WatchlistController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[WatchlistListSchema]:
    return await watchlist_controller.get_watchlist(payload)


@WatchlistRouter.post("/add")
async def add_to_watchlist(
    input: AddStockToWatchlistSchema,
    watchlist_controller: Annotated[WatchlistController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SuccessSchema]:
    return await watchlist_controller.add_to_watchlist(payload, input)


@WatchlistRouter.get("/stocks/{watchlist_id}")
async def get_watchlist_stocks(
    watchlist_controller: Annotated[WatchlistController, Wire()],
    watchlist_id: UUID,
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[WatchlistStockListSchema]:
    return await watchlist_controller.get_watchlist_stocks(payload, watchlist_id)
