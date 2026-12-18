from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, ConfigDict

app = FastAPI(title='Product CRUD Mini Capstone', version='1.0.0')
products: dict[int, 'Product'] = {}
next_id = 1

class ProductInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra='forbid')
    name: str = Field(min_length=2, max_length=100)
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    category: str = Field(min_length=2, max_length=50)

class Product(ProductInput):
    id: int

@app.post('/products', response_model=Product, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductInput):
    global next_id
    product = Product(id=next_id, **payload.model_dump())
    products[next_id] = product
    next_id += 1
    return product

@app.get('/products', response_model=list[Product])
def list_products():
    return list(products.values())

@app.get('/products/{product_id}', response_model=Product)
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail='Product not found')
    return products[product_id]

@app.put('/products/{product_id}', response_model=Product)
def update_product(product_id: int, payload: ProductInput):
    if product_id not in products:
        raise HTTPException(status_code=404, detail='Product not found')
    product = Product(id=product_id, **payload.model_dump())
    products[product_id] = product
    return product

@app.delete('/products/{product_id}', status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(status_code=404, detail='Product not found')
    del products[product_id]
