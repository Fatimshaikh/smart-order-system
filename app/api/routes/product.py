#app/api/routes/product.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.product import ProductCreate, ProductResponse
from app.models.product import Product
from app.core.database import get_db
from app.core.redis import redis_client
import json
from app.services.product_service import create_product_service

router = APIRouter()

# Create Product
@router.post("/", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# Get All Products
@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):

    cached_products = redis_client.get("products")

    if cached_products:
        return json.loads(cached_products)

    products = db.query(Product).all()

    redis_client.set("products", json.dumps([
        {
            "id": p.id,
            "name": p.name,
            "price": p.price,
            "stock": p.stock
        } for p in products
    ]), ex=60)

    return products


@router.post("/", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    return create_product_service(product, db)