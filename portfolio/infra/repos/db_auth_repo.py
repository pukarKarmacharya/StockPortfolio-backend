from typing import override

from fastapi import status
from sqlalchemy import select

from portfolio.core.exceptions.api_exception import api_exception
from portfolio.domain.entities.user_entity import LoginEntity
from portfolio.domain.repos.auth_repo import AuthRepo
from portfolio.infra.models.user_model import UserDbModel


class DbAuthRepo(AuthRepo):
    @override
    async def register(
        self,
        username: str,
        email: str | None,
        phone: str,
        first_name: str | None,
        last_name: str | None,
        hashed_password: str,
    ) -> None:
        async with self.session() as session:
            user = UserDbModel(
                username=username,
                email=email,
                phone=phone,
                first_name=first_name,
                last_name=last_name,
                password=hashed_password,
            )
            session.add(user)
            await session.commit()

    @override
    async def get_by_username(self, username: str) -> LoginEntity:
        async with self.session() as session:
            user = await session.scalar(select(UserDbModel).filter_by(username=username))
            if not user:
                raise api_exception(
                    "User not found with the specified username.", status_code=status.HTTP_404_NOT_FOUND
                )

            return LoginEntity.model_validate(user, from_attributes=True)
