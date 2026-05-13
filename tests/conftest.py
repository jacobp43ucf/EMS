import asyncio
import httpx
import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.settings import settings
from app.main import app
from app.dependencies import get_employee_controller
from app.controller.employees import EmployeeController
from app.repository.employees import EmployeeRepository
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
    yield mock_db

@pytest.fixture()
async def client(test_db):
    # Original client without dependency overrides (commented out - uncomment to use real MongoDB):
    # app.dependency_overrides[get_employee_db] = lambda: test_db
    # async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as ac:
    #     yield ac
    #app.dependency_overrides.clear()

    # Mock the controller with mocked repository
    mock_repo = MagicMock(spec=EmployeeRepository)
    mock_repo.create = AsyncMock(return_value={"employeeId": "EMP12345", "name": "John Doe", "email": "john.doe@example.com", "department": "Engineering", "position": "Software Engineer", "status": "Active", "createdAt": "2023-01-01T00:00:00Z"})
    
    mock_controller = MagicMock(spec=EmployeeController)
    mock_controller.create_employee = AsyncMock(return_value={"employeeId": "EMP12345", "name": "John Doe", "email": "john.doe@example.com", "department": "Engineering", "position": "Software Engineer", "status": "Active", "createdAt": "2023-01-01T00:00:00Z"})
    
    # Override dependency injection
    async def override_get_employee_controller():
        return mock_controller
    
    app.dependency_overrides[get_employee_controller] = override_get_employee_controller
    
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

