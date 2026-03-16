# Защищённый API для работы с большой языковой моделью

FastAPI-сервис с JWT-аутентификацией, SQLite и проксированием запросов к LLM через OpenRouter.

## Установка и запуск

### 1. Установка uv

```bash
pip install uv
```

### 2. Настройка переменных окружения

Скопируйте `.env.example` в `.env` и заполните `OPENROUTER_API_KEY`:

```bash
cp .env.example .env
```

### 3. Запуск приложения

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

После запуска Swagger UI доступен по адресу: http://localhost:8000/docs

### 4. Проверка кода линтером

```bash
uv run ruff check
```

## Эндпоинты

### Auth
- `POST /auth/register` — Регистрация пользователя
- `POST /auth/login` — Логин и получение JWT
- `GET /auth/me` — Профиль текущего пользователя

### Chat
- `POST /chat` — Отправка запроса к LLM
- `GET /chat/history` — Получение истории диалога
- `DELETE /chat/history` — Очистка истории диалога

### Health
- `GET /health` — Проверка статуса сервера

## Демо

### Регистрация

`POST /auth/register` — запрос:

![POST /auth/register — запрос](docs/screenshots/01.%20POST%20register%20request.png)

`POST /auth/register` — ответ:

![POST /auth/register — ответ](docs/screenshots/02.%20POST%20register%20response.png)

### Логин

`POST /auth/login` — запрос:

![POST /auth/login — запрос](docs/screenshots/03.%20Login%20request.png)

`POST /auth/login` — ответ:

![POST /auth/login — ответ](docs/screenshots/04.%20Login%20response.png)

### Чат

`POST /chat` — отправка запроса к LLM:

![POST /chat — отправка запроса к LLM](docs/screenshots/05.%20POST%20chat.png)

### История

`GET /chat/history` — получение истории:

![GET /chat/history — получение истории](docs/screenshots/06.%20GET%20history.png)

`DELETE /chat/history` — очистка истории:

![DELETE /chat/history — очистка истории](docs/screenshots/07.%20DELETE%20history.png)
