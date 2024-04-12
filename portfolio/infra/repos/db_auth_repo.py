from typing import override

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
