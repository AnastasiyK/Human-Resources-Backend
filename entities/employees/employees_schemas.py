"""Схемы Pydantic для сотрудников. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EmployeesBase(BaseModel):
    last_name: str
    first_name: str
    middle_name: str | None = None
    birth_date: date | None = None
    birth_place: str | None = None
    hire_date: date | None = None
    fire_date: date | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EmployeesCreate(EmployeesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EmployeesUpdate(EmployeesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EmployeesPatch(BaseModel):
    last_name: Optional[str] = None
    first_name: Optional[str] = None
    middle_name: Optional[str] = None
    birth_date: Optional[date] = None
    birth_place: Optional[str] = None
    hire_date: Optional[date] = None
    fire_date: Optional[date] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EmployeesResponse(EmployeesBase):
    id_employee: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
