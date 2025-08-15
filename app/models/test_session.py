from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, String
from sqlalchemy.orm import relationship
from app.core.database import Base

class TestSession(Base):
    """
    Bitta test o'tkazish jarayoni.
    user_ident: foydalanuvchini bog'lash uchun oddiy identifikator (tg_id yoki guest_id)
    """
    __tablename__ = "test_sessions"

    id = Column(Integer, primary_key=True, index=True)
    user_ident = Column(String, index=True, nullable=True)  # kelajakda tg_id yoki foydalanuvchi ID
    started_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    completed_at = Column(DateTime, nullable=True)

    answers = relationship("UserAnswer", back_populates="session", cascade="all, delete-orphan")
