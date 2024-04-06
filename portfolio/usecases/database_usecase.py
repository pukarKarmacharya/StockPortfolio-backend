from portfolio.domain.repos.database_repo import DatabaseRepo


class DatabaseUsecase:
    def __init__(self, repo: DatabaseRepo):
        self.repo = repo

    async def get_database_config(self) -> str:
        return await self.repo.get_database_config()
