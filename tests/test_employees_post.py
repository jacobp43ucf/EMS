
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
async def test_create_employee_missing_required_field(client):
    invalid_employee = VALID_EMPLYOYEE.copy()
    del invalid_employee["employeeId"]  # Remove required field
    response = await client.post("/employees", json=invalid_employee)
    assert response.status_code == 422  # Unprocessable Entity