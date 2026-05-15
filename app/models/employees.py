# Model intheritence fix needed

import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

class Employee(BaseModel):
    employeeId: int
    name: str
    email: EmailStr
    department: str
    position: str
    status: str = "Active"

class EmployeeCreate(Employee):
    employeeId: str = Field(..., json_schema_extra={"example": "EMP12345"})
    name: str = Field(..., min_length=2, json_schema_extra={"example": "John Doe"})
    email: EmailStr = Field(..., json_schema_extra={"example": "john.doe@example.com"})
    department: str = Field(..., json_schema_extra={"example": "Engineering"})
    position: str = Field(..., json_schema_extra={"example": "Software Engineer"})
    status: str = Field(default="Active", json_schema_extra={"example": "Active"})
    createdAt: datetime.datetime = Field(default_factory=lambda: datetime.now(datetime.timezone.utc), json_schema_extra={"example": "2023-01-01T00:00:00Z"})

class EmployeeUpdate(Employee):
    employeeId: Optional[str] = Field(default=None, json_schema_extra={"example": "EMP12345"})
    name: Optional[str] = Field(default=None, min_length=2, json_schema_extra={"example": "John Doe"})
    email: Optional[EmailStr] = Field(default=None, json_schema_extra={"example": "john.doe@example.com"})
    department: Optional[str] = Field(default=None, json_schema_extra={"example": "Engineering"})
    position: Optional[str] = Field(default=None, json_schema_extra={"example": "Software Engineer"})
    status: Optional[str] = Field(default=None, json_schema_extra={"example": "Active"})
    createdAt: Optional[datetime.datetime] = Field(default=None, json_schema_extra={"example": "2023-01-01T00:00:00Z"})

class EmployeeResponse(Employee):
    employeeId: str
    name: str
    email: str
    department: str
    position: str
    status: str
    createdAt: str


class UserRegister(BaseModel):
    email: EmailStr = Field(..., json_schema_extra={"example": "user@example.com"})
    password: str = Field(..., min_length=8, json_schema_extra={"example": "password123"})


class UserResponse(BaseModel):
    id: str
    email: str


class LoginRequest(BaseModel):
    email: EmailStr = Field(..., json_schema_extra={"example": "user@example.com"})
    password: str = Field(..., json_schema_extra={"example": "password123"})


class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"