from fastapi import FastAPI
from app.database import SessionLocal
from app.models import Product

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Inventory System Running"}

@app.get("/products")
@app.get("/products/{product_id}")
def get_product(product_id: int):
    db = SessionLocal()

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    db.close()

    if product:
        return {
            "id": product.id,
            "name": product.name,
            "price": float(product.price),
            "stock": product.stock
        }

    return {"message": "Product Not Found"}
def get_products():
    db = SessionLocal()

    products = db.query(Product).all()

    result = []

    for p in products:
        result.append({
            "id": p.id,
            "name": p.name,
            "price": float(p.price),
            "stock": p.stock
        })

    db.close()

    return result
@app.post("/products")
def add_product(name: str, price: float, stock: int):
    db = SessionLocal()

    product = Product(
        name=name,
        price=price,
        stock=stock
    )

    db.add(product)
    db.commit()

    db.close()

    return {"message": "Product Added Successfully"}
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    db = SessionLocal()

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        db.close()
        return {"message": "Product Not Found"}

    db.delete(product)
    db.commit()
    db.close()

    return {"message": "Product Deleted Successfully"}