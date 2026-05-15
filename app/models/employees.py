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

class EmployeeCreate(BaseModel):
    employeeId: str = Field(..., example="EMP12345")
    name: str = Field(..., min_length=2, example="John Doe")
    email: EmailStr = Field(..., example="john.doe@example.com")
    department: str = Field(..., example="Engineering")
    position: str = Field(..., example="Software Engineer")
    status: str = Field(default="Active", example="Active")
    createdAt: datetime.datetime = Field(default_factory=lambda: datetime.now(datetime.timezone.utc), example="2023-01-01T00:00:00Z")

class EmployeeUpdate(BaseModel):
    employeeId: Optional[str] = Field(default=None, example="EMP12345")
    name: Optional[str] = Field(default=None, min_length=2, example="John Doe")
    email: Optional[EmailStr] = Field(default=None, example="john.doe@example.com")
    department: Optional[str] = Field(default=None, example="Engineering")
    position: Optional[str] = Field(default=None, example="Software Engineer")
    status: Optional[str] = Field(default=None, example="Active")
    createdAt: Optional[datetime.datetime] = Field(default=None, example="2023-01-01T00:00:00Z")

class EmployeeResponse(BaseModel):
    employeeId: str
    name: str
    email: str
    department: str
    position: str
    status: str
    createdAt: str


class UserRegister(BaseModel):
    email: EmailStr = Field(..., example="user@example.com")
    password: str = Field(..., min_length=8, example="password123")


class UserResponse(BaseModel):
    id: str
    email: str