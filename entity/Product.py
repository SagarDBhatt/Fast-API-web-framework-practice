from pydantic import BaseModel, Field
from uuid import UUID

class Product(BaseModel):
    id: UUID | None = Field(default=None)
    name: str
    description: str
    price: float
    quantity: int
