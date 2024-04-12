from abc import ABCMeta
from contextlib import _AsyncGeneratorContextManager

from sqlalchemy.ext.asyncio import AsyncSession

from portfolio.core.database import Database


class DbRepo(metaclass=ABCMeta):
    def __init__(self, db: Database):
        self._db = db

    __slots__ = ()

    def session(self) -> _AsyncGeneratorContextManager[AsyncSession]:
        return self._db.session()


class Repo(metaclass=ABCMeta):
    __slots__ = ()
