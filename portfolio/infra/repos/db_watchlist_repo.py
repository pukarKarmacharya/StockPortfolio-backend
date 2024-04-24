from typing import override
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import contains_eager

from portfolio.domain.entities.watchlist_entity import (
    WatchlistEntity,
    WatchlistListEntity,
    WatchlistStockEntity,
    WatchlistStockListEntity,
)
from portfolio.domain.repos.watchlist_repo import WatchlistRepo
from portfolio.infra.models.user_model import UserDbModel
from portfolio.infra.models.watchlist_model import WatchlistDbModel
from portfolio.infra.models.watchlist_user_model import UserWatchlistDbModel


class DbWatchlistRepo(WatchlistRepo):
    @override
    async def create_watchlist(self, user_id: UUID, name: str) -> None:
        async with self.session() as session:
            watchlist = WatchlistDbModel(name=name)
            session.add(watchlist)
            await session.commit()
            session.add(
                UserWatchlistDbModel(
                    user_id=user_id,
                    watchlist_id=watchlist.id,
                )
            )
            await session.commit()

    @override
    async def get_watchlist(self, user_id: UUID) -> WatchlistListEntity:
        async with self.session() as session:
            query = (
                select(WatchlistDbModel)
                .join(WatchlistDbModel.users, isouter=True)
                .options(contains_eager(WatchlistDbModel.users))
                .filter(UserDbModel.id == user_id)
            )
            result = (await session.scalars(query)).unique()
            return WatchlistListEntity(
                data=[WatchlistEntity.model_validate(watchlist, from_attributes=True) for watchlist in result]
            )

    @override
    async def add_to_watchlist(self, user_id: UUID, watchlist_id: UUID, stock_id: UUID) -> None:
        async with self.session() as session:
            session.add(
                UserWatchlistDbModel(
                    user_id=user_id,
                    watchlist_id=watchlist_id,
                    stock_id=stock_id,
                )
            )
            await session.commit()

    @override
    async def get_watchlist_stocks(self, user_id: UUID, watchlist_id: UUID) -> WatchlistStockListEntity:
        async with self.session() as session:
            query = (
                select(UserWatchlistDbModel)
                .join(UserWatchlistDbModel.stock)
                .join(UserWatchlistDbModel.watchlist)
                .join(UserWatchlistDbModel.user)
                .options(
                    contains_eager(UserWatchlistDbModel.stock),
                    contains_eager(UserWatchlistDbModel.watchlist),
                    contains_eager(UserWatchlistDbModel.user),
                )
                .filter(UserDbModel.id == user_id)
                .filter(WatchlistDbModel.id == watchlist_id)
            )
            result = (await session.scalars(query)).unique()
            return WatchlistStockListEntity(
                data=[WatchlistStockEntity.model_validate(watchlist, from_attributes=True) for watchlist in result]
            )
