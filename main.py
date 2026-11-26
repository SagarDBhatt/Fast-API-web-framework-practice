from fastapi import FastAPI, HTTPException
import uvicorn
from entity.Product import Product
from sqlalchemy import text
from database import engine
from DTO.database_models import Base
from database import engine
from uuid import uuid4, UUID
from controller.BookController import bookcontroller
from controller.UserController import UserController

app = FastAPI()

app.include_router(bookcontroller)
app.include_router(UserController)

# products = [
#     Product(id=uuid4(), name="A", description="DescA", price=1, quantity=10),
#     Product(id=uuid4(), name="B", description="DescB", price=2, quantity=20),
#     Product(name="C", description="DescC", price=20, quantity=209)
# ]

# @app.get("/health/db")
# def database_health():
#     try:
#         with engine.connect() as conn:
#             conn.execute(text("SELECT 1"))
#     except Exception as e:
#         raise HTTPException(
#             status_code=503,
#             detail={"database": "unavailable", "error": str(e.orig) if getattr(e, "orig", None) else str(e)},
#         )
#     return {"status": "ok", "database": "connected"}

# @app.get("/")
# def get_hello_world():
#     return "Om Namah Shivaya"

# @app.get("/products")
# def get_all_products():
#     return products

# @app.post("/product")
# def add_product(product: Product):
#     products.append(product)
#     return product

# @app.get("/product/{id}")
# def get_product_by_id(id: int):
#     for product in products:
#         if product.id == id:
#             return product
    
#     return f"No Product found with id = {id}"
    
# @app.put("/product")
# def update_product(updated_product: Product) -> Product:
#     for i, p in enumerate(products):
#         if p.id == updated_product.id:
#             products[i] = updated_product
#             return updated_product
#     raise HTTPException(
#         status_code=404,
#         detail=f"No product found with id = {updated_product.id}",
#     )


if __name__ == '__main__':
    Base.metadata.create_all(bind=engine)
    uvicorn.run("main:app", port=8080, reload=True)