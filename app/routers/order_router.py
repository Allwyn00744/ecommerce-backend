from fastapi import APIRouter, Depends
from app.schemas.order_schema import OrderResponse
from fastapi import BackgroundTasks
from sqlalchemy.orm import Session

from app.database import get_db

from app.services.order_service import (
    place_order_service,
    get_my_orders_service
)

from app.utils.jwt_handler import (
    get_current_user
)

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)
@router.post("/place")
def place_order(
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):

    return place_order_service(
        db,
        current_user,
        background_tasks
    )
@router.get("/", response_model=list[OrderResponse])
def get_my_orders(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):

    return get_my_orders_service(
        db,
        current_user
    )