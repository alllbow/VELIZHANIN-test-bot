"""Файл - с настройками бота"""

from aiogram import Bot
from aiogram.fsm.storage.memory import MemoryStorage
from logging_config import custom_logger
from aiogram import Dispatcher
# from middlewares.auth_middleware import AuthMiddleware  # TODO: Раскомментировать когда будет настроена база данных
# from middlewares.logging_middleware import LoggingMiddleware
# from middlewares.throttle_middleware import ThrottleMiddleware
from settings.settings import BOT_TOKEN


logger = custom_logger('bot_logger')
storage = MemoryStorage()
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=storage)
# dp.message.middleware(LoggingMiddleware())

# dp.message.middleware(AuthMiddleware()) TODO: Если необходимо добавить мидлвейр для прав
# dp.message.middleware(ThrottleMiddleware()) TODO: Если необходимо добавить мидлвейр для ограничения частоты запросов от пользователя