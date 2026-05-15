from motor.motor_asyncio import AsyncIOMotorDatabase
from pymongo import ReturnDocument
from app.models.employees import EmployeeCreate, EmployeeResponse


class EmployeeRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db

    async def create(self, payload: EmployeeCreate) -> EmployeeResponse:
        employee = payload.model_dump()
        result = await self.db.employees.insert_one(employee)
        employee["id"] = str(result.inserted_id)
        return EmployeeResponse(**employee)

    async def find_all(self) -> list[dict]:
        cursor = self.db.employees.find({}, {"_id": 0})
        return await cursor.to_list(length=None)

    # Find an employee by employeeId
    async def find_by_employee_id(self, employee_id: str) -> dict | None:
        return await self.db.employees.find_one({"employeeId": employee_id})

    async def update_by_employee_id(self, employee_id: str, update_data: dict) -> dict | None:
        return await self.db.employees.find_one_and_update(
            {"employeeId": employee_id},
            {"$set": update_data},
            return_document=ReturnDocument.AFTER,
        )

    async def delete_by_employee_id(self, employee_id: str) -> bool:
        result = await self.db.employees.delete_one({"employeeId": employee_id})
        return result.deleted_count == 1