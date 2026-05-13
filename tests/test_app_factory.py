import asyncio
from fastapi import FastAPI
import pytest
import pytest_asyncio
from fastapi.testclient import TestClient
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.settings import settings
from app.main import app

async def test_create_app_returns_fastapi_instance():
    from app.main import create_app
    app_instance = create_app()
    assert isinstance(app_instance, FastAPI)

async def test_app_includes_health_router():
    from app.router.health import router as health_router
    app_instance = app
    app_paths = {route.path for route in app_instance.routes}
    router_paths = {route.path for route in health_router.routes}
    assert router_paths.issubset(app_paths)

async def test_app_loads_settings_into_state():
    app_instance = app
    assert hasattr(app_instance.state, "settings")
    assert app_instance.state.settings == settings

