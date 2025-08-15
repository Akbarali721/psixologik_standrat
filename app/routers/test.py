from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.test_service import get_random_questions
from app.schemas import QuestionOut

router = APIRouter(prefix="/test", tags=["test"])

@router.get("/questions", response_model=list[QuestionOut], summary="List Questions")
def list_questions(limit: int = 10, db: Session = Depends(get_db)):
    items = get_random_questions(db, limit=limit)
    return items

@router.post("/answer", summary="Submit Answer")
def submit_answer(payload: dict, db: Session = Depends(get_db)):
    # TODO: foydalanuvchi javobini vaqtinchalik saqlash (session_id bo‘yicha)
    return {"ok": True}

@router.get("/result", summary="Get Result")
def get_result(user_id: int, db: Session = Depends(get_db)):
    # TODO: scoring + MBTI/temperament natija
    return {"type": "INTJ", "confidence": 0.78}
