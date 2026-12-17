"""Схемы Pydantic для образования. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EducationBase(BaseModel):
    id_employee: int
    education_level: str | None = None
    school_name: str | None = None
    speciality: str | None = None
    qualification: str | None = None
    diploma_number: str | None = None
    graduation_date: date | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EducationCreate(EducationBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EducationUpdate(EducationBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EducationPatch(BaseModel):
    id_employee: Optional[int] = None
    education_level: Optional[str] = None
    school_name: Optional[str] = None
    speciality: Optional[str] = None
    qualification: Optional[str] = None
    diploma_number: Optional[str] = None
    graduation_date: Optional[date] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class EducationResponse(EducationBase):
    id_education: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
