"""Файл - запуск бота"""

from aiogram.types import BotCommand
from aiohttp import web
# from database.methods import init_db  # TODO: Раскомментировать когда будет настроена база данных
from loader import dp, bot
from utils.helpers import get_quiz_results, validate_init_data
from utils.helpers import load_quiz_results
from handlers import start, echo
import asyncio


async def set_default_commands():
    await bot.set_my_commands(
        [
            BotCommand(command="start", description="Start"),
        ]
    )


async def main():
    # await bot.delete_webhook(drop_pending_updates=True) # TODO: Опционально, у меня просто бот висел на одном сервисе и ловил постоянные хуки

    # await init_db()  # TODO: Раскомментировать когда будет настроена база данных
    start.register_start_handlers(dp)
    echo.register_echo_handlers(dp)
    await set_default_commands()

    # Настраиваем легкий HTTP-сервер на aiohttp для выдачи результатов WebApp
    app = web.Application()

    async def leaderboard(request: web.Request):
        init_data = request.headers.get('X-Telegram-Init-Data', '')
        if not validate_init_data(init_data):
            return web.json_response({'error': 'unauthorized'}, status=401)
        return web.json_response({ 'players': get_quiz_results() })

    app.router.add_get('/api/leaderboard', leaderboard)

    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', 8080)
    await site.start()

    # Загружаем результаты из JSON при старте
    load_quiz_results()

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
