48 Python-файлов для backend/entities

В каждой из 12 папок находятся ровно 4 рабочих файла: controller, models, service, schemas.
Поддерживаемые операции: GET список, GET по ID, POST, PUT, PATCH, DELETE.

Основа: презентация по FastAPI и схема PostgreSQL, предоставленные пользователем.

В backend/database.py должен быть создан Base и SessionLocal, как в презентации.
Пример подключения:

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://postgres:password@localhost:5432/postgres"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

Создайте таблицы после импорта всех моделей:
Base.metadata.create_all(bind=engine)

В main.py подключите роутеры по примеру main_imports_example.py.
Установите зависимости из презентации: fastapi, uvicorn, sqlalchemy, psycopg2-binary.

Важно: на схеме не обозначены NOT NULL для большинства полей, поэтому в схемах
необязательные поля оставлены Optional. Внешние ключи обязательны там, где связь
однозначно видна. employee_documents.id_employee сделан UNIQUE согласно пояснению
презентации о связи один-к-одному. ON DELETE RESTRICT/CASCADE на фото не читается,
поэтому поведение удаления внешними ключами отдельно не задано.
