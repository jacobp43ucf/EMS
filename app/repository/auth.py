from motor.motor_asyncio import AsyncIOMotorDatabase
from app.models.employees import UserRegister, UserResponse


class AuthRepository:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db

    async def find_by_email(self, email: str) -> dict | None:
        return await self.db.users.find_one({"email": email})

    async def create_user(self, email: str, hashed_password: str) -> UserResponse:
        result = await self.db.users.insert_one({
            "email": email,
            "hashed_password": hashed_password
        })
        user_id = str(result.inserted_id)
        return UserResponse(id=user_id, email=email)
