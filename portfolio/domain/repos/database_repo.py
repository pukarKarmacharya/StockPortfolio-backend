from abc import abstractmethod

from portfolio.core.db_repo import DbRepo


class DatabaseRepo(DbRepo):
    @abstractmethod
    async def get_database_config(self) -> str:
        """Returns the database config"""
