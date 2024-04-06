from portfolio.usecases.database_usecase import DatabaseUsecase


class DatabaseController:
    def __init__(self, usecase: DatabaseUsecase):
        self.usecase = usecase

    async def get_database_config(self) -> str:
        return await self.usecase.get_database_config()
