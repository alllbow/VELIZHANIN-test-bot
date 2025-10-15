"""
Файл - с моделями машины состояний
"""
from aiogram.fsm.state import StatesGroup, State


class BotState(StatesGroup):
    """
    Машина состояний для бота
    """
    quiz_question1 = State()  # Первый вопрос викторины
    quiz_question2 = State()  # Второй вопрос викторины
    quiz_question3 = State()  # Третий вопрос викторины