import asyncio
import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.settings import settings
from app.main import app

@pytest.fixture()
def client():
    return TestClient(app)

@pytest_asyncio.fixture()
async def db():
    client = AsyncIOMotorClient(settings.MONGO_URL)
    db = client[settings.MONGO_TEST_DB_NAME]
    yield db # when the test are running
    await client.drop_database(settings.MONGO_TEST_DB_NAME) # clean up after tests
