import pytest


VALID_EMPLOYEE = {
    "employeeId": "EMP99999",
    "name": "Test Employee",
    "email": "test.employee@example.com",
    "department": "Testing",
    "position": "Test Engineer",
    "status": "Active",
    "createdAt": "2023-01-01T00:00:00Z"
}


@pytest.mark.asyncio
async def test_get_all_employees_returns_200(client):
    response = await client.get("/employees")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


@pytest.mark.asyncio
async def test_get_employee_by_id_returns_200(client):
    # First create an employee
    create_response = await client.post("/employees", json=VALID_EMPLOYEE)
    assert create_response.status_code == 201
    
    # Then get it
    response = await client.get(f"/employees/{VALID_EMPLOYEE['employeeId']}")
    assert response.status_code == 200
    assert response.json()["employeeId"] == VALID_EMPLOYEE["employeeId"]


@pytest.mark.asyncio
async def test_get_employee_by_invalid_id_returns_404(client):
    response = await client.get("/employees/NONEXISTENT")
    assert response.status_code == 404
    assert "detail" in response.json()
