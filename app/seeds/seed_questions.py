from sqlalchemy.orm import Session
from app.core.database import SessionLocal, Base, engine
from app.models.question import Question
from app.models.answer_option import AnswerOption

SEED = [
    {
        "text": "Ishni boshlashdan avval reja tuzganni yoqtirasizmi?",
        "dimension": "J/P",
        "options": [
            {"text": "Ha, aniq reja bilan ishlayman", "pole": "J", "score_delta": 1},
            {"text": "Yo‘q, vaziyatga qarab harakat qilaman", "pole": "P", "score_delta": 1},
        ],
    },
    {
        "text": "Yangi odamlar bilan tanishish sizga energiya beradimi?",
        "dimension": "E/I",
        "options": [
            {"text": "Ha, ko‘proq ijtimoiyman", "pole": "E", "score_delta": 1},
            {"text": "Yo‘q, yolg‘izlikni afzal ko‘raman", "pole": "I", "score_delta": 1},
        ],
    },
    {
        "text": "Qaror qabul qilayotganda nimaga tayanasiz?",
        "dimension": "T/F",
        "options": [
            {"text": "Mantiq va faktlarga", "pole": "T", "score_delta": 1},
            {"text": "Hissiyot va qadriyatlarga", "pole": "F", "score_delta": 1},
        ],
    },
]

def run():
    Base.metadata.create_all(bind=engine)
    db: Session = SessionLocal()
    try:
        # bir marta tozalash (demo uchun)
        db.query(AnswerOption).delete()
        db.query(Question).delete()
        db.commit()

        for q in SEED:
            question = Question(text=q["text"], dimension=q.get("dimension"))
            db.add(question)
            db.flush()  # id uchun
            for opt in q["options"]:
                db.add(AnswerOption(
                    question_id=question.id,
                    text=opt["text"],
                    pole=opt.get("pole"),
                    score_delta=opt.get("score_delta"),
                ))
        db.commit()
        print("Seed done.")
    finally:
        db.close()

if __name__ == "__main__":
    run()
