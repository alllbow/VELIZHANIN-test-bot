"""Файл - с клавиатурами"""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from aiogram.utils.keyboard import InlineKeyboardBuilder
from .key_text import *
from config_reader import config


async def start_kd() -> InlineKeyboardMarkup:
    """
    Создает меню с клавиатурой для Inline-кнопок.

    :return: InlineKeyboardMarkup: Объект разметки клавиатуры для Telegram.
    """
    keyboard = InlineKeyboardBuilder()
    keyboard.row(InlineKeyboardButton(text=QUEST_BTN, callback_data="start_quest"))
    keyboard.row(InlineKeyboardButton(text=AI_ASK_BTN, callback_data="ask_ai"))
    keyboard.row(InlineKeyboardButton(text=INFO_BTN, callback_data="bot_info"))
    keyboard.row(
        InlineKeyboardButton(
            text=OPEN_WEBAPP_BTN,
            web_app=WebAppInfo(url=f"{config.WEBAPP_URL}?v=5&api=https://c8e7cdb22189f6.lhr.life")
        )
    )
    return keyboard.as_markup()


async def webapp_kd() -> InlineKeyboardMarkup:
    """
    Кнопка для открытия Telegram WebApp.

    :return: InlineKeyboardMarkup
    """
    keyboard = InlineKeyboardBuilder()
    keyboard.row(
        InlineKeyboardButton(
            text=OPEN_WEBAPP_BTN,
            web_app=WebAppInfo(url=f"{config.WEBAPP_URL}?v=5&api=https://c8e7cdb22189f6.lhr.life")
        )
    )
    return keyboard.as_markup()


async def back_kd() -> InlineKeyboardMarkup:
    """
    Создает меню с клавиатурой для Inline-кнопок.

    :return: InlineKeyboardMarkup: Объект разметки клавиатуры для Telegram.
    """
    keyboard = InlineKeyboardBuilder()
    keyboard.row(InlineKeyboardButton(text=BACK_BTN, callback_data="return_back"))

    return keyboard.as_markup()


async def ready_kd() -> InlineKeyboardMarkup:
    """
    Создает клавиатуру с кнопкой "Готов!" для начала викторины.

    :return: InlineKeyboardMarkup: Объект разметки клавиатуры для Telegram.
    """
    keyboard = InlineKeyboardBuilder()
    keyboard.row(InlineKeyboardButton(text=READY_BTN, callback_data="ready_quiz"))
    keyboard.row(InlineKeyboardButton(text=BACK_BTN, callback_data="return_back"))

    return keyboard.as_markup()


async def first_quest_kd() -> InlineKeyboardMarkup:
    """
    Создает клавиатуру для первого вопроса викторины.

    :return: InlineKeyboardMarkup: Объект разметки клавиатуры для Telegram.
    """
    keyboard = InlineKeyboardBuilder()
    keyboard.row(InlineKeyboardButton(text=ANSWER1_BTN, callback_data="answer1"))
    keyboard.row(InlineKeyboardButton(text=ANSWER2_BTN, callback_data="answer2"))
    keyboard.row(InlineKeyboardButton(text=ANSWER3_BTN, callback_data="answer3"))
    return keyboard.as_markup()


async def second_quest_kd() -> InlineKeyboardMarkup:
    """
    Создает клавиатуру для второго вопроса викторины.

    :return: InlineKeyboardMarkup: Объект разметки клавиатуры для Telegram.
    """
    keyboard = InlineKeyboardBuilder()
    keyboard.row(InlineKeyboardButton(text=ANSWER4_BTN, callback_data="answer4"))
    keyboard.row(InlineKeyboardButton(text=ANSWER5_BTN, callback_data="answer5"))
    keyboard.row(InlineKeyboardButton(text=ANSWER6_BTN, callback_data="answer6"))
    return keyboard.as_markup()


async def third_quest_kd() -> InlineKeyboardMarkup:
    """
    Создает клавиатуру для третьего вопроса викторины.

    :return: InlineKeyboardMarkup: Объект разметки клавиатуры для Telegram.
    """
    keyboard = InlineKeyboardBuilder()
    keyboard.row(InlineKeyboardButton(text=ANSWER7_BTN, callback_data="answer7"))
    keyboard.row(InlineKeyboardButton(text=ANSWER8_BTN, callback_data="answer8"))
    keyboard.row(InlineKeyboardButton(text=ANSWER9_BTN, callback_data="answer9"))
    return keyboard.as_markup()