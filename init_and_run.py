import asyncio
import psycopg2
from app.database import engine, Base
from app.models import Client  # ✅ важно, чтобы модель была импортирована
import uvicorn

async def init_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

if __name__ == "__main__":
    try:
        # проверяем соединение
        conn = psycopg2.connect(
            dbname="mydb",
            user="postgres",
            password="password",
            host="db",   # ✅ внутри docker-compose host должен быть 'db', не localhost
            port="5432"
        )
        conn.close()
        print("✅ Подключение к БД успешно")
    except Exception as e:
        print("❌ Ошибка при подключении к БД:", e)

    asyncio.run(init_tables())
    print("✅ Таблицы успешно созданы.")

    print("🚀 Запуск сервера FastAPI...")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000)
