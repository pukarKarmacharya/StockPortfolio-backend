from typing import override
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import contains_eager

from portfolio.domain.entities.question_entity import QuestionEntity, QuestionListEntity
from portfolio.domain.repos.question_repo import QuestionRepo
from portfolio.infra.models.question_model import QuestionDbModel
from portfolio.infra.models.question_user_model import UserQuestionDbModel
from portfolio.infra.models.user_model import UserDbModel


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

    @override
    async def get_question(self, user_id: UUID) -> QuestionListEntity:
        async with self.session() as session:
            query = (
                select(QuestionDbModel)
                .join(QuestionDbModel.users, isouter=True)
                .options(contains_eager(QuestionDbModel.users))
                .filter(UserDbModel.id == user_id)
            )
            result = (await session.scalars(query)).unique()
            return QuestionListEntity(
                data=[QuestionEntity.model_validate(question, from_attributes=True) for question in result]
            )
