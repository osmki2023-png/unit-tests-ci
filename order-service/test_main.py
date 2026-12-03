import requests
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

PRODUCT_URL = "http://localhost:8080/products/1"


def test_create_order_success(requests_mock):
    requests_mock.get(PRODUCT_URL, json={"id": 1, "name": "Laptop", "price": 100.0})

    response = client.post("/orders", json=[{"product_id": 1, "quantity": 2}])

    assert response.status_code == 201
    data = response.json()
    assert data["total_amount"] == 200.0
    assert "deliveryDate" in data


def test_create_order_product_not_found(requests_mock):
    requests_mock.get(PRODUCT_URL, status_code=404)

    response = client.post("/orders", json=[{"product_id": 1, "quantity": 2}])

    assert response.status_code == 400


def test_create_order_service_unavailable(requests_mock):
    requests_mock.get(PRODUCT_URL, exc=requests.exceptions.ConnectionError)

    response = client.post("/orders", json=[{"product_id": 1, "quantity": 2}])

    assert response.status_code == 503
