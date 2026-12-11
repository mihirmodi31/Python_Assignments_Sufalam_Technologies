
import asyncio


class AsyncDBClient:

    def __init__(self):
        self.products = {
            1: {"id": 1, "name": "Laptop", "stock": 10},
            2: {"id": 2, "name": "Mobile", "stock": 5},
            3: {"id": 3, "name": "Keyboard", "stock": 0}
        }

        self.lock = asyncio.Lock()

    async def get_product(self, product_id: int):

        await asyncio.sleep(0.01)

        return self.products.get(product_id)

    async def update_stock(self, product_id: int):

        async with self.lock:

            product = self.products.get(product_id)

            if product is None:
                return None

            if product["stock"] <= 0:
                return False

            product["stock"] -= 1

            return True

    
    async def search_product(self, name: str):

        # Simulate a parameterized database query
        query = "SELECT * FROM products WHERE name = ?"

        params = (name,)

        # Simulate async database execution
        await asyncio.sleep(0.01)

        # Mock database safely uses the parameter separately
        return [
            product
            for product in self.products.values()
            if product["name"] == params[0]
        ]



# Create database instance
db = AsyncDBClient()
