from uuid import UUID

from fastapi.security import HTTPAuthorizationCredentials
from pydantic import Field, SecretStr

from portfolio.core.schema import Schema
from portfolio.core.types.email import Email
from portfolio.core.types.password import HashedPassword
from portfolio.core.types.phone import Phone
from portfolio.core.types.string import StrippedString, TitledString


class UserSchema(Schema):
    id: UUID
    username: str
    email: str | None
    phone: str
    first_name: str
    last_name: str


class UserRegistrationSchema(Schema):
    username: StrippedString = Field(..., min_length=4, max_length=14, description="User's username (required)")
    email: Email | None = Field(None, description="User's email (optional)")
    phone: Phone = Field(..., description="User's phone number.")
    first_name: TitledString = Field(..., description="User's first name")
    last_name: TitledString = Field(..., description="User's last name")
    password: HashedPassword = Field(
        min_length=8,
        description=(
            "User's password must be at least 8 characters long and include: "
            "at least one uppercase letter, one lowercase letter, one digit, "
            "and one special character (!@#$%^&*()_-+={}[]|:;<>,.?/~)."
        ),
    )


class LoginSchema(Schema):
    property_id: str | None = Field(
        description="The unique organization's property identifier (Optional).",
    )
    username: str = Field(..., description="User's username (required).")
    password: SecretStr = Field(
        description=(
            "User's password must be at least 8 characters long and include: "
            "at least one uppercase letter, one lowercase letter, one digit, "
            "and one special character (!@#$%^&*()_-+={}[]|:;<>,.?/~)."
        ),
    )


class TokenSchema(Schema):
    access_token: str
    refresh_token: str


class JWTPayload(HTTPAuthorizationCredentials):
    user_id: UUID
    property_id: str | None = None


class RefreshTokenSchema(Schema):
    token: str


class ForgetPasswordSchema(Schema):
    phone: Phone


class ChangePasswordSchema(Schema):
    password: HashedPassword = Field(
        min_length=8,
        strict=True,
        description=(
            "User's password must be at least 8 characters long and include: "
            "at least one uppercase letter, one lowercase letter, one digit, "
            "and one special character (!@#$%^&*()_-+={}[]|:;<>,.?/~)."
        ),
    )


class SuccessSchema(Schema):
    message: str
