"""Модель SQLAlchemy для образования. Описывает таблицу PostgreSQL и её столбцы."""

from sqlalchemy import Column, Integer, String, Date, Text, Numeric, Boolean, ForeignKey, UniqueConstraint
from database import Base


# ORM-класс: объект этого класса соответствует строке таблицы PostgreSQL.
class Education(Base):
    __tablename__ = "education"
    # Идентификатор записи об образовании.
    id_education = Column(Integer, primary_key=True, index=True, autoincrement=True)
    # Идентификатор сотрудника; первичный ключ.
    id_employee = Column(Integer, ForeignKey("employees.id_employee"), nullable=False)
    # Уровень образования.
    education_level = Column(String(50), nullable=True)
    # Название учебного заведения.
    school_name = Column(String(255), nullable=True)
    # Поле таблицы PostgreSQL; имя соответствует столбцу в схеме БД.
    speciality = Column(String(150), nullable=True)
    # Квалификация.
    qualification = Column(String(150), nullable=True)
    # Номер диплома.
    diploma_number = Column(String(50), nullable=True)
    # Дата окончания обучения.
    graduation_date = Column(Date, nullable=True)
