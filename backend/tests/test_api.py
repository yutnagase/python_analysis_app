import pytest
from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)

def test_read_data():
    """データ取得APIのテスト"""
    response = client.get("/data")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "prefecture" in data
    assert "birth_rate" in data
    assert len(data["prefecture"]) > 0

def test_health_check():
    """ヘルスチェックAPIのテスト"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
    assert data["status"] == "healthy"