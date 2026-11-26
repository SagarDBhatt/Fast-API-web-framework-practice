from pydantic import BaseModel, Field, EmailStr

class UserRequest(BaseModel):
    userName: str = Field(..., min_length=2, max_length=20)
    userEmail: EmailStr = Field(...)
    userPhoneNumber: str = Field(..., pattern=r"\d{10}")