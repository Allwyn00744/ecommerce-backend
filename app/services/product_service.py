from sqlalchemy.orm import Session
from fastapi import HTTPException
import json

from sqlalchemy.orm import Session
from app.models.product import Product
from app.redis_client import redis_client
from app.models.product import Product
from app.schemas.product_schema import ProductCreate


def create_product_service(
    db: Session,
    product: ProductCreate
):

    new_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock,
        category=product.category
    )

    db.add(new_product)

    db.commit()

    db.refresh(new_product)

    invalidate_product_cache(new_product.id)

    return new_product

def get_all_products_service(db: Session):

    products = db.query(Product).all()

    return products

def get_single_product_service(
    db: Session,
    product_id: int
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product




def get_filtered_products_service(
    db: Session,
    category: str = None,
    min_price: float = None,
    max_price: float = None,
    search: str = None
):

    query = db.query(Product)

    # Filter by category
    if category:
        query = query.filter(
            Product.category == category
        )

    # Filter by minimum price
    if min_price:
        query = query.filter(
            Product.price >= min_price
        )

    # Filter by maximum price
    if max_price:
        query = query.filter(
            Product.price <= max_price
        )

    # Search by product name
    if search:
        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    products = query.all()

    return products



def get_single_product_service(
    db: Session,
    product_id: int
):

    cache_key = f"product:{product_id}"

    try:

        cached_product = redis_client.get(cache_key)

        if cached_product:

            print("CACHE HIT")

            return json.loads(cached_product)

    except Exception as e:

        print("Redis Error:", e)

    print("CACHE MISS / REDIS DOWN")

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product_data = {
        "id": product.id,
        "name": product.name,
        "description": product.description,
        "price": product.price,
        "stock": product.stock,
        "category": product.category
    }

    try:

        redis_client.setex(
            cache_key,
            60,
            json.dumps(product_data)
        )

    except Exception as e:

        print("Redis Save Error:", e)

    return product_data

def invalidate_product_cache(product_id: int):

    redis_client.delete("products:list")

    redis_client.delete(f"product:{product_id}")


def update_product_service(
    db: Session,
    product_id: int,
    product_data
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    product.name = product_data.name
    product.description = product_data.description
    product.price = product_data.price
    product.stock = product_data.stock
    product.category = product_data.category

    db.commit()

    db.refresh(product)

    # CACHE INVALIDATION
    invalidate_product_cache(product.id)

    return product
def delete_product_service(
    db: Session,
    product_id: int
):

    product = db.query(Product).filter(
        Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db.delete(product)

    db.commit()

    # CACHE INVALIDATION
    invalidate_product_cache(product_id)

    return {
        "message": "Product deleted"
    }
