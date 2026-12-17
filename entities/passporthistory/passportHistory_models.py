"""Модель SQLAlchemy для паспортной истории. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class PassportHistory(Base):
    __tablename__ = "passport_history"
    # Идентификатор записи паспортной истории.
    id_passport = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, ForeignKey("employees.id_employee"), nullable=False)
    # Серия паспорта.
    passport_series = Column(String(4), nullable=True)
    # Номер паспорта.
    passport_number = Column(String(6), nullable=True)
    # Дата выдачи паспорта.
    issue_date = Column(Date, nullable=True)
    # Орган, выдавший паспорт.
    issued_by = Column(Text, nullable=True)
    # Код подразделения, выдавшего паспорт.
    department_code = Column(String(7), nullable=True)
    # Дата записи.
    record_date = Column(Date, nullable=True)
    # Причина изменения данных.
    change_reason = Column(String(50), nullable=True)
    # Признак актуальности записи.
    is_active = Column(Boolean, nullable=True)
