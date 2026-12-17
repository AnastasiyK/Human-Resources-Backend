"""Модель SQLAlchemy для структуры подразделений. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Companystructure(Base):
    __tablename__ = "company_structure"
    # Идентификатор подразделения.
    id_department = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Название подразделения.
    department_name = Column(String(35), nullable=True)
