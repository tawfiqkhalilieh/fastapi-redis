from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from redis_om import get_redis_connection,HashModel

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
redis = get_redis_connection(
    host="redis-16862.c277.us-east-1-3.ec2.cloud.redislabs.com",
    port=16862,
    password="PASSWORD", # change host and password to deploy
    decode_responses= True
)

class Product(HashModel):
    name:str
    price:float
    quantity: int

    class Meta:
        database = redis

def format(pk: str):
    product = Product.get(pk)
    return {
        'id': product.pk,
        'name': product.name,
        'price': product.price,
        'quantity': product.quantity
    }
@app.get('/')
def products():
    return [format(pk) for pk in Product.all_pks()]

@app.post('/products')
def create(product: Product):
    return product.save()

@app.get('/products/{pk}')
def get(pk:str):
    return Product.get(pk)

@app.delete('/products/{pk}')
def delete(pk :str):
    return Product.delete(pk)
