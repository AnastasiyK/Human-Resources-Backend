"""Контроллер FastAPI для структуры подразделений. Объявляет HTTP-маршруты и передаёт работу сервисному слою."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal
from . import companystructure_service as service
from .companystructure_schemas import CompanystructureCreate, CompanystructureUpdate, CompanystructurePatch, CompanystructureResponse

# APIRouter объединяет маршруты этой сущности под общим URL-префиксом.
router = APIRouter(prefix="/company-structure", tags=["company_structure"])


# Создаёт сессию БД для запроса и закрывает её после завершения обработки.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# GET: возвращает список записей; skip и limit используются для пагинации.
@router.get("/", response_model=list[CompanystructureResponse])
def get_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.get_all(db, skip=skip, limit=limit)


# GET: возвращает одну запись по её идентификатору.
@router.get("/{item_id}", response_model=CompanystructureResponse)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = service.get_by_id(db, item_id)
    if item is None:
        # Код 404 сообщает клиенту, что запись с таким ID отсутствует.
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return item


# POST: создаёт новую запись.
@router.post("/", response_model=CompanystructureResponse, status_code=status.HTTP_201_CREATED)
def create_item(data: CompanystructureCreate, db: Session = Depends(get_db)):
    return service.create(db, data)


# PUT: полностью обновляет запись.
@router.put("/{item_id}", response_model=CompanystructureResponse)
def update_item(item_id: int, data: CompanystructureUpdate, db: Session = Depends(get_db)):
    item = service.update(db, item_id, data)
    if item is None:
        # Код 404 сообщает клиенту, что запись с таким ID отсутствует.
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return item


# PATCH: обновляет только поля, переданные клиентом.
@router.patch("/{item_id}", response_model=CompanystructureResponse)
def patch_item(item_id: int, data: CompanystructurePatch, db: Session = Depends(get_db)):
    item = service.patch(db, item_id, data)
    if item is None:
        # Код 404 сообщает клиенту, что запись с таким ID отсутствует.
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return item


# DELETE: удаляет запись по идентификатору.
@router.delete("/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = service.delete(db, item_id)
    if item is None:
        # Код 404 сообщает клиенту, что запись с таким ID отсутствует.
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return {"message": "Запись успешно удалена"}
