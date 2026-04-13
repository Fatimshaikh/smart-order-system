#app/api/routes/order.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.order import OrderCreate, OrderResponse
from app.models.order import Order
from app.models.product import Product
from app.core.database import get_db

router = APIRouter()

# Create Order
@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == order.product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.stock < order.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock")

    # reduce stock
    product.stock -= order.quantity

    db_order = Order(**order.dict())
    db.add(db_order)

    db.commit()
    db.refresh(db_order)

    return db_order


# Get All Orders
@router.get("/", response_model=list[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()

from app.services.order_service import create_order_service

@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    return create_order_service(order, db)