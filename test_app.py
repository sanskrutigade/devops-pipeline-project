import sys
import os
import pytest

# Ensure the src directory is on the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))

from app import app  # noqa: E402


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


# ── Home Route ────────────────────────────────────────────────────────────────

def test_home_status_code(client):
    response = client.get("/")
    assert response.status_code == 200


def test_home_returns_json(client):
    response = client.get("/")
    assert response.content_type == "application/json"


def test_home_message(client):
    response = client.get("/")
    data = response.get_json()
    assert "message" in data
    assert data["status"] == "running"


# ── Health Route ──────────────────────────────────────────────────────────────

def test_health_status_code(client):
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_healthy(client):
    response = client.get("/health")
    data = response.get_json()
    assert data["status"] == "healthy"
    assert data["uptime"] == "OK"


# ── Info Route ────────────────────────────────────────────────────────────────

def test_info_status_code(client):
    response = client.get("/info")
    assert response.status_code == 200


def test_info_contains_version(client):
    response = client.get("/info")
    data = response.get_json()
    assert "version" in data
    assert data["version"] == "1.0.0"


def test_info_contains_app_name(client):
    response = client.get("/info")
    data = response.get_json()
    assert "app" in data
    assert data["app"] == "DevOps Pipeline Demo"


# ── 404 Route ─────────────────────────────────────────────────────────────────

def test_unknown_route_returns_404(client):
    response = client.get("/unknown-endpoint")
    assert response.status_code == 404
