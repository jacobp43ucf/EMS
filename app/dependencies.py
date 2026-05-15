from app.controller.employees import EmployeeController
from app.controller.auth import AuthController
from app.repository.employees import EmployeeRepository
from app.repository.auth import AuthRepository
from app.db.mongo_db import get_db


async def get_employee_controller() -> EmployeeController:
    db = await get_db()
    repo = EmployeeRepository(db)
    return EmployeeController(repo)


async def get_auth_controller() -> AuthController:
    db = await get_db()
    repo = AuthRepository(db)
    return AuthController(repo)
