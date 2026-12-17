"""Схемы Pydantic для отпусков. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class LeavesBase(BaseModel):
    id_employee: int
    leave_type: str | None = None
    days_count: int | None = None
    start_date: date | None = None
    end_date: date | None = None
    order_number: str | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class LeavesCreate(LeavesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class LeavesUpdate(LeavesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class LeavesPatch(BaseModel):
    id_employee: Optional[int] = None
    leave_type: Optional[str] = None
    days_count: Optional[int] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    order_number: Optional[str] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class LeavesResponse(LeavesBase):
    id_leave: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
