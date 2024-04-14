from datetime import datetime, timedelta
from typing import Any
from uuid import UUID

import jwt
from fastapi import Request, status
from fastapi.security import HTTPBearer
from jwt.exceptions import InvalidTokenError

from portfolio.api.schemas.auth_schemas import JWTPayload
from portfolio.core.exceptions.api_exception import api_exception

ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 90
REFRESH_TOKEN_EXPIRE_MINUTES = 60 * 24 * 90
ALGORITHM = "HS256"
JWT_SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
JWT_REFRESH_SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"


def create_access_token(user_id: UUID, expires_delta: int | None = None) -> str:
    expires = datetime.utcnow() + timedelta(minutes=expires_delta if expires_delta else ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode = {"exp": expires, "user_id": str(user_id)}

    encoded_jwt = jwt.encode(to_encode, JWT_SECRET_KEY, algorithm=ALGORITHM)  # type: ignore
    return encoded_jwt


def create_refresh_token(user_id: UUID, expires_delta: int | None = None) -> str:
    expires = datetime.utcnow() + timedelta(minutes=expires_delta if expires_delta else REFRESH_TOKEN_EXPIRE_MINUTES)

    to_encode = {"exp": expires, "user_id": str(user_id)}

    encoded_jwt = jwt.encode(to_encode, JWT_REFRESH_SECRET_KEY, ALGORITHM)  # type: ignore
    return encoded_jwt


def decode_access_jwt(jwtoken: str) -> Any:  # noqa: ANN401
    try:
        return jwt.decode(jwtoken, JWT_SECRET_KEY, algorithms=[ALGORITHM])  # type: ignore
    except InvalidTokenError:
        return None


def decode_refresh_jwt(jwtoken: str) -> JWTPayload:
    try:
        payload = jwt.decode(jwtoken, JWT_REFRESH_SECRET_KEY, algorithms=[ALGORITHM])  # type: ignore
        if datetime.fromtimestamp(payload["exp"]) <= datetime.utcnow():
            raise api_exception("Token expired", status_code=status.HTTP_403_FORBIDDEN)
        return JWTPayload.model_validate(payload, from_attributes=True)

    except InvalidTokenError:
        raise api_exception("Invalid token.", status_code=status.HTTP_403_FORBIDDEN)


class JWTBearer(HTTPBearer):
    def __init__(self, auto_error: bool = True) -> None:
        super(JWTBearer, self).__init__(auto_error=auto_error)

    async def __call__(self, request: Request) -> JWTPayload:
        credentials = await super(JWTBearer, self).__call__(request)
        if not credentials:
            raise api_exception("Invalid authorization code.", status_code=status.HTTP_403_FORBIDDEN)

        if not credentials.scheme == "Bearer":
            raise api_exception("Invalid authentication scheme.", status_code=status.HTTP_403_FORBIDDEN)

        payload = decode_access_jwt(credentials.credentials)
        if not payload:
            raise api_exception("Invalid token.", status_code=status.HTTP_403_FORBIDDEN)

        if datetime.fromtimestamp(payload["exp"]) <= datetime.utcnow():
            raise api_exception("Token expired", status_code=status.HTTP_403_FORBIDDEN)
        return JWTPayload(**payload, credentials=credentials.credentials, scheme=credentials.scheme)
