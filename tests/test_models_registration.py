import pytest
from app.models.employees import (
    Employee,
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse,
    UserRegister,
    UserResponse,
)


def test_employee_model_is_valid():
    """Test that Employee model can be instantiated"""
    employee = Employee(
        employeeId=1,
        name="John Doe",
        email="john@example.com",
        department="Engineering",
        position="Engineer",
        status="Active"
    )
    assert employee.employeeId == 1
    assert employee.name == "John Doe"


def test_employee_create_model_requires_fields():
    """Test that EmployeeCreate enforces required fields"""
    with pytest.raises(Exception):  # Pydantic validation error
        EmployeeCreate(
            employeeId="EMP001",
            email="test@example.com"
            # Missing required fields: name, department, position
        )


def test_employee_response_model_is_valid():
    """Test that EmployeeResponse model works"""
    response = EmployeeResponse(
        employeeId="EMP001",
        name="Jane Doe",
        email="jane@example.com",
        department="Engineering",
        position="Engineer",
        status="Active",
        createdAt="2023-01-01T00:00:00Z"
    )
    assert response.employeeId == "EMP001"


def test_user_register_model_is_valid():
    """Test that UserRegister model works"""
    user = UserRegister(
        email="user@example.com",
        password="securepassword123"
    )
    assert user.email == "user@example.com"


def test_user_response_model_is_valid():
    """Test that UserResponse model works"""
    user = UserResponse(
        id="12345",
        email="user@example.com"
    )
    assert user.id == "12345"
    assert user.email == "user@example.com"
