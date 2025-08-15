from sqlalchemy import Column, String,Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base

class UserAnswer(Base):
    __tablename__ = "user_answers"

    id = Column(Integer, primary_key=True, index=True)
    session_id = Column(Integer, ForeignKey("test_sessions.id", ondelete="CASCADE"), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id", ondelete="CASCADE"), nullable=False)
    answer_option_id = Column(Integer, ForeignKey("answer_options.id", ondelete="SET NULL"), nullable=True)

    # (ixtiyoriy) Normalizatsiya uchun quyidagilarni saqlab qo'yish mumkin:
    # pole va score_delta ni o'sha paytdagi qiymati bilan arxivlash
    pole = Column(String(8), nullable=True)
    score_delta = Column(Integer, nullable=True)

    session = relationship("TestSession", back_populates="answers")
