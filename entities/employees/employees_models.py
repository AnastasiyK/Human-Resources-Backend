"""Модель SQLAlchemy для сотрудников. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Employees(Base):
    __tablename__ = "employees"
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Фамилия сотрудника.
    last_name = Column(String(40), nullable=False)
    # Имя сотрудника.
    first_name = Column(String(40), nullable=False)
    # Отчество сотрудника.
    middle_name = Column(String(40), nullable=True)
    # Дата рождения.
    birth_date = Column(Date, nullable=True)
    # Место рождения.
    birth_place = Column(Text, nullable=True)
    # Дата приёма на работу.
    hire_date = Column(Date, nullable=True)
    # Дата увольнения.
    fire_date = Column(Date, nullable=True)
