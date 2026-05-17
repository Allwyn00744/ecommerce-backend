from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.models.user import User

from app.utils.jwt_handler import create_access_token


def register_user_service(
    db: Session,
    user
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    new_user = User(

        name=user.name,

        email=user.email,

        password=user.password
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "success": True,
        "message": "User registered successfully"
    }


def login_user_service(
    db: Session,
    form_data
):

    user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not user or user.password != form_data.password:

        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    access_token = create_access_token(
        data={
            "user_id": user.id
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }