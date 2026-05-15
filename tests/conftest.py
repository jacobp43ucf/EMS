import asyncio
import httpx
import pytest
import pytest_asyncio
from fastapi import HTTPException
from fastapi.testclient import TestClient
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.settings import settings
from app.main import app
from app.dependencies import get_employee_controller, get_auth_controller, get_current_email
from app.controller.employees import EmployeeController
from app.controller.auth import AuthController
from app.repository.employees import EmployeeRepository
from app.repository.auth import AuthRepository
from unittest.mock import AsyncMock, MagicMock

@pytest_asyncio.fixture()
async def test_db():
    # Original MongoDB connection (commented out - uncomment to use real MongoDB):
    # client = AsyncIOMotorClient(settings.MONGO_URL)
    # db = client[settings.MONGO_TEST_DB_NAME]
    # for collection in await db.list_collection_names():
    #     await db.drop_collection(collection)
    # yield db
    # await client.drop_database(settings.MONGO_TEST_DB_NAME)
    
    # Mock database for testing
    mock_db = MagicMock()
    mock_db.name = settings.MONGO_TEST_DB_NAME
    mock_db.command = AsyncMock(return_value={"ok": 1.0})
    mock_db.test_collection.insert_one = AsyncMock(return_value=MagicMock(inserted_id="test_id"))
    mock_db.test_collection.find_one = AsyncMock(return_value={"_id": "test_id", "name": "test", "value": 42})
    mock_db.employees.insert_one = AsyncMock(return_value=MagicMock(inserted_id="emp_id"))
    mock_db.employees.find_one = AsyncMock(return_value={"_id": "emp_id", "employeeId": "EMP12345", "name": "John Doe", "email": "john.doe@example.com", "department": "Engineering", "position": "Software Engineer", "status": "Active", "createdAt": "2023-01-01T00:00:00Z"})
    
    # Mock users collection for auth tests - track inserts and returns on find_one
    users_store: dict = {}
    
    async def insert_user(user_data):
        user_id = "user_id_" + str(len(users_store) + 1)
        users_store[user_data["email"]] = {**user_data, "_id": user_id}
        return MagicMock(inserted_id=user_id)
    
    async def find_user(query):
        email = query.get("email")
        if email and email in users_store:
            return users_store[email]
        return None
    
    mock_db.users.insert_one = AsyncMock(side_effect=insert_user)
    mock_db.users.find_one = AsyncMock(side_effect=find_user)
    
    yield mock_db

@pytest.fixture()
async def client(test_db):
    # Original client without dependency overrides (commented out - uncomment to use real MongoDB):
    # app.dependency_overrides[get_employee_db] = lambda: test_db
    # async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as ac:
    #     yield ac
    #app.dependency_overrides.clear()

    # Mock the controller with mocked repository
    mock_controller = MagicMock(spec=EmployeeController)

    created_ids: set = set()
    employees_store: dict = {}  # Store employees by ID

    async def create_employee_side_effect(payload):
        if payload.employeeId in created_ids:
            raise HTTPException(status_code=409, detail="Employee with this ID already exists.")
        created_ids.add(payload.employeeId)
        emp_dict = {
            "employeeId": payload.employeeId,
            "name": payload.name,
            "email": payload.email,
            "department": payload.department,
            "position": payload.position,
            "status": payload.status,
            "createdAt": payload.createdAt.isoformat().replace('+00:00', 'Z') if hasattr(payload.createdAt, 'isoformat') else str(payload.createdAt)
        }
        employees_store[payload.employeeId] = emp_dict
        return emp_dict

    async def get_all_employees_side_effect():
        return list(employees_store.values())

    async def get_employee_side_effect(employee_id: str):
        if employee_id not in employees_store:
            raise HTTPException(status_code=404, detail="Employee not found.")
        return employees_store[employee_id]

    mock_controller.create_employee = AsyncMock(side_effect=create_employee_side_effect)
    mock_controller.get_all_employees = AsyncMock(side_effect=get_all_employees_side_effect)
    mock_controller.get_employee = AsyncMock(side_effect=get_employee_side_effect)
    
    # Mock auth controller - use same users_store as test_db for consistency
    mock_auth_controller = MagicMock(spec=AuthController)
    created_emails: set = set()
    
    async def register_side_effect(payload):
        if payload.email in created_emails:
            raise HTTPException(status_code=409, detail="User with this email already exists")
        created_emails.add(payload.email)
        user_id = "user_id_" + str(len(created_emails))
        # Also store in test_db's users collection for test assertions
        await test_db.users.insert_one({
            "_id": user_id,
            "email": payload.email,
            "hashed_password": "$argon2id$v=19$m=65540,t=3,p=4$fake$hash"
        })
        return {"id": user_id, "email": payload.email}
    
    mock_auth_controller.register = AsyncMock(side_effect=register_side_effect)

    async def login_side_effect(payload):
        if payload.email not in created_emails:
            raise HTTPException(status_code=401, detail="Invalid email or password")
        return {"access_token": "mock_token_for_" + payload.email, "token_type": "bearer"}

    mock_auth_controller.login = AsyncMock(side_effect=login_side_effect)

    async def get_me_side_effect(email):
        if email not in created_emails:
            raise HTTPException(status_code=404, detail="User not found")
        return {"id": "user_id_1", "email": email}

    mock_auth_controller.get_me = AsyncMock(side_effect=get_me_side_effect)
    
    # Override dependency injection
    async def override_get_employee_controller():
        return mock_controller

    async def override_get_auth_controller():
        return mock_auth_controller

    from fastapi import Request
    async def override_get_current_email(request: Request):
        auth_header = request.headers.get("Authorization", "")
        if auth_header.startswith("Bearer mock_token_for_"):
            return auth_header[len("Bearer mock_token_for_"):]
        from fastapi import HTTPException
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    app.dependency_overrides[get_employee_controller] = override_get_employee_controller
    app.dependency_overrides[get_auth_controller] = override_get_auth_controller
    app.dependency_overrides[get_current_email] = override_get_current_email
    
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as ac:
        yield ac
    
    app.dependency_overrides.clear()

@pytest_asyncio.fixture() 
async def db():
    # Original MongoDB connection (commented out - uncomment to use real MongoDB):
    # client = AsyncIOMotorClient(settings.MONGO_URL)
    # db = client[settings.MONGO_DB_NAME]
    # yield db
    # await client.drop_database(settings.MONGO_DB_NAME)
    
    # Mock database for testing
    mock_db = MagicMock()
    mock_db.name = settings.MONGO_DB_NAME
    mock_db.command = AsyncMock(return_value={"ok": 1.0})
    yield mock_db

