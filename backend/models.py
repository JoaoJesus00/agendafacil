import enum
from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, Enum, Time, Date
from backend.database import Base

class DiaDaSemana(enum.Enum):
    SEGUNDA = 'Segunda-feira'
    TERCA = 'Terça-feira'
    QUARTA = 'Quarta-feira'
    QUINTA = 'Quinta-feira'
    SEXTA = 'Sexta-feira'
    SABADO = 'Sábado'
    DOMINGO = 'Domingo'
    
class StatusAgendamento(enum.Enum):
    pendente = 'Pendente'
    confirmado = 'Confirmado'
    cancelado = 'Cancelado'

class Empresas(Base):
    __tablename__ = "empresas"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    senha = Column(String(100), nullable=False)
    telefone = Column(String(20), nullable=False)
    slug = Column(String(150), unique=True, index=True, nullable=False)
    
    
class Servicos(Base):
    __tablename__ = "servicos"
    
    id = Column(Integer, primary_key=True, index=True)
    empresa_id = Column(Integer, ForeignKey('empresas.id'), nullable=False)
    nome = Column(String(150), nullable=False)
    preco = Column(Numeric(precision=10, scale=2, asdecimal=True), nullable=False)
    duracao_minutos = Column(Integer, nullable=False)
    descricao = Column(String(300), nullable=True)
    
    
class HorarioFuncionamento(Base):
    __tablename__ = "horarios"
    
    id = Column(Integer, primary_key=True, index=True)
    empresa_id = Column(Integer, ForeignKey('empresas.id'), nullable=False)
    dia_semana =  Column(Enum(DiaDaSemana), nullable=False)
    hora_inicio = Column(Time, nullable=False)
    hora_fim = Column(Time, nullable=False)
    
    
class Agendamentos(Base):
    __tablename__ = "agendamentos"
    
    id = Column(Integer, primary_key=True, index=True)
    empresa_id = Column(Integer, ForeignKey('empresas.id'), nullable=False)
    servico_id = Column(Integer, ForeignKey('servicos.id'), nullable=False)
    cliente_nome = Column(String(100), nullable=False)
    cliente_telefone = Column(String(20), nullable=False)
    observacao = Column(String(300), nullable=True)
    hora_inicio = Column(Time, nullable=False)
    hora_fim = Column(Time, nullable=False)
    status = Column(Enum(StatusAgendamento), nullable=False, default="Pendente")
    data = Column(Date, nullable=False)