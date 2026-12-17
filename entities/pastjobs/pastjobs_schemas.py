"""Схемы Pydantic для предыдущих мест работы. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PastjobsBase(BaseModel):
    id_employee: int
    company_name: str | None = None
    job_title: str | None = None
    start_date: date | None = None
    end_date: date | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PastjobsCreate(PastjobsBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PastjobsUpdate(PastjobsBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PastjobsPatch(BaseModel):
    id_employee: Optional[int] = None
    company_name: Optional[str] = None
    job_title: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class PastjobsResponse(PastjobsBase):
    id_past_job: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
