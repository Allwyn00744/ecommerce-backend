from pydantic import BaseModel


class OrderItemResponse(BaseModel):

    product_name: str

    quantity: int

    price: float


class OrderResponse(BaseModel):

    order_id: int

    total_amount: float

    status: str

    items: list[OrderItemResponse]

    class Config:
        from_attributes = True