from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.product_schema import (
    ProductCreate,
    ProductResponse
)

from app.services.product_service import (
    create_product_service,
    get_all_products_service,
    get_single_product_service,
    get_filtered_products_service,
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

    return create_product_service(db, product)

@router.get("/", response_model=list[ProductResponse])
def get_products(db: Session = Depends(get_db)):

    return get_all_products_service(db)

@router.get("/{product_id}", response_model=ProductResponse)
def get_single_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    return get_single_product_service(
        db,
        product_id
    )

@router.get("/", response_model=list[ProductResponse])
def get_products(
    category: str = None,
    min_price: float = None,
    max_price: float = None,
    search: str = None,
    db: Session = Depends(get_db)
):

    return get_filtered_products_service(
        db=db,
        category=category,
        min_price=min_price,
        max_price=max_price,
        search=search
    )

@router.get("/")
def get_products(
    db: Session = Depends(get_db)
):

    return get_products_service(db)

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