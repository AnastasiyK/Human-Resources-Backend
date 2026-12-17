"""Схемы Pydantic для паспортной истории. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PassportHistoryBase(BaseModel):
    id_employee: int
    # Поля наследуются от базовой схемы.
    passport_series: str | None = None
    # Поля наследуются от базовой схемы.
    passport_number: str | None = None
    issue_date: date | None = None
    issued_by: str | None = None
    department_code: str | None = None
    record_date: date | None = None
    change_reason: str | None = None
    is_active: bool | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PassportHistoryCreate(PassportHistoryBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PassportHistoryUpdate(PassportHistoryBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PassportHistoryPatch(BaseModel):
    id_employee: Optional[int] = None
    # Поля наследуются от базовой схемы.
    passport_series: Optional[str] = None
    # Поля наследуются от базовой схемы.
    passport_number: Optional[str] = None
    issue_date: Optional[date] = None
    issued_by: Optional[str] = None
    department_code: Optional[str] = None
    record_date: Optional[date] = None
    change_reason: Optional[str] = None
    is_active: Optional[bool] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PassportHistoryResponse(PassportHistoryBase):
    id_passport: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
