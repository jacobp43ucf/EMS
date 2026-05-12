import asyncio
import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from mongomock_motor import AsyncMongoMockClient
from app.core.settings import settings
from app.main import app

@pytest.fixture()
def client():
    return TestClient(app)


@pytest_asyncio.fixture()
async def test_db():
    client = AsyncMongoMockClient()
    db = client[settings.MONGO_TEST_DB_NAME]
    yield db

@pytest_asyncio.fixture()
async def db():
    client = AsyncMongoMockClient()
    db = client[settings.MONGO_DB_NAME]
    yield db

