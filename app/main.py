from fastapi import (
    FastAPI,
    Request,
    HTTPException
)
import time

from app.logger import logger

from fastapi.responses import JSONResponse

from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

# Import models
from app.models.user import User
from app.models.product import Product
from app.models.cart import Cart
from app.models.order import Order, OrderItem

# Import routers
from app.routers import product_router

from app.routers import cart_router

from app.routers import order_router

from app.routers import auth_router

from app.routers import health_router

app = FastAPI(
    title="E-commerce Backend API"
)
origins = [

    "http://localhost:3000"
]


app.add_middleware(

    CORSMiddleware,

    allow_origins=origins,

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)
@app.middleware("http")
async def log_requests(
    request: Request,
    call_next
):

    start_time = time.time()

    response = await call_next(request)

    process_time = (
        time.time() - start_time
    ) * 1000

    logger.info(

        f"{request.method} "

        f"{request.url.path} "

        f"{response.status_code} "

        f"{process_time:.2f}ms"
    )

    return response
@app.exception_handler(HTTPException)
async def http_exception_handler(
    request: Request,
    exc: HTTPException
):

    return JSONResponse(

        status_code=exc.status_code,

        content={
            "success": False,
            "message": exc.detail
        }
    )


@app.exception_handler(Exception)
async def global_exception_handler(
    request: Request,
    exc: Exception
):

    logger.error(

        f"ERROR | "

        f"{request.method} "

        f"{request.url.path} | "

        f"{str(exc)}"
    )

    return JSONResponse(

        status_code=500,

        content={
            "success": False,
            "message": "Internal Server Error"
        }
    )
# Create database tables
Base.metadata.create_all(bind=engine)

# Register routers
app.include_router(product_router.router)

app.include_router(cart_router.router)

app.include_router(order_router.router)

app.include_router(auth_router.router)

app.include_router(health_router.router)