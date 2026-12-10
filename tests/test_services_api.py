
import pytest

from fastapi.testclient import TestClient

from reliability_control_plane.main import app, services


client = TestClient(app)


# Reset the in-memory registry before and after each test.
@pytest.fixture(autouse=True)
def reset_services():
    services.clear()
    yield
    services.clear()


PAYMENT_SERVICE = {
    "service_id": "payment-service",
    "name": "Payment Service",
    "description": "Handles customer payment transactions",
    "owner_team": "Payments Engineering",
    "environment": "production",
    "criticality": "high",
    "dependencies": ["order-service", "customer-api"],
}


def test_create_service():
    response = client.post(
        "/api/v1/services",
        json=PAYMENT_SERVICE,
    )

    assert response.status_code == 201
    assert response.json()["service_id"] == "payment-service"


def test_duplicate_service_is_rejected():
    client.post("/api/v1/services", json=PAYMENT_SERVICE)

    response = client.post(
        "/api/v1/services",
        json=PAYMENT_SERVICE,
    )

    assert response.status_code == 409


def test_list_services():
    client.post("/api/v1/services", json=PAYMENT_SERVICE)

    response = client.get("/api/v1/services")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["service_id"] == "payment-service"


def test_get_service_by_id():
    client.post("/api/v1/services", json=PAYMENT_SERVICE)

    response = client.get("/api/v1/services/payment-service")

    assert response.status_code == 200
    assert response.json()["name"] == "Payment Service"


def test_get_unknown_service():
    response = client.get("/api/v1/services/unknown-service")

    assert response.status_code == 404
