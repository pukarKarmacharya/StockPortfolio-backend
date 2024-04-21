from typing import override
from uuid import UUID

from portfolio.domain.repos.question_repo import QuestionRepo
from portfolio.infra.models.question_model import QuestionDbModel
from portfolio.infra.models.question_user_model import UserQuestionDbModel


class DbQuestionRepo(QuestionRepo):
    @override
    async def create_question(
        self,
        user_id: UUID,
        question: str,
        risk_factor: int,
    ) -> None:
        async with self.session() as session:
            question = QuestionDbModel(
                question=question,
                risk_factor=risk_factor,
            )
            session.add(question)
            await session.commit()
            session.add(
                UserQuestionDbModel(
                    user_id=user_id,
                    question_id=question.id,
                )
            )
            await session.commit()
