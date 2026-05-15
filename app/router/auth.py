from fastapi import APIRouter, Depends, status
from app.models.employees import UserRegister, UserResponse
from app.controller.auth import AuthController
from app.dependencies import get_auth_controller

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
async def register(
    payload: UserRegister,
    controller: AuthController = Depends(get_auth_controller)
) -> UserResponse:
    return await controller.register(payload)
