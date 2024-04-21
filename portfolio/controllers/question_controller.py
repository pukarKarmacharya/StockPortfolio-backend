from portfolio.api.schemas.auth_schemas import JWTPayload, SuccessSchema
from portfolio.api.schemas.question_schemas import CreateQuestionSchema
from portfolio.core.api_response import APIResponse, api_response
from portfolio.usecases.question_usecase import QuestionUsecase


class QuestionController:
    def __init__(self, question_usecase: QuestionUsecase) -> None:
        self.question_usecase = question_usecase

    async def create_question(self, payload: JWTPayload, input: CreateQuestionSchema) -> APIResponse[SuccessSchema]:
        await self.question_usecase.create_question(payload, input)
        return api_response(SuccessSchema(message="Question created successfully."))
