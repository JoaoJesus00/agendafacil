from fastapi import FastAPI
from backend.database import engine, Base
from backend.models import Empresas, Servicos, HorarioFuncionamento, Agendamentos
from routers import empresas

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(empresas.router)