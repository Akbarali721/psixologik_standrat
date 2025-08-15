from pydantic import BaseModel, ConfigDict

class UserCreate(BaseModel):
    tg_id: str
    full_name: str | None = None

class UserOut(BaseModel):
    id: int
    tg_id: str
    full_name: str | None = None
    class Config:
        model_config = ConfigDict(from_attributes=True)
