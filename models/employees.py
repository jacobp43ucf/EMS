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
    name: str = Field(..., example="John Doe")
    email: EmailStr = Field(..., example="john.doe@example.com")
    department: str = Field(..., example="Engineering")
    position: str = Field(..., example="Software Engineer")
    status: str = Field(default="Active", example="Active")
    createdAt: datetime = Field(default_factory= lambda: datetime.now(datetime.timezone.utc), example="2023-01-01T00:00:00Z")

class EmployeeUpdate(BaseModel):
    employeeId: Optional[str] = Field(..., example="EMP12345")
    name: Optional[str] = Field(..., example="John Doe")
    email: Optional[EmailStr] = Field(..., example="john.doe@example.com")
    department: Optional[str] = Field(..., example="Engineering")
    position: Optional[str] = Field(..., example="Software Engineer")
    status: Optional[str] = Field(default="Active", example="Active")
    createdAt: Optional[datetime] = Field(default_factory= lambda: datetime.now(datetime.timezone.utc), example="2023-01-01T00:00:00Z")

class EmployeeResponse(BaseModel):
    employee: str
    createdAt: datetime = Field(default_factory= lambda: datetime.now(datetime.timezone.utc), example="2023-01-01T00:00:00Z")