from fastapi import HTTPException, status
from passlib.context import CryptContext
from app.models.employees import LoginRequest, LoginResponse, UserRegister, UserResponse
from app.repository.auth import AuthRepository
from app.auth.utils import create_access_token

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

    async def login(self, payload: LoginRequest) -> LoginResponse:
        user = await self.repo.find_by_email(payload.email)
        if not user or not pwd_context.verify(payload.password, user["hashed_password"]):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")

        token = create_access_token(email=user["email"], roles=[])
        return LoginResponse(access_token=token)

    async def get_me(self, email: str) -> UserResponse:
        user = await self.repo.find_by_email(email)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return UserResponse(id=str(user.get("_id", "")), email=user["email"])
