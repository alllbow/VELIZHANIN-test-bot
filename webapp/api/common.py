from fastapi import APIRouter, Request
from aiogram.types import Update
from config_reader import bot, dp
from utils.helpers import get_quiz_results, validate_init_data
from fastapi.responses import JSONResponse


router = APIRouter()

@router.post("/webhook")
async def webhook(request: Request) -> None:
    update = Update.model_validate(await request.json(), context={"bot": bot})
    await dp.feed_update(bot, update)


@router.get("/api/leaderboard")
async def leaderboard(request: Request):
    init_data = request.headers.get('X-Telegram-Init-Data', '')
    # Если хотите строгую проверку — раскомментируйте:
    # if not validate_init_data(init_data):
    #     return JSONResponse({"error": "unauthorized"}, status_code=401)
    return {"players": get_quiz_results()}