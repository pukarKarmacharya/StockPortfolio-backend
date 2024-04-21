from sqlalchemy.orm import Mapped, mapped_column, relationship

from portfolio.infra.models.db_model import DbModel
from portfolio.infra.models.question_user_model import UserQuestionDbModel
from portfolio.infra.models.user_model import UserDbModel


class QuestionDbModel(DbModel):
    __tablename__ = "questions"

    question: Mapped[str] = mapped_column()
    risk_factor: Mapped[int] = mapped_column()

    users: Mapped[list["UserDbModel"]] = relationship(
        secondary=UserQuestionDbModel.__table__, back_populates="questions"
    )
