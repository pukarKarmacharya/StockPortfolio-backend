from portfolio.api.schemas.auth_schemas import UserRegistrationSchema
from portfolio.domain.repos.auth_repo import AuthRepo


class AuthUsecase:
    def __init__(
        self,
        auth_repo: AuthRepo,
    ) -> None:
        self.auth_repo = auth_repo

    async def register(self, user_input: UserRegistrationSchema) -> None:
        user = await self.auth_repo.register(
            username=user_input.username,
            phone=user_input.phone,
            email=user_input.email,
            first_name=user_input.first_name,
            last_name=user_input.last_name,
            hashed_password=user_input.password,
        )
