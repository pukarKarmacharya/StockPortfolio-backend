from uuid import UUID

from fastapi import status

from portfolio.api.schemas.auth_schemas import LoginSchema, UserRegistrationSchema
from portfolio.core.exceptions.api_exception import api_exception
from portfolio.domain.entities.user_entity import TokenEntity, UserEntity
from portfolio.domain.repos.auth_repo import AuthRepo
from portfolio.util.crypt import verify_password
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

        if not user:
            raise api_exception(
                f"User with username ({login_input.username}) not found.",
                status_code=status.HTTP_404_NOT_FOUND,
            )

        if not verify_password(login_input.password.get_secret_value(), user.password):
            raise api_exception(
                "The password is incorrect.",
                status_code=status.HTTP_401_UNAUTHORIZED,
            )
        return TokenEntity(
            access_token=create_access_token(user.id),
            refresh_token=create_refresh_token(user.id),
        )

    async def get_my_detail(self, user_id: UUID) -> UserEntity:
        return await self.auth_repo.get_by_id(user_id)
