from app.models.users import UserInDB
from motor.motor_asyncio import AsyncIOMotorDatabase
from models.users import ActivityLogEntry, UserCreate, UserResponse
from fastapi import HTTPException, status

class DuplicateEmailErro(Exception):
    pass

class UserRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db

    async def create_user(self, user: UserCreate) -> UserResponse:
        existing_user = await self.db.users.find_one({"email": user.email})
        if existing_user:
            return none

        result = await self.db.users.insert_one(user.model_dump())
        return str(result.inserted_id)
    
    async def get_user_by_email(self, email: str) -> UserInDB | None:
        user_data = await self.db.users.find_one({"email": email})
        if user_data:
            user_data["id"] = str(user_data["_id"])
            return UserInDB(**user_data)
        return None

    async def log_activity(self, email: str, activity: str) -> None:
        log_entry = ActivityLogEntry(email=email, activity=activity)
        await self.db.activity_logs.insert_one(log_entry.model_dump())


    