
from app.models.employees import EmployeeCreate, EmployeeResponse
from app.repository.employees import EmployeeRepository


class EmployeeController:
    def __init__(self, repo: EmployeeRepository):
        self.repo = repo
    
    async def create_employee(self, payload: EmployeeCreate) -> EmployeeResponse:
        existing_employee = await self.repo.find_by_employee_id(payload.employeeId)
        if existing_employee:
            raise ValueError("Employee with this ID already exists.")
        employee = await self.repo.create(payload)
        return EmployeeResponse(**employee.dict())