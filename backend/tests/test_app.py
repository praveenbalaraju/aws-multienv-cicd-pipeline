import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import app


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"


def test_info_endpoint():
    client = app.test_client()
    response = client.get("/api/info")
    assert response.status_code == 200
    data = response.get_json()
    assert "environment" in data


def test_get_tasks_fallback():
    client = app.test_client()
    response = client.get("/api/tasks")
    assert response.status_code == 200
    data = response.get_json()
    assert len(data["tasks"]) >= 1
