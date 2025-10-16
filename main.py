"""Файл - запуск бота"""

from aiogram.types import BotCommand
import uvicorn
from aiohttp import web
# from database.methods import init_db  # TODO: Раскомментировать когда будет настроена база данных
from loader import dp, bot
from utils.helpers import get_quiz_results, validate_init_data
from utils.helpers import load_quiz_results
from handlers import start, echo
from handlers import setup_routers as setup_bot_router
import asyncio
from webapp.api import setup_routers as setup_api_router
from config_reader import config, app


async def set_default_commands():
    await bot.set_my_commands(
        [
            BotCommand(command="start", description="Start"),
            BotCommand(command="webapp", description="Открыть мини‑приложение"),
        ]
    )


async def main():
    # await bot.delete_webhook(drop_pending_updates=True) # TODO: Опционально, у меня просто бот висел на одном сервисе и ловил постоянные хуки

    # await init_db()  # TODO: Раскомментировать когда будет настроена база данных
    start.register_start_handlers(dp)
    echo.register_echo_handlers(dp)
    await set_default_commands()

    # CORS настраивается при создании приложения в config_reader

    dp.include_router(setup_bot_router())
    app.include_router(setup_api_router())

    # Настраиваем легкий HTTP-сервер на aiohttp для выдачи результатов WebApp
    # app = web.Application()
    #
    # async def leaderboard(request: web.Request):
    #     init_data = request.headers.get('X-Telegram-Init-Data', '')
    #     if not validate_init_data(init_data):
    #         return web.json_response({'error': 'unauthorized'}, status=401)
    #     return web.json_response({ 'players': get_quiz_results() })
    #
    # app.router.add_get('/api/leaderboard', leaderboard)
    #
    # runner = web.AppRunner(app)
    # await runner.setup()
    # site = web.TCPSite(runner, '0.0.0.0', 8080)
    # await site.start()

    # Загружаем результаты из JSON при старте
    load_quiz_results()

    await dp.start_polling(bot)


if __name__ == '__main__':
    async def runner():
        async def start_api(port: int):
            server = uvicorn.Server(uvicorn.Config(app, host=config.APP_HOST, port=port, reload=False))
            await server.serve()

        api_port = config.APP_PORT
        try:
            api_task = asyncio.create_task(start_api(api_port))
            bot_task = asyncio.create_task(main())
            await asyncio.gather(api_task, bot_task)
        except OSError as e:
            # Если порт занят (WinError 10048), пробуем следующий порт
            if getattr(e, 'winerror', None) == 10048:
                api_port = api_port + 1
                api_task = asyncio.create_task(start_api(api_port))
                bot_task = asyncio.create_task(main())
                await asyncio.gather(api_task, bot_task)
            else:
                raise

    asyncio.run(runner())
