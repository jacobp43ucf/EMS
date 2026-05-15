from pydantic import BaseModel, EmailStr, Field


class ActivityLogEntry(BaseModel):
    action: str
    timestamp: datetime.datetime = Field(default_factory=lambda: datetime.now(datetime.timezone.utc))
    detail: str | None = None

class UserInDB(BaseModel):
    id: str | None = None
    email: EmailStr
    hashed_password: str
    role: UserRole = "user"
    activity_log: list[ActivityLogEntry] = Field(default_factory=list)

class LoginRequest(BaseModel):
    email: EmailStr
    password: str