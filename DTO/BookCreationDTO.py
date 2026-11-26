from pydantic import BaseModel, Field

class BookCreationDTO(BaseModel):
    bookTitle: str = Field(..., title="Book Title", pattern=r"\S")
    publishingDate: str = Field(..., title="Publishing date in YYYY/mm/dd format", pattern=r"^\d{4}/\d{2}/\d{2}$")