from sqlalchemy.orm import Session
from fastapi import HTTPException
import json
import time

from app.redis_client import redis_client
from sqlalchemy import asc, desc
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

def get_products_service(
    db: Session,

    page: int = 1,
    limit: int = 10,

    category: str = None,

    min_price: float = None,
    max_price: float = None,

    search: str = None,

    sort_by: str = None,
    order: str = "asc"
):
    

    if limit > 50:
        limit = 50

    offset = (page - 1) * limit

    query = db.query(
    Product.id,
    Product.name,
    Product.price
)

    # Filtering
    if category:

        query = query.filter(
            Product.category == category
        )

    if min_price:

        query = query.filter(
            Product.price >= min_price
        )

    if max_price:

        query = query.filter(
            Product.price <= max_price
        )

    # Search
    if search:

        query = query.filter(
            Product.name.ilike(f"%{search}%")
        )

    # Sorting
    allowed_sort_fields = [
        "price",
        "created_at",
        "name"
    ]

    if sort_by:

        if sort_by not in allowed_sort_fields:

            raise HTTPException(
                status_code=400,
                detail="Invalid sort field"
            )

        column = getattr(Product, sort_by)

        if order == "desc":

            query = query.order_by(
                desc(column)
            )

        else:

            query = query.order_by(
                asc(column)
            )

    total = query.count()

    start_time = time.time()

    products = query.offset(
        offset
    ).limit(
        limit
    ).all()

    end_time = time.time()

    query_time = end_time - start_time

    print(f"Query took {query_time:.4f} seconds")
    product_list = []

    for product in products:

        product_list.append({
            "id": product.id,
            "name": product.name,
            "price": product.price
        })

    return {
        "success": True,
        "message": "Products fetched successfully",
        "data": product_list,
        "meta": {
            "page": page,
            "limit": limit,
            "total": total
        }
    }

def invalidate_product_cache(product_id: int):

    redis_client.delete("products:list")

    redis_client.delete(f"product:{product_id}")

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
