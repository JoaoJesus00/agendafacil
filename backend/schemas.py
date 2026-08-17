from pydantic import BaseModel
from datetime import time, date
from decimal import Decimal
from backend.models import DiaDaSemana, StatusAgendamento

class EmpresasSchema(BaseModel):
    nome: str
    email: str
    senha: str
    telefone: str
    
    
class EmpresaPublica(BaseModel):
    nome: str
    telefone: str

    class Config:
        from_attributes = True
        

class EmpresaPrivada(BaseModel):
    id: int
    nome: str
    email: str
    slug: str
    telefone: str

    class Config:
        from_attributes = True
    

class ServicosSchema(BaseModel):
    nome: str
    preco: Decimal
    duracao_minutos: int
    descricao: str | None = None
    
    
class HorarioFuncionamentoSchema(BaseModel):
    dia_semana: DiaDaSemana
    hora_inicio: time
    hora_fim: time


class AgendamentosSchema(BaseModel):
    nome_cliente: str
    cliente_telefone: str
    observacao: str | None = None
    hora_inicio: time
    data: date 