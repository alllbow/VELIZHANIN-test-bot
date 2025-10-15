from contextlib import asynccontextmanager

from pydantic import BaseModel
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database.methods import init_db
import requests as rq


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

