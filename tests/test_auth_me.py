import pytest

VALID_USER = {"email": "test@example.com", "password": "password123"}

@pytest.fixture
async def registered_user(client):
    # Register the user, then log in to get an access token
    await client.post("/auth/register", json=VALID_USER)
    response = await client.post("/auth/login", json=VALID_USER)
    return response.json()["access_token"]  # Return the access token for authenticated requests

async def test_me_with_valid_token_returns_user_info(client, registered_user):
    access_token = registered_user
    headers = {"Authorization": f"Bearer {access_token}"}
    response = await client.get("/auth/me", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == VALID_USER["email"]
    assert "id" in response.json()
    assert "password" not in response.json()  # Ensure password is not returned
    assert "hashed_password" not in response.json()  # Ensure hashed password is not returned