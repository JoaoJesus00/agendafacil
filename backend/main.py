from fastapi import FastAPI
from database import engine, Base
from routers import empresas, servicos, horarios

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(empresas.router)
app.include_router(servicos.router)
app.include_router(horarios.py)