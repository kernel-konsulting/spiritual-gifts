"""Smoke tests for the FastAPI app: /health and the mounted static site."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_static_frontend_mounted_at_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Spiritual Gifts Assessment" in response.text
