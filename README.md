# Workout Diary MVP

Backend сервис дневника тренировок на FastAPI, SQLAlchemy, Alembic, Pydantic и PostgreSQL (psycopg v3).

## Запуск

1. Окружение и зависимости:
   python -m venv .venv
   .\.venv\Scripts\pip.exe install -r requirements.txt pytest httpx

2. Настройте .env с переменной DATABASE_URL (без коммита секретов).

3. Миграции:
   .\.venv\Scripts\alembic.exe upgrade head

4. Запуск сервера:
   .\.venv\Scripts\uvicorn.exe app.main:app --reload

5. Автотесты:
   .\.venv\Scripts\pytest.exe -v
