
from fastapi import FastAPI
from app.services import get_product_details, purchase_product
from app.schemas import PurchaseRequest
from app.services import search_products

app = FastAPI(title="Bug Fixing Project")


@app.get("/")
async def home():
    return {"message": "Bug Fixing API is running"}

@app.get("/products/search")
async def search_product(name: str):

    return await search_products(name)

@app.get("/products/{product_id}")
async def get_product(product_id: int):

    return await get_product_details(product_id)


@app.post("/purchase")
async def purchase(request: PurchaseRequest):

    return await purchase_product(request.product_id)


