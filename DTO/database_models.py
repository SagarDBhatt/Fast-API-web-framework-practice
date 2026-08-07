from sqlalchemy import Column, String, Integer, Float
from sqlalchemy.ext.declarative import declarative_base
import uuid
from sqlalchemy.types import Uuid

Base = declarative_base()

class Product(Base):
    __tablename__ = "product"
    
    id = Column(Uuid(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)