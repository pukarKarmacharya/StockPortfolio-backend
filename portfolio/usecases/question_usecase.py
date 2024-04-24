from fastapi import status

from portfolio.api.schemas.auth_schemas import JWTPayload
from portfolio.api.schemas.question_schemas import CreateQuestionSchema
from portfolio.core.exceptions.api_exception import api_exception
from portfolio.domain.entities.question_entity import QuestionListEntity
from portfolio.domain.repos.question_repo import QuestionRepo


class QuestionUsecase:
    def __init__(self, question_repo: QuestionRepo) -> None:
        self.question_repo = question_repo

    async def create_question(self, payload: JWTPayload, input: CreateQuestionSchema) -> None:
        try:
            await self.question_repo.create_question(payload.user_id, **input.model_dump())
        except Exception as e:
            raise api_exception(
                "Unable to create question due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )

    async def get_question(self, payload: JWTPayload) -> QuestionListEntity:
        try:
            return await self.question_repo.get_question(payload.user_id)
        except Exception as e:
            raise api_exception(
                "Unable to get question due to internal system error.",
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                exception=e,
            )
