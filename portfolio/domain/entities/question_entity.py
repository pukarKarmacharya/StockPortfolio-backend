from uuid import UUID

from portfolio.core.entity import Entity


class QuestionEntity(Entity):
    id: UUID
    question: str
    risk_factor: int


class QuestionListEntity(Entity):
    data: list[QuestionEntity]
