"""Модель SQLAlchemy для членов семьи. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Familymembers(Base):
    __tablename__ = "family_members"
    # Идентификатор записи члена семьи.
    id_relative = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, ForeignKey("employees.id_employee"), nullable=False)
    # Идентификатор типа родства.
    id_relation_type = Column(Integer, ForeignKey("relation_types.id_relation_type"), nullable=False)
    # Имя или ФИО родственника.
    relative_name = Column(String(255), nullable=True)
    # Дата рождения.
    birth_date = Column(Date, nullable=True)
