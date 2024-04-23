from uuid import UUID

from pydantic import Field

from portfolio.core.schema import Schema


class CreateQuestionSchema(Schema):
    question: str = Field(..., description="")
    risk_factor: int = Field(..., description="")


class QuestionSchema(Schema):
    id: UUID
    question: str
    risk_factor: int


class QuestionListSchema(Schema):
    data: list[QuestionSchema]
