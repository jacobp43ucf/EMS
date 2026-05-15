from app.controller.employees import EmployeeController
from app.controller.auth import AuthController
from app.repository.employees import EmployeeRepository
from app.repository.auth import AuthRepository
from app.db.mongo_db import get_db
from app.auth.utils import decode_access_token
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError

_bearer = HTTPBearer()


async def get_employee_controller() -> EmployeeController:
    db = await get_db()
    repo = EmployeeRepository(db)
    return EmployeeController(repo)


async def get_auth_controller() -> AuthController:
    db = await get_db()
    repo = AuthRepository(db)
    return AuthController(repo)


async def get_current_email(
    credentials: HTTPAuthorizationCredentials = Depends(_bearer),
) -> str:
    try:
        payload = decode_access_token(credentials.credentials)
        return payload["sub"]
    except (JWTError, KeyError):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")
