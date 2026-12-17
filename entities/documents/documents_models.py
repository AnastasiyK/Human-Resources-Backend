"""Модель SQLAlchemy для документов сотрудника. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Documents(Base):
    __tablename__ = "employee_documents"
    # UNIQUE запрещает несколько записей документов для одного сотрудника.
    __table_args__ = (UniqueConstraint("id_employee", name="uq_employee_documents_employee"),)
    # Идентификатор записи документов.
    id_documents = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, ForeignKey("employees.id_employee"), nullable=False)
    # ИНН сотрудника.
    inn = Column(String(12), nullable=True)
    # СНИЛС сотрудника.
    snils = Column(String(14), nullable=True)
    # Номер медицинского страхования.
    medical_insurance = Column(String(16), nullable=True)
