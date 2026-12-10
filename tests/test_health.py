
from fastapi.testclient import TestClient

from reliability_control_plane.main import app

# Create a test client for our application
client = TestClient(app)


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "healthy",
        "service": "reliability-control-plane",
        "version": "0.1.0",
    }
