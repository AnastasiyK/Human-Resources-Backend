"""Контроллер FastAPI для членов семьи. Объявляет HTTP-маршруты и передаёт работу сервисному слою."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import SessionLocal
from . import familymembers_service as service
from .familymembers_schemas import FamilymembersCreate, FamilymembersUpdate, FamilymembersPatch, FamilymembersResponse

# APIRouter объединяет маршруты этой сущности под общим URL-префиксом.
router = APIRouter(prefix="/family-members", tags=["family_members"])


# Создаёт сессию БД для запроса и закрывает её после завершения обработки.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# GET: возвращает список записей; skip и limit используются для пагинации.
@router.get("/", response_model=list[FamilymembersResponse])
def get_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return service.get_all(db, skip=skip, limit=limit)


# GET: возвращает одну запись по её идентификатору.
@router.get("/{item_id}", response_model=FamilymembersResponse)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = service.get_by_id(db, item_id)
    if item is None:
        # Код 404 сообщает клиенту, что запись с таким ID отсутствует.
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return item


# POST: создаёт новую запись.
@router.post("/", response_model=FamilymembersResponse, status_code=status.HTTP_201_CREATED)
def create_item(data: FamilymembersCreate, db: Session = Depends(get_db)):
    return service.create(db, data)


# PUT: полностью обновляет запись.
@router.put("/{item_id}", response_model=FamilymembersResponse)
def update_item(item_id: int, data: FamilymembersUpdate, db: Session = Depends(get_db)):
    item = service.update(db, item_id, data)
    if item is None:
        # Код 404 сообщает клиенту, что запись с таким ID отсутствует.
        raise HTTPException(status_code=404, detail="Запись не найдена")
    return item


# PATCH: обновляет только поля, переданные клиентом.
@router.patch("/{item_id}", response_model=FamilymembersResponse)
def patch_item(item_id: int, data: FamilymembersPatch, db: Session = Depends(get_db)):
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
