"""Модель SQLAlchemy для истории карьеры. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Career(Base):
    __tablename__ = "career_history"
    # Идентификатор кадровой записи.
    id_career_history = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, ForeignKey("employees.id_employee"), nullable=False)
    # Идентификатор подразделения.
    id_department = Column(Integer, ForeignKey("company_structure.id_department"), nullable=False)
    # Название должности.
    job_title = Column(String(100), nullable=True)
    # Размер заработной платы.
    salary = Column(Numeric(15, 2), nullable=True)
    # Номер приказа.
    order_number = Column(String(50), nullable=True)
    # Дата приказа.
    order_date = Column(Date, nullable=True)
    # Дата перевода.
    transfer_date = Column(Date, nullable=True)
