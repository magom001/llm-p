from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes_auth import router as auth_router
from app.api.routes_chat import router as chat_router
from app.core.config import settings
from app.db.base import Base
from app.db.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Жизненный цикл приложения: создаёт таблицы БД при старте."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


def create_app() -> FastAPI:
    """Собирает и возвращает экземпляр FastAPI-приложения.

    Подключает CORS-middleware, роутеры auth и chat,
    а также технический эндпоинт /health.
    """
    application = FastAPI(title=settings.app_name, lifespan=lifespan)

    application.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(auth_router, prefix="/auth", tags=["auth"])
    application.include_router(chat_router, prefix="/chat", tags=["chat"])

    @application.get("/health", tags=["health"])
    async def health():
        """Технический эндпоинт для проверки работоспособности сервера."""
        return {"status": "ok", "env": settings.env}

    return application


app = create_app()
