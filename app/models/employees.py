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
    employeeId: str = Field(..., json_schema_extra={"example": "EMP12345"})
    name: str = Field(..., min_length=2, json_schema_extra={"example": "John Doe"})
    email: EmailStr = Field(..., json_schema_extra={"example": "john.doe@example.com"})
    department: str = Field(..., json_schema_extra={"example": "Engineering"})
    position: str = Field(..., json_schema_extra={"example": "Software Engineer"})
    status: str = Field(default="Active", json_schema_extra={"example": "Active"})
    createdAt: datetime.datetime = Field(default_factory=lambda: datetime.datetime.now(datetime.timezone.utc), json_schema_extra={"example": "2023-01-01T00:00:00Z"})

class EmployeeUpdate(BaseModel):
    employeeId: Optional[str] = Field(..., example="EMP12345")
    name: Optional[str] = Field(..., example="John Doe")
    email: Optional[EmailStr] = Field(..., example="john.doe@example.com")
    department: Optional[str] = Field(..., example="Engineering")
    position: Optional[str] = Field(..., example="Software Engineer")
    status: Optional[str] = Field(default="Active", example="Active")
    createdAt: Optional[datetime.datetime] = Field(default_factory= lambda: datetime.now(datetime.timezone.utc), example="2023-01-01T00:00:00Z")

class EmployeeResponse(BaseModel):
    employeeId: str
    name: str
    email: str
    department: str
    position: str
    status: str
    createdAt: str