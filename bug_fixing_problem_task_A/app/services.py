
from fastapi import HTTPException
from app.database import db


async def get_product_details(product_id: int):

    # Fetch product from database
    product = await db.get_product(product_id)

    # Check if product exists
    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


async def purchase_product(product_id: int):

    # Update stock safely
    result = await db.update_stock(product_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if result is False:
        raise HTTPException(
            status_code=409,
            detail="Insufficient stock"
        )

    return {
        "message": "Purchase successful",
        "product_id": product_id
    }


async def search_products(name: str):

    if not name or not name.strip():
        raise HTTPException(
            status_code=400,
            detail="Product name cannot be empty"
        )

    products = await db.search_product(name)

    return products

