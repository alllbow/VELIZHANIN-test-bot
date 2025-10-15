# Шаблонн для бота

Этот шаблон предоставляет структуру и начальные файлы для быстрого создания ботов на Python с использованием `aiogram`. Включает в себя модули для работы с базой данных, управления командами, обработки событий и реализации веб-сервера на `aiohttp`.

## Структура проекта

### Корневые файлы

- **[.env](.env)**: файл с переменными окружения бота.
- **[.env.db.template](.env.db.template)**: файл с переменными окружения для создания БД в docker-compose файле, необходимо по этому примеру создать .env и вынести его на уровень с корневой папкой проекта.
- **[Dockerfile](Dockerfile)**: конфигурация для создания Docker-контейнера.
- **[docker-compose.yml](docker-compose.yml)**: конфигурация для запуска сервисов, таких как bot(Dockerfile) и db. Файл необходимо вынести на уровень с корневой папкой проекта.
- **[loader.py](loader.py)**: инициализация компонентов бота (например, `Dispatcher` и `Bot`).
- **[logging_config.py](logging_config.py)**: конфигурация логирования.
- **[main.py](main.py)**: точка входа для запуска бота.
- **[Readme.md](Readme.md)**: документация проекта.
- **[requirements.txt](requirements.txt)**: список зависимостей.

### Папки

#### `database`
- **[methods.py](database%2Fmethods.py)**: функции для работы с базой данных.
- **[models.py](database%2Fmodels.py)**: модели базы данных, описывающие структуру таблиц.
- **[states.py](database%2Fstates.py)**: состояния для управления логикой бота.
- **[__init__.py](database%2F__init__.py)**: делает папку `database` модулем Python.

#### `handlers`
- **[echo.py](handlers%2Fecho.py)**: обработчик эхо-сообщений.
- **[start.py](handlers%2Fstart.py)**: обработчик команды `/start`.
- **[__init__.py](handlers%2F__init__.py)**: собирает все обработчики и регистрирует их в боте.

#### `keyboards`
- **[keyboards.py](keyboards%2Fkeyboards.py)**: содержит функции для создания кнопок.
- **[key_text.py](keyboards%2Fkey_text.py)**: текстовые константы для кнопок.
- **[__init__.py](keyboards%2F__init__.py)**: импорт клавиатур и их инициализация.

#### `middlewares`
- **[auth_middleware.py](middlewares%2Fauth_middleware.py)**: проверка авторизации перед обработкой команды.
- **[logging_middleware.py](middlewares%2Flogging_middleware.py)**: логирование всех входящих сообщений.
- **[throttle_middleware.py](middlewares%2Fthrottle_middleware.py)**: ограничение частоты отправки сообщений для защиты от спама.
- **[__init__.py](middlewares%2F__init__.py)**: регистрация всех `middleware` в `Dispatcher`.

#### `services`
Содержит модули для отдельных сервисов.

- **[external_api_service](services%2Fexternal_api_service)**: взаимодействие с внешними API.
  - **[__init__.py](services%2Fexternal_api_service%2F__init__.py)**: инициализация `external_api_service`.
- **[mailing](services%2Fmailing)**: функции для массовой рассылки сообщений пользователям.
  - **[__init__.py](services%2Fmailing%2F__init__.py)**: инициализация `mailing`.
- **[webhook](services%2Fwebhook)**
  - **[__init__.py](services%2Fwebhook%2F__init__.py)**: инициализация `webhook`.
  - **[webhooks.py](services%2Fwebhook%2Fwebhooks.py)**: обработка вебхуков для интеграций.
- **[web_service](services%2Fweb_service)**
  - **[__init__.py](services%2Fweb_service%2F__init__.py)**: инициализация `web_service`. 
  - **[app.py](services%2Fweb_service%2Fapp.py)**: инициализация `aiohttp` сервера.
  - **[routes.py](services%2Fweb_service%2Froutes.py)**: настройка маршрутов для веб-сервиса.
- **[__init__.py](services%2F__init__.py)**: инициализация `services`.

#### `settings`
- **[constants.py](settings%2Fconstants.py)**: константы, используемые в проекте.
- **[settings.py](settings%2Fsettings.py)**: настройки проекта, включая доступ к базе данных и API-токены.
- **[__init__.py](settings%2F__init__.py)**: инициализация настроек.

#### `utils`
- **[helpers.py](utils%2Fhelpers.py)**: вспомогательные функции для работы с данными.
- **[validators.py](utils%2Fvalidators.py)**: валидация данных.
- **[__init__.py](utils%2F__init__.py)**: объединяет утилиты для использования в других частях проекта.

## Быстрый старт

1. Настройте `.env` файл с переменными окружения.
2. Установите зависимости: `pip install -r requirements.txt`.
3. Запустите бота: `python main.py`.

Для запуска веб-сервиса на базе `aiohttp`, в `main.py` есть закомментированная строка с `init_web_app` для запуска веб-сервера. Активируйте её, если нужно.

## Зависимости

Проект использует:
- `aiogram`: фреймворк для создания Telegram-ботов.
- `SQLAlchemy`: ORM для работы с базой данных.
- `aiohttp`: для работы с веб-сервисом.

---

Этот шаблон может служить основой для создания сложных ботов с минимальными усилиями на настройку и интеграцию часто используемых функций.
