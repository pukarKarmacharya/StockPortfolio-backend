from abc import ABCMeta

from portfolio.core.database import Database, SessionFactory


class DbRepo(metaclass=ABCMeta):
    def __init__(self, db: Database):
        self._db = db

    __slots__ = ()

    def session(self) -> SessionFactory:
        return self._db.session()


class Repo(metaclass=ABCMeta):
    __slots__ = ()
