"""Файл - с настройками логгирования"""

import logging
import logging.config
import aiohttp
import asyncio
from settings.settings import BOT_TOKEN, LOG_CHAT_ID

TELEGRAM_API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"


class FilterError(logging.Filter):
    """
    Фильтр для логгирования, который пропускает только сообщения уровня ERROR.

    Этот фильтр позволяет логгеру обрабатывать только записи с уровнем ERROR, игнорируя остальные уровни.

    Methods:
        filter(record): Проверяет уровень логируемого сообщения.
    """
    def filter(self, record):
        """
        Проверяет, является ли уровень записи ERROR.

        :param record: logging.LogRecord: Логируемая запись.
        :return: bool: Возвращает True, если уровень записи равен ERROR, иначе False.
        """
        return record.levelno == logging.ERROR


class TelegramAiohttpHandler(logging.Handler):
    """
    Кастомный логгинг-обработчик для отправки сообщений об ошибках в Telegram.

    Этот обработчик отправляет сообщения уровня ERROR и выше в указанный чат Telegram с использованием
    aiohttp для асинхронного HTTP-запроса к API Telegram.

    Attributes:
        loop: asyncio.AbstractEventLoop: Цикл событий для асинхронных задач.

    Methods:
        send_message(text): Отправляет текстовое сообщение в Telegram.
        emit(record): Форматирует и отправляет логируемое сообщение об ошибке в Telegram.
    """
    def __init__(self):
        """
        Инициализация обработчика TelegramAiohttpHandler.

        Создаёт событие цикла для выполнения асинхронных задач и вызывает инициализацию базового класса logging.Handler.
        """
        super().__init__()
        self.loop = asyncio.get_event_loop()

    async def send_message(self, text):
        """
        Асинхронный метод для отправки сообщения в Telegram через HTTP-запрос.

        :param text: str: Текст сообщения, которое будет отправлено в чат Telegram.
        """
        async with aiohttp.ClientSession() as session:
            payload = {
                "chat_id": LOG_CHAT_ID,
                "text": text,
                "parse_mode": "HTML"
            }
            async with session.post(TELEGRAM_API_URL, json=payload) as response:
                if response.status != 200:
                    print(f"Не удалось отправить сообщение в Telegram, статус: {response.status}")

    def emit(self, record):
        """
        Форматирует запись и отправляет её в Telegram.

        Метод вызывает send_message для асинхронной отправки логируемой записи. Он использует текущий
        цикл событий asyncio для выполнения асинхронного вызова.

        :param record: logging.LogRecord: Логируемая запись.
        """
        log_entry = self.format(record)
        try:
            # Проверяем, есть ли уже запущенный event loop
            loop = asyncio.get_running_loop()
            # Если есть, создаем задачу
            asyncio.create_task(self.send_message(log_entry))
        except RuntimeError:
            # Если нет запущенного loop, создаем новый
            self.loop.run_until_complete(self.send_message(log_entry))


dict_config = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "base": {
            "format": "<b>%(levelname)s</b> | %(name)s | %(asctime)s | %(filename)s | %(funcName)s | %(lineno)s | %(message)s"
        }
    },
    "handlers": {
        "error": {
            "class": "logging.handlers.TimedRotatingFileHandler",
            "level": "ERROR",
            "when": "H",
            "interval": 24,
            "formatter": "base",
            "filename": "error.txt",
            "filters": ["error"]
        },
        "telegram": {
            "()": TelegramAiohttpHandler,
            "level": "ERROR",
            "formatter": "base",
            "filters": ["error"]
        },
    },
    "loggers": {
        "bot_logger": {
            "level": "ERROR",
            "handlers": ["error", "telegram"]
        },
    },
    "filters": {
        "error": {
            "()": FilterError
        }
    }
}


def custom_logger(logger_name: str) -> logging.Logger:
    """
    Создаёт и настраивает кастомный логгер с предварительно определённой конфигурацией.

    Логгер включает два обработчика:
    1. `TimedRotatingFileHandler` - записывает сообщения уровня ERROR и выше в файл с ротацией по времени.
    2. `TelegramAiohttpHandler` - отправляет сообщения уровня ERROR и выше в указанный чат Telegram через API.

    Пример использования:
        logger = custom_logger("bot_logger")
        logger.error("Сообщение об ошибке")

    :param logger_name: str: Имя логгера, который необходимо создать и настроить.
    :return: logging.Logger: Настроенный логгер.
    """
    logging.config.dictConfig(dict_config)
    logger = logging.getLogger(logger_name)
    return logger


logger = custom_logger("bot_logger")