from app.core.database import Base  # noqa: F401

# Model importlari (metadata ro'yxatdan o'tishi uchun)
from .question import Question  # noqa: F401
from .answer_option import AnswerOption  # noqa: F401
from .test_session import TestSession  # noqa: F401
from .user_answer import UserAnswer  # noqa: F401
