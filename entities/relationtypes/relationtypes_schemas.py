"""Схемы Pydantic для типов родства. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class RelationtypesBase(BaseModel):
    relation_name: str | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class RelationtypesCreate(RelationtypesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class RelationtypesUpdate(RelationtypesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class RelationtypesPatch(BaseModel):
    relation_name: Optional[str] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class RelationtypesResponse(RelationtypesBase):
    id_relation_type: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
