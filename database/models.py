# from sqlalchemy import Column, BigInteger, String, Integer
# from sqlalchemy.orm import declarative_base
from tortoise import fields
from tortoise.models import Model
from tortoise.contrib.pydantic import pydantic_model_creator

# Base = declarative_base()


class User(Model):
    id = fields.BigIntField(pk=True)
    telegram_id = fields.BigIntField()
    username = fields.TextField

    class Meta:
        table = "users"


UserSchema = pydantic_model_creator(User)



# class DeleteMessage(Base):
#     """
#     Модель SQLAlchemy для хранения данных о сообщениях, подлежащих удалению.
#
#     Attributes:
#         id (int): Первичный ключ сообщения в таблице.
#         chat_id (int): Идентификатор чата, в котором находится сообщение.
#         message_id (str): Идентификатор сообщения. Может содержать несколько ID,
#             разделённых символом '&' для обработки групповых удалений.
#     """
#     __tablename__ = 'delete_messages'
#
#     id = Column(Integer, primary_key=True, index=True)
#     chat_id = Column(BigInteger, nullable=False)
#     message_id = Column(String, nullable=False)