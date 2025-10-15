from sqlalchemy import select, update,delete, func
import os
import sys

# Ensure project root is on sys.path so `database` package can be imported
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from database.models import User
from database.methods import async_session
from pydantic import BaseModel, ConfigDict
from typing import List


class UserSchema(BaseModel):
    id: int
    telegram_id: int
    username: str
    user_massage: str
    first_name: str


async def add_user(tg_id):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.telegram_id == tg_id))
        if user:
            return user

        new_user = User(tg_id=tg_id)
        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)
        return new_user


async def get_from(user_id):
    async with async_session() as session:
        message = await session.scalars(
            select(User).where(User.telegram_id == user_id)
        )
        serialize_message = [
            UserSchema.model_validate(t).model_dump() for t in message
        ]
        return serialize_message