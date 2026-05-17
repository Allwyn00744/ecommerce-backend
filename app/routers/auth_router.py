from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from fastapi.security import OAuth2PasswordRequestForm

from app.database import get_db

from app.schemas.user_schema import UserCreate

from app.services.auth_service import (

    register_user_service,

    login_user_service
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    return register_user_service(
        db,
        user
    )


@router.post("/login")
def login_user(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    return login_user_service(
        db,
        form_data
    )