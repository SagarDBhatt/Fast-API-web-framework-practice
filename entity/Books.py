from ast import pattern
from pydantic import BaseModel, Field
from uuid import UUID

class Book(BaseModel):
    bookId: int = Field(..., gt=0)
    title: str = Field(..., pattern=r"\S")
    publishDate: str = Field(..., pattern=r"^\d{4}/\d{2}/\d{2}$")
    