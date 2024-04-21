from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.infra.models.db_model import DbModel

if TYPE_CHECKING:
    from portfolio.infra.models.question_model import QuestionDbModel
    from portfolio.infra.models.user_model import UserDbModel


class UserQuestionDbModel(DbModel):
    __tablename__ = "user_questions"

    question_id: Mapped[UUID | None] = mapped_column(
        ForeignKey("questions.id", onupdate="CASCADE", ondelete="SET NULL")
    )
    question: Mapped["QuestionDbModel"] = relationship(foreign_keys=[question_id])
    user_id: Mapped[UUID | None] = mapped_column(ForeignKey("users.id", onupdate="CASCADE", ondelete="SET NULL"))
    user: Mapped["UserDbModel"] = relationship(foreign_keys=[user_id])
