from typing import Annotated

from fastapi import APIRouter
from wireup import Wire

from portfolio.api.schemas.auth_schemas import (
    LoginSchema,
    SuccessSchema,
    TokenSchema,
    UserRegistrationSchema,
)
from portfolio.controllers.auth_controller import AuthController
from portfolio.core.api_response import APIResponse

AuthRouter = APIRouter(
    prefix="/auth",
    tags=["auth"],
)


@AuthRouter.post("/register")
async def register(
    user_input: UserRegistrationSchema,
    auth_controller: Annotated[AuthController, Wire()],
) -> APIResponse[SuccessSchema]:
    return await auth_controller.register(user_input)


@AuthRouter.post("/login")
async def login(
    login_input: LoginSchema,
    auth_controller: Annotated[AuthController, Wire()],
) -> APIResponse[TokenSchema]:
    return await auth_controller.login(login_input)
