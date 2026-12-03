from datetime import date, timedelta
from typing import List

import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

PRODUCT_URL = "http://localhost:8080/products"


class OrderItem(BaseModel):
    product_id: int
    quantity: int


class Order(BaseModel):
    id: int
    items: List[OrderItem]
    total_amount: float
    deliveryDate: str


orders = {}
counter = 0


@app.get("/orders")
def get_orders():
    return list(orders.values())


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    if order_id not in orders:
        raise HTTPException(status_code=404, detail="Order not found")
    return orders[order_id]


@app.post("/orders", status_code=201)
def create_order(items: List[OrderItem]):
    global counter
    total = 0.0

    for item in items:
        try:
            response = requests.get(f"{PRODUCT_URL}/{item.product_id}")
        except requests.exceptions.RequestException:
            raise HTTPException(status_code=503, detail="Product service is unavailable")

        if response.status_code == 404:
            raise HTTPException(status_code=400, detail="Product not found")
        if response.status_code != 200:
            raise HTTPException(status_code=503, detail="Product service is unavailable")

        product = response.json()
        total += product["price"] * item.quantity

    counter += 1
    delivery_date = (date.today() + timedelta(days=5)).isoformat()
    order = Order(id=counter, items=items, total_amount=total, deliveryDate=delivery_date)
    orders[counter] = order
    return order
