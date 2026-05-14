from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.cart import Cart
from app.models.product import Product


def add_to_cart_service(
    db: Session,
    current_user,
    product_id: int,
    quantity: int
):

    # Check product exists
    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    # Validate quantity
    if quantity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Invalid quantity"
        )

    # Check stock
    if quantity > product.stock:
        raise HTTPException(
            status_code=409,
            detail="Out of stock"
        )

    cart_item = Cart(
        user_id=current_user.id,
        product_id=product_id,
        quantity=quantity
    )

    db.add(cart_item)

    db.commit()

    db.refresh(cart_item)

    return cart_item

def get_my_cart_service(
    db: Session,
    current_user
):

    cart_items = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).all()

    return cart_items

def remove_cart_item_service(
    db: Session,
    current_user,
    cart_id: int
):

    cart_item = db.query(Cart).filter(
        Cart.id == cart_id,
        Cart.user_id == current_user.id
    ).first()

    if not cart_item:
        raise HTTPException(
            status_code=404,
            detail="Cart item not found"
        )

    db.delete(cart_item)

    db.commit()

    return {
        "message": "Cart item removed"
    }