import asyncio
import pytest
from app.db.mongo_db import get_client
import app.core.settings as settings
from unittest.mock import MagicMock, AsyncMock

@pytest.mark.asyncio
async def test_mongo_connection_ok(test_db): #driving test cases
    # This test will pass if the connection to MongoDB
    assert test_db is not None
    assert test_db.name == settings.settings.MONGO_TEST_DB_NAME

@pytest.mark.asyncio
async def test_mongo_connection_ping(test_db):
    #This test will pass if we can ping the MongoDB server
    ping_result = await test_db.command("ping")
    assert ping_result.get("ok") == 1.0


#Add test to ping your DB
@pytest.mark.asyncio
async def test_mongo_connection_ping_with_client(db): # a characterization test case
    client = await get_client()
    ping_result = await db.command("ping")
    assert ping_result.get("ok") == 1.0

@pytest.mark.asyncio
async def test_mongo_connection_test_db_insert_and_find(test_db):
    # This test will pass if we can insert a document into the test database and find it
    test_document = {"name": "test", "value": 42}
    insert_result = await test_db.test_collection.insert_one(test_document)
    assert insert_result.inserted_id is not None

    found_document = await test_db.test_collection.find_one({"_id": insert_result.inserted_id})
    assert found_document is not None
    assert found_document["name"] == "test"
    assert found_document["value"] == 42

@pytest.mark.asyncio
async def test_mongo_connection_testdb_mock_ping(test_db):
    # This test will pass if we can mock the ping command to the MongoDB server
    fake_client = MagicMock()
    fake_client.admin.command = AsyncMock(return_value={"ok": 1.0})

    result = await fake_client.admin.command("ping")
    assert result.get("ok") == 1.0

