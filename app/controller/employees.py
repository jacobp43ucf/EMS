from fastapi import HTTPException, status

from app.models.employees import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from app.repository.employees import EmployeeRepository


class EmployeeController:
    def __init__(self, repo: EmployeeRepository):
        self.repo = repo

    async def create_employee(self, payload: EmployeeCreate) -> EmployeeResponse:
        existing_employee = await self.repo.find_by_employee_id(payload.employeeId)
        if existing_employee:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Employee with this ID already exists.")
        employee = await self.repo.create(payload)
        return EmployeeResponse(**employee.model_dump())

    async def get_all_employees(self) -> list[EmployeeResponse]:
        employees = await self.repo.find_all()
        return [EmployeeResponse(**e) for e in employees]

    async def get_employee(self, employee_id: str) -> EmployeeResponse:
        employee = await self.repo.find_by_employee_id(employee_id)
        if not employee:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found.")
        return EmployeeResponse(**employee)

    async def update_employee(self, employee_id: str, payload: EmployeeUpdate) -> EmployeeResponse:
        update_data = {k: v for k, v in payload.model_dump().items() if v is not None}
        updated = await self.repo.update_by_employee_id(employee_id, update_data)
        if not updated:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found.")
        return EmployeeResponse(**updated)

    async def delete_employee(self, employee_id: str) -> None:
        deleted = await self.repo.delete_by_employee_id(employee_id)
        if not deleted:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found.")