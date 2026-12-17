"""Схемы Pydantic для истории адресов. Проверяют входные данные и задают структуру ответа API."""

from datetime import date
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class AddressesBase(BaseModel):
    id_employee: int
    city: str | None = None
    street: str | None = None
    building: str | None = None
    apartment: str | None = None
    registration_date: date | None = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class AddressesCreate(AddressesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class AddressesUpdate(AddressesBase):
    # Поля наследуются от базовой схемы.
    pass

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class AddressesPatch(BaseModel):
    id_employee: Optional[int] = None
    city: Optional[str] = None
    street: Optional[str] = None
    building: Optional[str] = None
    apartment: Optional[str] = None
    registration_date: Optional[date] = None

# Pydantic-схема определяет поля и проверяет данные, поступающие через API.
class AddressesResponse(AddressesBase):
    id_address: int
    # Позволяет создавать ответ из ORM-объекта SQLAlchemy.
    model_config = ConfigDict(from_attributes=True)
