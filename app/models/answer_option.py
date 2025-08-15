from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class AnswerOption(Base):
    __tablename__ = "answer_options"

    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(Integer, ForeignKey("questions.id", ondelete="CASCADE"), nullable=False)

    # Foydalanuvchiga ko'rsatiladigan matn, masalan: "A) ..."
    text = Column(String, nullable=False)

    # (ixtiyoriy) MBTI tarafga ta'sirini belgilash: masalan +1/-1
    # Masalan: "E" uchun +1, "I" uchun -1 kabi.
    score_delta = Column(Integer, nullable=True)

    # (ixtiyoriy) qaysi polega ta'sir qilishi (E, I, N, S, T, F, J, P ...), yoki temperament 'Sanguine' ...
    pole = Column(String(8), nullable=True)

    question = relationship("Question", back_populates="answer_options")
