from typing import Annotated

from fastapi import APIRouter, Depends
from wireup import Wire

from portfolio.api.schemas.auth_schemas import JWTPayload, SuccessSchema
from portfolio.api.schemas.question_schemas import CreateQuestionSchema, QuestionListSchema
from portfolio.controllers.question_controller import QuestionController
from portfolio.core.api_response import APIResponse
from portfolio.util.jwt import JWTBearer

QuestionRouter = APIRouter(
    prefix="/question",
    tags=["questions"],
)


@QuestionRouter.post("")
async def create_question(
    input: CreateQuestionSchema,
    question_controller: Annotated[QuestionController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[SuccessSchema]:
    return await question_controller.create_question(payload, input)


@QuestionRouter.get("")
async def get_question(
    question_controller: Annotated[QuestionController, Wire()],
    payload: JWTPayload = Depends(JWTBearer()),
) -> APIResponse[QuestionListSchema]:
    return await question_controller.get_question(payload)
