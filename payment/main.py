from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from redis_om import get_redis_connection,HashModel
from starlette.requests import Request
import requests
import json

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# this should be a diffrent database
redis = get_redis_connection(
    host="redis-16862.c277.us-east-1-3.ec2.cloud.redislabs.com",
    port=16862,
    password="PASSWORD", # CHANGE PASSWORD AND HOST TO DEPLOY
    decode_responses= True
)

class Order(HashModel):
    product_id:str
    price:float
    fee: float
    total: float
    quantity: int
    status: str # pending, completed, refunded -> I will create an Enum Object Soon

    class Meta:
        database: redis

@app.post('/orders')
async def create(request: Request): # id, quantity
    body = await  request.json()
    req = requests.get(f"http://localhost:8000/products/{body['id']}")
    product = req.json()
    order = Order(
        product_id=body["id"],
        price=product['price'],
        fee=0.2 * product['price'],
        total=1.2 * product['price'],
        quantity=body['quantity'],
        status='pending'
    )
    order.save()
    return order
