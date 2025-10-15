from contextlib import asynccontextmanager
import os
import sys

from pydantic import BaseModel
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Ensure project root is on sys.path so `database` package can be imported
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from database.methods import init_db
from . import requests as rq


@asynccontextmanager
async def lifespan(app_: FastAPI):
    await init_db()
    print("bot is ready")
    yield


app = FastAPI(title="VELIZHANIN App", lifespan=lifespan)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/form/{tg_id}")
async def form(tg_id: int):
    user = await rq.add_user(tg_id)
    return await rq.get_from(user.id)

