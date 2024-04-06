from contextlib import asynccontextmanager
from typing import AsyncIterator, Callable
from wireup import container

from portfolio.core.config import DatabaseConfig

SessionFactory = Callable[[str], AsyncIterator] | Callable[[], AsyncIterator]


@container.register
class Database:
    def __init__(self) -> None:
        self.config = DatabaseConfig.build()

    @asynccontextmanager
    async def session(self) -> SessionFactory:
        yield self.config.name
