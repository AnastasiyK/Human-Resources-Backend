from fastapi import APIRouter, Query, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal
from . import employees_service
from .employees_schemas import EmployeesCreate, EmployeesUpdate, EmployeesPatch, EmployeesResponse


# APIRouter объединяет маршруты этой сущности под общим URL-префиксом.
router = APIRouter(prefix="/employees", tags=["employees"])

# Создаёт сессию БД для запроса и закрывает её после завершения обработки.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/search")
def search_employees_controller(
    search: str = Query(default=""),
    db: Session = Depends(get_db),
):
    return employees_service.search_employees(db, search)

@router.get("/sort")
def sort_employees_controller(
    sort_order: str = "asc",
    db: Session = Depends(get_db)
):
    return employees_service.sort_employees(db, sort_order)

# GET: возвращает список записей; skip и limit используются для пагинации.
@router.get("/", response_model=list[EmployeesResponse])
def get_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return employees_service.get_all(db, skip=skip, limit=limit)


# Получение одного сотрудника по ID
@router.get("/{id_employee}", response_model=EmployeesResponse)
def get_employee(
    id_employee: int,
    db: Session = Depends(get_db)
):
    employee = employees_service.get_employee(db=db, employee_id=id_employee)

   
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Сотрудник не найден"
        )

    return employee


# POST: создаёт новую запись.
@router.post("/", response_model=EmployeesResponse, status_code=status.HTTP_201_CREATED)
def create_item(data: EmployeesCreate, db: Session = Depends(get_db)):
    return employees_service.create(db, data)


# PUT: полностью обновляет запись.
@router.put("/{item_id}", response_model=EmployeesResponse)
def update_item(item_id: int, data: EmployeesUpdate, db: Session = Depends(get_db)):
    item = employees_service.update(db, item_id, data)
    if item is None:
        # Код 404 сообщает клиенту, что запись с таким ID отсутствует.
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return item


# PATCH: обновляет только поля, переданные клиентом.
@router.patch("/{item_id}", response_model=EmployeesResponse)
def patch_item(item_id: int, data: EmployeesPatch, db: Session = Depends(get_db)):
    item = employees_service.patch(db, item_id, data)
    if item is None:
        # Код 404 сообщает клиенту, что запись с таким ID отсутствует.
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return item


# DELETE: удаляет запись по идентификатору.
@router.delete("/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = employees_service.delete(db, item_id)
    if item is None:
        # Код 404 сообщает клиенту, что запись с таким ID отсутствует.
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return {"message": "Запись успешно удалена"}