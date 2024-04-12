from portfolio.api.schemas.auth_schemas import SuccessSchema, UserRegistrationSchema
from portfolio.core.api_response import APIResponse, api_response
from portfolio.usecases.auth_usecase import AuthUsecase


class AuthController:
    def __init__(self, auth_usecase: AuthUsecase) -> None:
        self.auth_usecase = auth_usecase

    async def register(self, user_input: UserRegistrationSchema) -> APIResponse[SuccessSchema]:
        await self.auth_usecase.register(user_input)
        return api_response(message="User registered successfully.")
