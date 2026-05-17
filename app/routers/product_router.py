from fastapi import APIRouter, Depends,Request,HTTPException

from sqlalchemy.orm import Session
import time
request_store = {}

from app.database import get_db

from app.schemas.product_schema import (
    ProductCreate,
    ProductResponse
)

from app.services.product_service import (
    create_product_service,
    get_products_service,
    get_single_product_service,
    update_product_service,
    delete_product_service
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post("/", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    return create_product_service(
        db,
        product
    )


@router.get("/")
def get_products(

    request: Request,

    page: int = 1,
    limit: int = 10,

    category: str = None,

    min_price: float = None,
    max_price: float = None,

    search: str = None,

    sort_by: str = None,
    order: str = "asc",

    db: Session = Depends(get_db)
):

    client_ip = request.client.host

    current_time = time.time()

    RATE_LIMIT = 10

    WINDOW_SIZE = 60


    if client_ip not in request_store:

        request_store[client_ip] = {
            "count": 1,
            "start_time": current_time
        }

    else:

        elapsed_time = (
            current_time
            - request_store[client_ip]["start_time"]
        )

        # Reset after 60 seconds
        if elapsed_time > WINDOW_SIZE:

            request_store[client_ip] = {
                "count": 1,
                "start_time": current_time
            }

        else:

            request_store[client_ip]["count"] += 1

            if request_store[client_ip]["count"] > RATE_LIMIT:

                raise HTTPException(
                    status_code=429,
                    detail="Too Many Requests"
                )

    return get_products_service(
        db,

        page,
        limit,

        category,

        min_price,
        max_price,

        search,

        sort_by,
        order
    )


@router.get("/{product_id}")
def get_single_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    return get_single_product_service(
        db,
        product_id
    )


@router.put("/{product_id}")
def update_product(
    product_id: int,
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    return update_product_service(
        db,
        product_id,
        product
    )


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    return delete_product_service(
        db,
        product_id
    )