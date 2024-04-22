from abc import abstractmethod
from uuid import UUID

from portfolio.core.db_repo import DbRepo
from portfolio.domain.entities.user_entity import LoginEntity, UserEntity


class AuthRepo(DbRepo):
    @abstractmethod
    async def register(
        self,
        username: str,
        email: str | None,
        phone: str,
        first_name: str,
        last_name: str,
        hashed_password: str,
    ) -> None:
        """
        Register a user with the provided details and hashed password.

        Args:
            username (str): The unique username for the user.
            email (str | None): The optional email address for the user.
            phone (str): The unique phone number for the user.
            first_name (str): The first name of the user.
            last_name (str): The last name of the user.
            hashed_password (str): The securely hashed password for the user.

        Returns:
            UserEntity: The registered user's entity.
        """

    @abstractmethod
    async def get_by_username(self, username: str) -> LoginEntity:
        """
        Retrieve a user's login information by their username.

        Args:
            username (str): The username of the user to retrieve.

        Returns:
            LoginEntity: The login information of the user.
        """

    @abstractmethod
    async def get_by_id(self, user_id: UUID) -> UserEntity:
        """
        Retrieve a user's entity by their unique identifier.

        Args:
            user_id (str): The unique user identifier.

        Returns:
            UserEntity: The entity of the user.
        """
