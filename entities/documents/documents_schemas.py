"""Схемы Pydantic для документов сотрудника. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class DocumentsBase(BaseModel):
    id_employee: int
    inn: str | None = None
    snils: str | None = None
    medical_insurance: str | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class DocumentsCreate(DocumentsBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class DocumentsUpdate(DocumentsBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class DocumentsPatch(BaseModel):
    id_employee: Optional[int] = None
    inn: Optional[str] = None
    snils: Optional[str] = None
    medical_insurance: Optional[str] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class DocumentsResponse(DocumentsBase):
    id_documents: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
