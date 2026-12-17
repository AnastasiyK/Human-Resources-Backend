"""Модель SQLAlchemy для больничных листов. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Sickleaves(Base):
    __tablename__ = "sick_leaves"
    # Идентификатор больничного.
    id_sick_leave = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, ForeignKey("employees.id_employee"), nullable=False)
    # Номер документа.
    document_number = Column(String(12), nullable=True)
    # Дата начала периода.
    start_date = Column(Date, nullable=True)
    # Дата окончания периода.
    end_date = Column(Date, nullable=True)
    # Количество дней.
    days_count = Column(Integer, nullable=True)
