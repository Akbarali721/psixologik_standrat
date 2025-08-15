from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.question import Question

def get_random_questions(db: Session, limit: int = 10):
    # SQLite uchun oddiy ORDER BY RANDOM(); Postgres bo‘lsa func.random()
    return (
        db.query(Question)
          .order_by(func.random())
          .limit(limit)
          .all()
    )

def score_mbti(answers: dict) -> tuple[str, float]:
    # TODO: haqiqiy scoring
    return "INTJ", 0.78
