from typing import override
from portfolio.domain.repos.database_repo import DatabaseRepo


class RemoteDatabaseRepo(DatabaseRepo):
    @override
    async def get_database_config(self) -> str:
        async with self.session() as session:
            return session
