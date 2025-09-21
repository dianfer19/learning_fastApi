from fastapi import FastAPI

from app.api.routers import api_router
from app.core.config import settings
from app.db.base import load_all_models, Base
from app.db.session import engine


def get_application() -> FastAPI:
    app: FastAPI = FastAPI(title=settings.app_name, version=settings.app_version)

    # Cargar modelos de TODOS los módulos antes de crear tablas
    load_all_models()
    Base.metadata.create_all(bind=engine)  # En prod: Alembic

    app.include_router(api_router, prefix="/v1")
    return app

app = get_application()
