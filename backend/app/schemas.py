from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class RecordCreate(BaseModel):
    value: int
    memo: str | None = None

class RecordOut(BaseModel):
    id: int
    value: int
    memo: str | None
    created_at: datetime

    class Config:
        from_attributes = True
