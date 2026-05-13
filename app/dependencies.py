from app.controller.employees import EmployeeController
from app.repository.employees import EmployeeRepository
from app.db.mongo_db import get_db


async def get_employee_controller() -> EmployeeController:
    db = await get_db()
    repo = EmployeeRepository(db)
    return EmployeeController(repo)
