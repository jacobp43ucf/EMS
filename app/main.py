from fastapi import FastAPI
from app.router.health import router as health_router
from app.router.employees import router as employee_router
from app.router.auth import router as auth_router
from app.core.settings import settings


def create_app() -> FastAPI:
    app = FastAPI()
    app.state.settings = settings
    app.include_router(health_router)
    app.include_router(employee_router)
    app.include_router(auth_router)
    return app

app = create_app()