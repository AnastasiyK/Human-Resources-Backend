"""Схемы Pydantic для членов семьи. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class FamilymembersBase(BaseModel):
    id_employee: int
    id_relation_type: int
    relative_name: str | None = None
    birth_date: date | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class FamilymembersCreate(FamilymembersBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class FamilymembersUpdate(FamilymembersBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class FamilymembersPatch(BaseModel):
    id_employee: Optional[int] = None
    id_relation_type: Optional[int] = None
    relative_name: Optional[str] = None
    birth_date: Optional[date] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class FamilymembersResponse(FamilymembersBase):
    id_relative: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
