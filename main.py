from fastapi import FastAPI, HTTPException
import uvicorn
from models.Product import Product
from sqlalchemy import text
from database import engine

app = FastAPI()

products = [
    Product(id=1, name="A", description="DescA", price=1, quantity=10),
    Product(id=2, name="B", description="DescB", price=2, quantity=20),
]

@app.get("/health/db")
def database_health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail={"database": "unavailable", "error": str(e.orig) if getattr(e, "orig", None) else str(e)},
        )
    return {"status": "ok", "database": "connected"}

@app.get("/")
def get_hello_world():
    return "Om Namah Shivaya"

@app.get("/products")
def get_all_products():
    return products

@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return product

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
    
    return f"No Product found with id = {id}"
    
@app.put("/product")
def update_product(updated_product: Product) -> Product:
    for i, p in enumerate(products):
        if p.id == updated_product.id:
            products[i] = updated_product
            return updated_product
    raise HTTPException(
        status_code=404,
        detail=f"No product found with id = {updated_product.id}",
    )


if __name__ == '__main__':
    uvicorn.run("main:app", port=8080, reload=True)