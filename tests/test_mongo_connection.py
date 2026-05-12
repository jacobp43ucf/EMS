import asyncio
import pytest
import app.core.settings as settings

@pytest.mark.asyncio
async def test_mongo_connection_ok(test_db):
    # This test will pass if the connection to MongoDB
    assert test_db is not None
    assert test_db.name == settings.settings.MONGO_TEST_DB_NAME

@pytest.mark.asyncio
async def test_mongo_connection_ping(test_db):
    #This test will pass if we can ping the MongoDB server
    ping_result = await test_db.command("ping")
    assert ping_result.get("ok") == 1.0