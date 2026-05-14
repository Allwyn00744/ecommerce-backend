from fastapi import FastAPI

from app.database import Base, engine

# Import models
from app.models.user import User
from app.models.product import Product
from app.models.cart import Cart
from app.models.order import Order, OrderItem

# Import routers
from app.routers import (
    product_router,
    cart_router,
    order_router,
    auth_router
)

app = FastAPI(
    title="E-commerce Backend API"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(product_router.router)

app.include_router(cart_router.router)

app.include_router(order_router.router)

app.include_router(auth_router.router)