from pydantic import BaseModel, Field
from uuid import UUID

class Book(BaseModel):
    bookId: int
    title: str
    publishDate: str
    