from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.utils.jwt_handler import get_current_user,get_db

from app.schemas.cart_schema import (
    CartCreate,
    CartResponse
)

from app.services.cart_service import (
    add_to_cart_service,
    get_my_cart_service,
    remove_cart_item_service
)

router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)
@router.post("/", response_model=CartResponse)
def add_to_cart(
    cart: CartCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):

    return add_to_cart_service(
        db=db,
        current_user=current_user,
        product_id=cart.product_id,
        quantity=cart.quantity
    )

@router.get("/", response_model=list[CartResponse])
def get_my_cart(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):

    return get_my_cart_service(
        db,
        current_user
    )

@router.delete("/{cart_id}")
def remove_cart_item(
    cart_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):

    return remove_cart_item_service(
        db,
        current_user,
        cart_id
    )