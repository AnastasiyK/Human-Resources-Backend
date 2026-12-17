"""Сервисный слой для истории адресов. Содержит операции чтения, создания, изменения и удаления записей."""

from sqlalchemy.orm import Session
from .addresses_models import Addresses
from .addresses_schemas import AddressesCreate, AddressesUpdate, AddressesPatch


# Получает список записей; skip — сколько пропустить, limit — максимум вернуть.
def get_all(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Addresses).offset(skip).limit(limit).all()


# Ищет запись по первичному ключу; если её нет, возвращает None.
def get_by_id(db: Session, item_id: int):
    return db.query(Addresses).filter(Addresses.id_address == item_id).first()


# Создаёт объект, добавляет его в сессию, сохраняет и перечитывает из БД.
def create(db: Session, data: AddressesCreate):
    db_item = Addresses(**data.model_dump(exclude_unset=True))
    # Добавляем новый объект в сессию SQLAlchemy.
    db.add(db_item)
    # Сохраняем изменения в PostgreSQL.
    db.commit()
    # Обновляем объект данными из базы, включая сгенерированный ID.
    db.refresh(db_item)
    return db_item


# Полностью обновляет поля записи. Если запись не найдена, возвращает None.
def update(db: Session, item_id: int, data: AddressesUpdate):
    db_item = get_by_id(db, item_id)
    if db_item is None:
        return None
    for field, value in data.model_dump().items():
        # Динамически присваиваем новое значение указанному полю объекта.
        setattr(db_item, field, value)
    # Сохраняем изменения в PostgreSQL.
    db.commit()
    # Обновляем объект данными из базы, включая сгенерированный ID.
    db.refresh(db_item)
    return db_item


# Частично обновляет только присланные поля, не затрагивая остальные.
def patch(db: Session, item_id: int, data: AddressesPatch):
    db_item = get_by_id(db, item_id)
    if db_item is None:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        # Динамически присваиваем новое значение указанному полю объекта.
        setattr(db_item, field, value)
    # Сохраняем изменения в PostgreSQL.
    db.commit()
    # Обновляем объект данными из базы, включая сгенерированный ID.
    db.refresh(db_item)
    return db_item


# Удаляет запись и сохраняет изменения в PostgreSQL.
def delete(db: Session, item_id: int):
    db_item = get_by_id(db, item_id)
    if db_item is None:
        return None
    # Помечаем найденный объект для удаления.
    db.delete(db_item)
    # Сохраняем изменения в PostgreSQL.
    db.commit()
    return db_item
