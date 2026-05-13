from fastapi.testclient import TestClient
from app.main import app

async def test_health_returns_ok(): # name of unit test case
    client = TestClient(app)

    response = client.get("/health")
    assert response.status_code == 200 # actual test
    assert response.json() == {"status": "ok"} # expected result

async def test_health_endpoint_returns_json_content_type():
    client = TestClient(app)

    response = client.get("/health")
    assert response.status_code == 200
    assert response.headers["Content-Type"] == "application/json"