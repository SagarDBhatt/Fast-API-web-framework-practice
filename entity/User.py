from uuid import UUID
from pydantic import BaseModel, Field, EmailStr

class User(BaseModel):
    userId: UUID = Field(...)
    userName: str = Field(..., min_length=2, max_length=20)
    userEmail: EmailStr = Field(...)
    userPhoneNumber: str = Field(..., pattern=r"\d{10}")

