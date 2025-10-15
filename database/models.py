from sqlalchemy import Column, BigInteger, String, Integer
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class User(Base):
    """
    Модель базы данных для хранения информации о пользователях Telegram.

    Атрибуты:
        id (int): Первичный ключ. Уникальный идентификатор пользователя в базе данных.
        telegram_id (int): Уникальный идентификатор пользователя в Telegram.
        username (str): Имя пользователя (username) в Telegram, если оно установлено. Может быть пустым.
        first_name (str): Имя пользователя в Telegram. Может быть пустым.

    Таблица:
        __tablename__ (str): Название таблицы в базе данных - "users".

    Индексы:
        id: Индекс для оптимизации поиска по `id`.
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    telegram_id = Column(BigInteger, unique=True, nullable=False)
    username = Column(String, nullable=True)
    user_massage = Column(String, nullable=True)
    first_name = Column(String, nullable=True)


class DeleteMessage(Base):
    """
    Модель SQLAlchemy для хранения данных о сообщениях, подлежащих удалению.

    Attributes:
        id (int): Первичный ключ сообщения в таблице.
        chat_id (int): Идентификатор чата, в котором находится сообщение.
        message_id (str): Идентификатор сообщения. Может содержать несколько ID,
            разделённых символом '&' для обработки групповых удалений.
    """
    __tablename__ = 'delete_messages'

    id = Column(Integer, primary_key=True, index=True)
    chat_id = Column(BigInteger, nullable=False)
    message_id = Column(String, nullable=False)