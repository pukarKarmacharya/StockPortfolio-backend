from abc import abstractmethod
from uuid import UUID

from portfolio.core.db_repo import DbRepo
from portfolio.domain.entities.question_entity import QuestionListEntity


class QuestionRepo(DbRepo):
    @abstractmethod
    async def create_question(
        self,
        user_id: UUID,
        question: str,
        risk_factor: int,
    ) -> None:
        """
        Create question

        Args:
            question (str): question
            risk_factor (int): risk factor
        """

    @abstractmethod
    async def get_question(self, user_id: UUID) -> QuestionListEntity:
        """
        Get question

        Args:
            user_id (UUID): user id
        """
