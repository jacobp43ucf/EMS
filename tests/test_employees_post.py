
import pytest

VALID_EMPLYOYEE = {
    "employeeId": "EMP12345",
    "name": "John Doe",
    "email": "john.doe@example.com",
    "department": "Engineering",
    "position": "Software Engineer",
    "status": "Active",
    "createdAt": "2023-01-01T00:00:00Z"
}

# Success 201
@pytest.mark.asyncio
async def test_create_employee_returns_status_201_and_shape(client, test_db):
    response = await client.post("/employees", json=VALID_EMPLYOYEE)
    assert response.status_code == 201
    assert response.json() == VALID_EMPLYOYEE

# Persistence test - check if the employee is actually created in the database
@pytest.mark.asyncio
async def test_create_employee_persistence(client, test_db):
    # Create employee
    response = await client.post("/employees", json=VALID_EMPLYOYEE)
    assert response.status_code == 201
    
    # Check if employee is in the database
    stored_employee = await test_db.employees.find_one({"employeeId": VALID_EMPLYOYEE["employeeId"]})
    assert stored_employee is not None
    assert stored_employee["employeeId"] == VALID_EMPLYOYEE["employeeId"]
    assert stored_employee["name"] == VALID_EMPLYOYEE["name"]
    assert stored_employee["email"] == VALID_EMPLYOYEE["email"]
    assert stored_employee["department"] == VALID_EMPLYOYEE["department"]
    assert stored_employee["position"] == VALID_EMPLYOYEE["position"]
    assert stored_employee["status"] == VALID_EMPLYOYEE["status"]
    # assert stored_employee["createdAt"] == VALID_EMPLYOYEE["createdAt"]
    # Re-check on Pydantic model

@pytest.mark.asyncio
async def test_create_employee_none_required_field(client):
    invalid_employee = VALID_EMPLYOYEE.copy()
    del invalid_employee["employeeId"]  # Remove required field
    response = await client.post("/employees", json=invalid_employee)
    assert response.status_code == 422  # Unprocessable Entity

@pytest.mark.asyncio
async def test_create_employee_invalid_email(client):
    invalid_employee = VALID_EMPLYOYEE.copy()
    invalid_employee["email"] = "invalid-email"  # Invalid email format

    response = await client.post("/employees", json=invalid_employee)
    assert response.status_code == 422  # Unprocessable Entity
    assert "email" in response.json()["detail"][0]["loc"]  # Check that the error is related to the email field

# Validation test - short name field DRIVING TEST
@pytest.mark.asyncio
async def test_create_employee_short_name(client):
    invalid_employee = VALID_EMPLYOYEE.copy()
    invalid_employee1 = VALID_EMPLYOYEE.copy()
    invalid_employee2 = VALID_EMPLYOYEE.copy()
    invalid_employee["name"] = ""  # Too short
    invalid_employee1["name"] = "J"  # Too short
    invalid_employee2["name"] = "JP"  # Allowed

    response = await client.post("/employees", json=invalid_employee)
    response1 = await client.post("/employees", json=invalid_employee1)
    response2 = await client.post("/employees", json=invalid_employee2)

    assert response.status_code == 422  # Unprocessable Entity
    assert response1.status_code == 422  # Unprocessable Entity
    assert response2.status_code == 201  # Created

    assert "name" in response.json()["detail"][0]["loc"]  # Check that the error is related to the name field
    assert "name" in response1.json()["detail"][0]["loc"]

# Duplicate employeeId test - should return 409 conflict
@pytest.mark.asyncio
async def test_create_employee_duplicate_employeeId(client, test_db):
    # Create employee
    response1 = await client.post("/employees", json=VALID_EMPLYOYEE)
    assert response1.status_code == 201
    
    # Try to create another employee with the same employeeId
    response2 = await client.post("/employees", json=VALID_EMPLYOYEE)
    assert response2.status_code == 409  # Conflict