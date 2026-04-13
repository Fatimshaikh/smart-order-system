from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.order import Order
from app.models.product import Product
from app.schemas.order import OrderCreate
from app.core.rabbitmq import publish_message


def create_order_service(order: OrderCreate, db: Session):

    product = db.query(Product).filter(Product.id == order.product_id).first()

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.stock < order.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock")

    # Reduce stock
    product.stock -= order.quantity

    db_order = Order(**order.dict())

    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    # ✅ FIX: Move here
    publish_message({
        "order_id": db_order.id,
        "status": "processing"
    })

    return db_order