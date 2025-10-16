"""
Файл - содержащий переменные окружения
"""

import os

from django.contrib.sitemaps.views import index
from dotenv import load_dotenv, find_dotenv

if not find_dotenv():
    exit('Файл .env отсутствует')
else:
    load_dotenv()


"""Токен бота"""
BOT_TOKEN = os.environ.get('BOT_TOKEN')

"""База данных"""
DATABASE_URL = os.environ.get('DATABASE_URL')

"""Поддержка"""
LOG_CHAT_ID = os.environ.get('LOG_CHAT_ID')

"""Авторизация"""
AUTHORIZATION_TOKEN = os.environ.get('AUTHORIZATION_TOKEN')

