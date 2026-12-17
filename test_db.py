# print("Файл test_db.py запущен")

from database import engine
from sqlalchemy import text

print("Файл database.py подключен")

try:
    print("Проверка подключения к PostgreSQL")

    with engine.connect() as connection:
        result = connection.execute(text("SELECT version()"))
        version = result.fetchone()

        print("Подключение к PostgreSQL успешно!")
        print("Версия базы данных:")
        print(version[0])

except Exception as error:
    print("Не удалось подключиться к PostgreSQL")
    print("Причина ошибки:")
    print(error)

print("Проверка завершена")