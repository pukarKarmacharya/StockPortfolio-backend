from uuid import UUID

from portfolio.core.entity import Entity
from portfolio.core.enums.gender import Gender


class UserEntity(Entity):
    id: UUID
    username: str
    email: str | None
    phone: str
    gender: Gender | None
    first_name: str
    last_name: str

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


class LoginEntity(Entity):
    id: UUID
    phone: str
    email: str | None
    first_name: str
    last_name: str
    password: str
    is_verified: bool


class TokenEntity(Entity):
    access_token: str
    refresh_token: str
