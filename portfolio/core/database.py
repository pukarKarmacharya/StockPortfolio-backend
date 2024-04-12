from asyncio import current_task
from contextlib import asynccontextmanager
from typing import AsyncGenerator, Callable

from fastapi import status
from sqlalchemy.ext.asyncio import (
    AsyncConnection,
    AsyncEngine,
    AsyncSession,
    async_scoped_session,
    async_sessionmaker,
    create_async_engine,
)
from wireup import container

from alembic.config import Config
from portfolio.core.config import DatabaseConfig
from portfolio.core.exceptions.api_exception import api_exception
from portfolio.infra.models.db_model import DbModel

SessionFactory = Callable[[str | None], AsyncSession]
AsyncSessionGenerator = AsyncGenerator[AsyncSession, None]


@container.register
class Database:
    def __init__(self) -> None:
        self.config = DatabaseConfig.build()
        self.make_db_url = (
            f"{self.config.engine}://{self.config.user}:{self.config.password}"
            f"@{self.config.host}:{self.config.port}/{self.config.name}"
        )
        self._engine = create_async_engine(
            url=self.make_db_url,
            echo=True,
            pool_pre_ping=True,
        )
        self._session_factory = self._create_session_factory(self._engine)
        self.alembic_config = Config("alembic.ini")

    async def create_database(self) -> None:
        async with self._engine.begin() as conn:
            await conn.run_sync(DbModel.metadata.create_all)

    def get_engine(self) -> AsyncEngine:
        return self._engine

    @asynccontextmanager
    async def session(self) -> AsyncSessionGenerator:
        try:
            async with self._session_factory() as session:
                yield session

        except ConnectionRefusedError as e:
            raise api_exception(
                "Something went wrong",
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                error_code=e.errno,
                error_message=e.strerror,
            )
        except Exception:
            await self._session_factory.rollback()
            raise
        finally:
            await self._session_factory.remove()

    def _create_session_factory(self, bind: AsyncEngine | AsyncConnection) -> async_scoped_session[AsyncSession]:
        return async_scoped_session(
            async_sessionmaker(
                autocommit=False,
                autoflush=False,
                bind=bind,
                expire_on_commit=False,
            ),
            current_task,
        )
