import pytest
from fastapi.testclient import TestClient
import api
import json

client = TestClient(api.app)

def test_predict_endpoint():
    payload = {
        "avg_speed": 25.0,
        "vehicle_count": 80,
        "occupancy": 0.4,
        "timestamp": "2025-10-16T09:00:00",
        "rain": 0
    }
    resp = client.post("/predict", json=payload)
    assert resp.status_code == 200
    data = resp.json()
    assert "congested" in data
    assert "probability" in data
