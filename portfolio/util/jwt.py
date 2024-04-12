from datetime import datetime
from typing import Any

import jwt
from fastapi import Request, status
from fastapi.security import HTTPBearer
from jwt.exceptions import InvalidTokenError

from portfolio.api.schemas.auth_schemas import JWTPayload
from portfolio.core.exceptions.api_exception import api_exception

ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 90
REFRESH_TOKEN_EXPIRE_MINUTES = 60 * 24 * 90
ALGORITHM = "HS256"
JWT_SECRET_KEY = ""
JWT_REFRESH_SECRET_KEY = ""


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
