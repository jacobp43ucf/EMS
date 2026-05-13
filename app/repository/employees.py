from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models.employees import EmployeeCreate, EmployeeResponse


class EmployeeRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db

    async def create(self, payload: EmployeeCreate) -> EmployeeResponse:
        employee = payload.model_dump()
        result = await self.db.employees.insert_one(employee)
        employee["id"] = str(result.inserted_id)
        return EmployeeResponse(**employee)