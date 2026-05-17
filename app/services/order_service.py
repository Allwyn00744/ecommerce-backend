from sqlalchemy.orm import Session,joinedload
from fastapi import HTTPException
from fastapi import BackgroundTasks

from app.models.cart import Cart
from app.models.order import Order, OrderItem
from app.models.product import Product
from app.services.email_service import (
    send_order_email
)


def place_order_service(
    db: Session,
    current_user,
    background_tasks: BackgroundTasks
):

    # Read user cart
    cart_items = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).all()

    if not cart_items:
        raise HTTPException(
            status_code=400,
            detail="Cart is empty"
        )

    total_amount = 0

    # Validate stock
    for item in cart_items:

        product = db.query(Product).filter(
            Product.id == item.product_id
        ).first()

        if item.quantity > product.stock:
            raise HTTPException(
                status_code=409,
                detail=f"{product.name} out of stock"
            )

        total_amount += (
            product.price * item.quantity
        )

    # Create order
    order = Order(
        user_id=current_user.id,
        total_amount=total_amount
    )

    db.add(order)

    db.commit()

    db.refresh(order)

    # Create order items
    for item in cart_items:

        product = db.query(Product).filter(
            Product.id == item.product_id
        ).first()

        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=item.quantity,
            price=product.price
        )

        db.add(order_item)

        # Reduce stock
        product.stock -= item.quantity

        # Remove cart item
        db.delete(item)

    db.commit()

    # Send confirmation email
    background_tasks.add_task(
    send_order_email,
    current_user.email,
    current_user.name,
    order.id,
    total_amount
    )
    return {
        "message": "Order placed successfully",
        "order_id": order.id
    }


def get_my_orders_service(
    db: Session,
    current_user
):

    orders = db.query(Order).options(

        joinedload(Order.items)
        .joinedload(OrderItem.product)

    ).filter(

        Order.user_id == current_user.id

    ).all()

    result = []

    for order in orders:

        result.append({

            "order_id": order.id,

            "total_amount": order.total_amount,

            "status": order.status,

            "items": [

                {
                    "product_name": item.product.name,
                    "quantity": item.quantity,
                    "price": item.price
                }

                for item in order.items
            ]
        })

    return result