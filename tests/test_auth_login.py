import pytest


VALID_USER = {"email": "test@example.com", "password": "password123"}

@pytest.fixture
async def registered_user(client):
    # Register the user before running the test
    response = await client.post("/auth/register", json=VALID_USER)
    assert response.status_code == 201
    return response.json()

@pytest.mark.asyncio
async def test_login_user_with_valid_credentials(client, registered_user):
    response = await client.post("/auth/login", json=registered_user)
    assert response.status_code == 200

    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"
