"""Схемы Pydantic для истории карьеры. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CareerBase(BaseModel):
    id_employee: int
    id_department: int
    job_title: str | None = None
    salary: Decimal | None = None
    order_number: str | None = None
    order_date: date | None = None
    transfer_date: date | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CareerCreate(CareerBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CareerUpdate(CareerBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CareerPatch(BaseModel):
    id_employee: Optional[int] = None
    id_department: Optional[int] = None
    job_title: Optional[str] = None
    salary: Optional[Decimal] = None
    order_number: Optional[str] = None
    order_date: Optional[date] = None
    transfer_date: Optional[date] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CareerResponse(CareerBase):
    id_career_history: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
