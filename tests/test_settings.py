import asyncio
from fastapi import FastAPI
import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.settings import settings
from app.main import app

async def test_settings_load_defaults_when_env_missing():
    # This test will pass if the settings load default values when environment variables are missing
    from app.core.settings import Settings
    settings_instance = Settings()
    assert settings_instance.MONGO_URL == "mongodb://localhost:27017"
    assert settings_instance.MONGO_DB_NAME == "ems_db"
    assert settings_instance.MONGO_TEST_DB_NAME == "ems_test_db"

async def test_settings_read_mongo_uri_from_env(monkeypatch):
    # This test will pass if the settings read the MongoDB URI from environment variables
    test_mongo_uri = "mongodb://testhost:27017"
    monkeypatch.setenv("MONGO_URL", test_mongo_uri)
    from app.core.settings import Settings
    settings_instance = Settings()
    assert settings_instance.MONGO_URL == test_mongo_uri