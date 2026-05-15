from fastapi import HTTPException, status
from passlib.context import CryptContext
from app.models.employees import UserRegister, UserResponse
from app.repository.auth import AuthRepository

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")


class AuthController:
    def __init__(self, repo: AuthRepository):
        self.repo = repo

    async def register(self, payload: UserRegister) -> UserResponse:
        # Check if user already exists
        existing_user = await self.repo.find_by_email(payload.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with this email already exists"
            )

        # Hash password and create user
        hashed_password = pwd_context.hash(payload.password)
        user = await self.repo.create_user(payload.email, hashed_password)
        return user
