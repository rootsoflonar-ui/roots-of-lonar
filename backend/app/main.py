from fastapi import FastAPI
from product.schemas import Product

app = FastAPI(title="Roots of lonar0")

@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/products/{product_id}")
def get_product(product_id:int):
    return {"product id":product_id, "name":"Turmeric powder","price":10.99}

@app.post("/products/")
def create_product(product: Product):
    return product