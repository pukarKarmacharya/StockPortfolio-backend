from typing import Annotated

from fastapi import APIRouter
from wireup import Wire

from portfolio.api.schemas.auth_schemas import (
    SuccessSchema,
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
    """
    Register a new user.

    This endpoint allows users to register with the system. After successful registration, an OTP (One-Time Password)
    will be sent to the user's provided email address for verification.
    """
    return await auth_controller.register(user_input)
