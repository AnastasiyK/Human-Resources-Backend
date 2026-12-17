"""Схемы Pydantic для больничных листов. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class SickleavesBase(BaseModel):
    id_employee: int
    document_number: str | None = None
    start_date: date | None = None
    end_date: date | None = None
    days_count: int | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class SickleavesCreate(SickleavesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class SickleavesUpdate(SickleavesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class SickleavesPatch(BaseModel):
    id_employee: Optional[int] = None
    document_number: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    days_count: Optional[int] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class SickleavesResponse(SickleavesBase):
    id_sick_leave: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
