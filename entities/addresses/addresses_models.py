"""Модель SQLAlchemy для истории адресов. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Addresses(Base):
    __tablename__ = "address_history"
    # Идентификатор записи адреса.
    id_address = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, ForeignKey("employees.id_employee"), nullable=False)
    # Город.
    city = Column(String(50), nullable=True)
    # Улица.
    street = Column(String(100), nullable=True)
    # Номер дома или здания.
    building = Column(String(10), nullable=True)
    # Номер квартиры.
    apartment = Column(String(10), nullable=True)
    # Дата регистрации по адресу.
    registration_date = Column(Date, nullable=True)
