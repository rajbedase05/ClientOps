
from app.app import app


def test_home_page():
    app.testing = True
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Welcome to ClientOps" in response.data


def test_health_api():
    app.testing = True
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200

    data = response.get_json()

    assert data["application"] == "ClientOps"
    assert data["status"] == "healthy"

