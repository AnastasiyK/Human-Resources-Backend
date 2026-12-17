"""Модель SQLAlchemy для типов родства. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Relationtypes(Base):
    __tablename__ = "relation_types"
    # Идентификатор типа родства.
    id_relation_type = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Название типа родства.
    relation_name = Column(String(15), nullable=True)
