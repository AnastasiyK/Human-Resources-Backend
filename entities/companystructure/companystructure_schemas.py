"""Схемы Pydantic для структуры подразделений. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CompanystructureBase(BaseModel):
    department_name: str | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CompanystructureCreate(CompanystructureBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CompanystructureUpdate(CompanystructureBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CompanystructurePatch(BaseModel):
    department_name: Optional[str] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class CompanystructureResponse(CompanystructureBase):
    id_department: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
