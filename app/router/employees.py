from fastapi import APIRouter, Depends, status
from app.models.employees import EmployeeResponse, EmployeeCreate
from app.controller.employees import EmployeeController
from app.dependencies import get_employee_controller

router = APIRouter(prefix="/employees", tags=["employees"])
@router.post("", status_code=status.HTTP_201_CREATED, response_model=EmployeeResponse)
async def create_employee(payload: EmployeeCreate, controller: EmployeeController = Depends(get_employee_controller)) -> EmployeeResponse:
    return await controller.create_employee(payload)