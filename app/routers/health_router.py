from fastapi import APIRouter

from sqlalchemy import text

from app.database import engine

from app.redis_client import redis_client


router = APIRouter(
    tags=["Health"]
)


@router.get("/health")
def health_check():

    db_status = "ok"

    redis_status = "ok"

    # DATABASE CHECK
    try:

        with engine.connect() as connection:

            connection.execute(
                text("SELECT 1")
            )

    except Exception:

        db_status = "error"

    # REDIS CHECK
    try:

        redis_client.ping()

    except Exception:

        redis_status = "error"

    return {
        "app": "ok",
        "db": db_status,
        "redis": redis_status
    }