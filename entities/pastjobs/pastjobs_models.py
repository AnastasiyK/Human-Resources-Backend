"""Модель SQLAlchemy для предыдущих мест работы. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Pastjobs(Base):
    __tablename__ = "past_jobs"
    # Идентификатор предыдущего места работы.
    id_past_job = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, ForeignKey("employees.id_employee"), nullable=False)
    # Название организации.
    company_name = Column(String(100), nullable=True)
    # Название должности.
    job_title = Column(String(35), nullable=True)
    # Дата начала периода.
    start_date = Column(Date, nullable=True)
    # Дата окончания периода.
    end_date = Column(Date, nullable=True)
