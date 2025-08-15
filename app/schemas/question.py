from pydantic import BaseModel, ConfigDict

class AnswerOptionOut(BaseModel):
    id: int
    text: str
    pole: str | None = None
    score_delta: int | None = None
    model_config = ConfigDict(from_attributes=True)

class QuestionOut(BaseModel):
    id: int
    text: str
    dimension: str | None = None
    answer_options: list[AnswerOptionOut] = []
    model_config = ConfigDict(from_attributes=True)
