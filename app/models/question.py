from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from app.core.database import Base

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)

    # (ixtiyoriy) MBTI/temperament uchun o'lchov belgisi (masalan: E/I, N/S ...)
    dimension = Column(String(8), nullable=True)

    # Relatsiya
    answer_options = relationship(
        "AnswerOption",
        back_populates="question",
        cascade="all, delete-orphan"
    )
