from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Приложение",
    description="Система управления",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Приложение работает!"}


# Подключение всех контроллеров
from entities.addresses.addresses_controller import router as addresses_router
from entities.career.career_controller import router as career_router
from entities.companystructure.companystructure_controller import router as companystructure_router
from entities.documents.documents_controller import router as documents_router
from entities.education.education_controller import router as education_router
from entities.employees.employees_controller import router as employees_router
from entities.familymembers.familymembers_controller import router as familymembers_router
from entities.leaves.leaves_controller import router as leaves_router
from entities.passporthistory.passportHistory_controller import router as PassportHistory_router
from entities.pastjobs.pastjobs_controller import router as pastjobs_router
from entities.relationtypes.relationtypes_controller import router as relationtypes_router
from entities.sickleaves.sickleaves_controller import router as sickleaves_router

# Регистрация маршрутов
app.include_router(addresses_router)
app.include_router(career_router)
app.include_router(companystructure_router)
app.include_router(documents_router)
app.include_router(education_router)
app.include_router(employees_router)
app.include_router(familymembers_router)
app.include_router(leaves_router)
app.include_router(PassportHistory_router)
app.include_router(pastjobs_router)
app.include_router(relationtypes_router)
app.include_router(sickleaves_router)

# Импорт всех моделей перед созданием таблиц
from database import Base, engine

from entities.addresses.addresses_models import *
from entities.career.career_models import *
from entities.companystructure.companystructure_models import *
from entities.documents.documents_models import *
from entities.education.education_models import *
from entities.employees.employees_models import *
from entities.familymembers.familymembers_models import *
from entities.leaves.leaves_models import *
from entities.passporthistory.passportHistory_models import *
from entities.pastjobs.pastjobs_models import *
from entities.relationtypes.relationtypes_models import *
from entities.sickleaves.sickleaves_models import *

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "Приложение работает!"}