from sqlalchemy.orm import Session
from .employees_models import Employees
from .employees_schemas import EmployeesCreate, EmployeesUpdate, EmployeesPatch
from sqlalchemy import and_, or_

# Получает список записей; skip — сколько пропустить, limit — максимум вернуть.
def get_all(db: Session, skip: int = 0, limit: int = 100):
    return db.query(Employees).offset(skip).limit(limit).all()

# Получение сотрудника по ID
def get_employee(db: Session, employee_id: int):

    employee = db.query(Employees).filter(
        Employees.id_employee == employee_id
    ).first()

    return employee

# Создаёт объект, добавляет его в сессию, сохраняет и перечитывает из БД.
def create(db: Session, data: EmployeesCreate):
    db_item = Employees(**data.model_dump(exclude_unset=True))
    # Добавляем новый объект в сессию SQLAlchemy.
    db.add(db_item)
    # Сохраняем изменения в PostgreSQL.
    db.commit()
    # Обновляем объект данными из базы, включая сгенерированный ID.
    db.refresh(db_item)
    return db_item


# Полностью обновляет поля записи. Если запись не найдена, возвращает None.
def update(db: Session, item_id: int, data: EmployeesUpdate):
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
def patch(db: Session, item_id: int, data: EmployeesPatch):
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


# поиск сотрудника
def search_employees(db: Session, search: str):
    words = search.strip().split()

    if not words:
        return db.query(Employees).all()

    filters = []

    for word in words:
        filters.append(
            or_(
                Employees.first_name.ilike(f"%{word}%"),
                Employees.last_name.ilike(f"%{word}%"),
            )
        )

    return db.query(Employees).filter(
        and_(*filters)
    ).all()

# Сортировка сотрудников по фамилии
def sort_employees(db: Session, sort_order: str = "asc"):
    query = db.query(Employees)

    if sort_order == "desc":
        query = query.order_by(Employees.last_name.desc())
    else:
        query = query.order_by(Employees.last_name.asc())

    return query.all()