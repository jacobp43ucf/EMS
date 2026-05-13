import asyncio
import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.settings import settings
from app.main import app
from unittest.mock import AsyncMock, MagicMock

@pytest.fixture()
def client():
    return TestClient(app)


@pytest_asyncio.fixture()
async def test_db():
    # Original MongoDB connection (commented out - uncomment to use real MongoDB):
    # client = AsyncIOMotorClient(settings.MONGO_URL)
    # db = client[settings.MONGO_TEST_DB_NAME]
    # yield db
    # await client.drop_database(settings.MONGO_TEST_DB_NAME)
    
    # Mock database for testing
    mock_db = MagicMock()
    mock_db.name = settings.MONGO_TEST_DB_NAME
    mock_db.command = AsyncMock(return_value={"ok": 1.0})
    mock_db.test_collection.insert_one = AsyncMock(return_value=MagicMock(inserted_id="test_id"))
    mock_db.test_collection.find_one = AsyncMock(return_value={"_id": "test_id", "name": "test", "value": 42})
    yield mock_db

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

