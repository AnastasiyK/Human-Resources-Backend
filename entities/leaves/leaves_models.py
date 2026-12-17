"""Модель SQLAlchemy для отпусков. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Leaves(Base):
    __tablename__ = "leaves"
    # Идентификатор отпуска.
    id_leave = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, ForeignKey("employees.id_employee"), nullable=False)
    # Вид отпуска.
    leave_type = Column(String(20), nullable=True)
    # Количество дней.
    days_count = Column(Integer, nullable=True)
    # Дата начала периода.
    start_date = Column(Date, nullable=True)
    # Дата окончания периода.
    end_date = Column(Date, nullable=True)
    # Номер приказа.
    order_number = Column(String(15), nullable=True)
