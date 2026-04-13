from fastapi import FastAPI
from app.api.routes import user, product, order
from app.core.database import Base, engine
from app.models import user as user_model, product as product_model, order as order_model

app = FastAPI(
    title="Smart Order Management System",
    version="1.0.0"
)

app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(product.router, prefix="/products", tags=["Products"])
app.include_router(order.router, prefix="/orders", tags=["Orders"])

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Smart Order System is running 🚀"}
