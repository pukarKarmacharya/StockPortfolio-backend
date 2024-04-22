from uuid import UUID

from portfolio.api.schemas.auth_schemas import (
    LoginSchema,
    SuccessSchema,
    TokenSchema,
    UserRegistrationSchema,
    UserSchema,
)
from portfolio.core.api_response import APIResponse, api_response
from portfolio.usecases.auth_usecase import AuthUsecase


class AuthController:
    def __init__(self, auth_usecase: AuthUsecase) -> None:
        self.auth_usecase = auth_usecase

    async def register(self, user_input: UserRegistrationSchema) -> APIResponse[SuccessSchema]:
        await self.auth_usecase.register(user_input)
        return api_response(SuccessSchema(message="User registered successfully."))

    async def login(self, login_input: LoginSchema) -> APIResponse[TokenSchema]:
        auth_token = await self.auth_usecase.login(login_input)

        return api_response(TokenSchema.model_validate(auth_token, from_attributes=True))

    async def get_my_detail(self, user_id: UUID) -> APIResponse[UserSchema]:
        user = await self.auth_usecase.get_my_detail(user_id)
        return api_response(UserSchema.model_validate(user, from_attributes=True))
