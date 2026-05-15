from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from app.models.employees import LoginRequest, LoginResponse, UserRegister, UserResponse
from app.controller.auth import AuthController
from app.dependencies import get_auth_controller, get_current_email
from jose import JWTError

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
async def register(
    payload: UserRegister,
    controller: AuthController = Depends(get_auth_controller)
) -> UserResponse:
    return await controller.register(payload)

@router.post("/login", status_code=status.HTTP_200_OK, response_model=LoginResponse)
async def login(
    payload: LoginRequest,
    controller: AuthController = Depends(get_auth_controller)
) -> LoginResponse:
    return await controller.login(payload)


@router.get("/me", status_code=status.HTTP_200_OK, response_model=UserResponse)
async def get_me(
    email: str = Depends(get_current_email),
    controller: AuthController = Depends(get_auth_controller)
) -> UserResponse:
    return await controller.get_me(email)