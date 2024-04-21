from abc import abstractmethod
from uuid import UUID

from portfolio.core.db_repo import DbRepo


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
