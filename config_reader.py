from pathlib import Path

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from aiogram import Bot, Dispatcher
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from tortoise import Tortoise
from typing import AsyncGenerator
import os
from contextlib import asynccontextmanager

ROOT_DIR= Path(__file__).parent


class Config(BaseSettings):
    BOT_TOKEN: SecretStr | None = None
    DATABASE_URL: SecretStr | None = None

    WEBHOOK_URL: str = ""
    WEBAPP_URL: str = "https://webapp-d7io9wo3y-alllbows-projects.vercel.app/"

    APP_HOST: str = "localhost"
    APP_PORT: int = 8090

    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8"
    )


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    if 'bot' in globals() and bot is not None and config.WEBHOOK_URL:
        await bot.set_webhook(
            url=f"{config.WEBHOOK_URL}/webhook",
            allowed_updates=dp.resolve_used_update_types(),
            drop_pending_updates=True,
        )
    await Tortoise.init(TORTOISE_ORM)
    try:
        yield
    finally:
        await Tortoise.close_connections()


config = Config()

# Создаем bot только если задан токен (это позволит импортировать модуль в инструментах, например aerich)
bot = Bot(config.BOT_TOKEN.get_secret_value()) if config.BOT_TOKEN else None
dp = Dispatcher()
app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


_database_url = (
    config.DATABASE_URL.get_secret_value() if config.DATABASE_URL else os.getenv("DATABASE_URL", "sqlite://db.sqlite3")
)

TORTOISE_ORM = {
    "connections": {"default": _database_url},
    "apps": {
        "models": {
            "models": ["database.models", "aerich.models"],
            "default_connection": "default",
        },
    },
}