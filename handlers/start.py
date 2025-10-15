from typing import Union
from aiogram import Dispatcher, types, F
from aiogram.enums import ParseMode
from aiogram.filters import Command, StateFilter

# from database.methods import add_question, add_wish, add_review
from database.states import BotState
from loader import bot
from aiogram.fsm.context import FSMContext
from settings.constants import *
from keyboards.keyboards import *
from keyboards.key_text import *
from settings.settings import *
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy import update, delete
# from database.models import async_session, User, Review, Wish, Question


async def start_command(message: Union[types.Message, types.CallbackQuery], state: FSMContext):
    await state.clear()
    # Удаляем предыдущее сообщение если это callback
    if isinstance(message, types.CallbackQuery):
        await message.message.delete()
    await bot.send_message(message.from_user.id, start_message, reply_markup=await start_kd())


async def info_handler(message: Union[types.Message, types.CallbackQuery], state: FSMContext):
    # Удаляем предыдущее сообщение если это callback
    if isinstance(message, types.CallbackQuery):
        await message.message.delete()
    await bot.send_message(message.from_user.id, bot_info_message, reply_markup=await back_kd())


async def quest_handler(message: Union[types.Message, types.CallbackQuery], state: FSMContext):
    # Удаляем предыдущее сообщение если это callback
    if isinstance(message, types.CallbackQuery):
        await message.message.delete()
    await bot.send_message(message.from_user.id, starting_quest, reply_markup=await ready_kd())


async def ready_quiz_handler(callback: types.CallbackQuery, state: FSMContext):
    """Обработчик кнопки 'Готов!' для начала викторины"""
    await callback.message.delete()
    await state.set_state(BotState.quiz_question1)
    await bot.send_message(callback.from_user.id, question1, reply_markup=await first_quest_kd())


async def quiz_answer_handler(callback: types.CallbackQuery, state: FSMContext):
    """Обработчик ответов на вопросы викторины"""
    answer_data = callback.data
    current_state = await state.get_state()
    
    # Получаем текущие данные пользователя
    user_data = await state.get_data()
    correct_count = user_data.get('correct_answers', 0)
    
    # Проверяем правильность ответа
    is_correct = correct_answers.get(answer_data, False)
    
    if is_correct:
        correct_count += 1
        response_msg = correct_answer_msg
    else:
        response_msg = wrong_answer_msg
    
    # Сохраняем обновленный счет
    await state.update_data(correct_answers=correct_count)
    
    # Отправляем результат
    await callback.message.delete()
    await bot.send_message(callback.from_user.id, response_msg)
    
    # Определяем следующий вопрос или завершение
    if current_state == BotState.quiz_question1:
        await state.set_state(BotState.quiz_question2)
        await bot.send_message(callback.from_user.id, question2, reply_markup=await second_quest_kd())
    elif current_state == BotState.quiz_question2:
        await state.set_state(BotState.quiz_question3)
        await bot.send_message(callback.from_user.id, question3, reply_markup=await third_quest_kd())
    elif current_state == BotState.quiz_question3:
        # Викторина завершена
        await state.clear()
        await bot.send_message(callback.from_user.id, quiz_complete_msg, reply_markup=await start_kd())


def register_start_handlers(dp: Dispatcher):
    # Основные команды
    dp.message.register(start_command, Command("start"))
    dp.callback_query.register(start_command, F.data == "return_back")
    
    # Информация о боте
    dp.callback_query.register(info_handler, F.data == "bot_info")
    
    # Квест
    dp.callback_query.register(quest_handler, F.data == "start_quest")
    dp.callback_query.register(ready_quiz_handler, F.data == "ready_quiz")
    
    # Ответы на вопросы викторины
    dp.callback_query.register(quiz_answer_handler, F.data.in_([
        "answer1", "answer2", "answer3",  # Первый вопрос
        "answer4", "answer5", "answer6",  # Второй вопрос
        "answer7", "answer8", "answer9"   # Третий вопрос
    ]))