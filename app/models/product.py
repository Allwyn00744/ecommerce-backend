from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime, timezone

from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    description = Column(String(500))

    price = Column(Float, nullable=False)

    stock = Column(Integer, nullable=False)

    category = Column(String(100),index=True)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )