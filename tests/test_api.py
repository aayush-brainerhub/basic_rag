import pytest
from fastapi.testclient import TestClient
from app.api.main import api
from app.config import settings

client = TestClient(api)

def test_unauthorized_endpoints():
    # Make request without header
    resp = client.post("/chat", json={"question": "Hello"})
    assert resp.status_code == 401

    resp_ingest = client.post("/ingest")
    assert resp_ingest.status_code == 401

def test_authorized_endpoint(monkeypatch):
    monkeypatch.setattr(settings, "API_KEY", "test-key")
    # Make request with correct key (but mock graph call or let it fail 500/or run if configured)
    # The actual behavior for the graph invoke might be mocked or we just want to ensure it doesn't return 401
    resp = client.post("/chat", json={"question": "Hello"}, headers={"X-API-Key": "test-key"})
    assert resp.status_code != 401
