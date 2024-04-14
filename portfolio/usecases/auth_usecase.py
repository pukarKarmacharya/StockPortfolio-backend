from portfolio.api.schemas.auth_schemas import LoginSchema, UserRegistrationSchema
from portfolio.domain.entities.user_entity import TokenEntity
from portfolio.domain.repos.auth_repo import AuthRepo
from portfolio.util.jwt import create_access_token, create_refresh_token


class AuthUsecase:
    def __init__(
        self,
        auth_repo: AuthRepo,
    ) -> None:
        self.auth_repo = auth_repo

    async def register(self, user_input: UserRegistrationSchema) -> None:
        await self.auth_repo.register(
            username=user_input.username,
            phone=user_input.phone,
            email=user_input.email,
            first_name=user_input.first_name,
            last_name=user_input.last_name,
            hashed_password=user_input.password,
        )

    async def login(self, login_input: LoginSchema) -> TokenEntity:
        user = await self.auth_repo.get_by_username(login_input.username)
        return TokenEntity(
            access_token=create_access_token(user.id),
            refresh_token=create_refresh_token(user.id),
        )
