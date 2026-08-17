from fastapi import APIRouter, Depends
from backend.database import get_db
from sqlalchemy.orm import Session
from backend.schemas import EmpresasSchema, EmpresaPublica, EmpresaPrivada
from backend.models import Empresas as EmpresaModel
from backend.models import Servicos as ServicosModel
from backend.models import HorarioFuncionamento as HorariosModel
from backend.models import Agendamentos as AgendamentosModel
from unidecode import unidecode

router = APIRouter()

@router.post("/empresas")
def cadastrar_empresa(empresa: EmpresasSchema, db: Session = Depends(get_db)):
    nova_empresa =  EmpresaModel(**empresa.model_dump())
    nova_empresa.slug = unidecode(nova_empresa.nome.lower().replace(' ', '-'))
    db.add(nova_empresa)
    db.commit()
    db.refresh(nova_empresa)
    return nova_empresa
    
@router.get("/empresas/{slug}", response_model=EmpresaPublica)
def buscar_empresa(slug: str, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    return empresa


@router.put("/empresas/{slug}", response_model=EmpresaPrivada)
def atualizar_empresa(slug: str, empresaschema: EmpresasSchema, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    empresa.nome = empresaschema.nome
    empresa.email = empresaschema.email
    empresa.senha = empresaschema.senha
    empresa.telefone = empresaschema.telefone
    db.commit()
    return empresa


@router.delete("/empresas/{slug}")
def deletar_empresa(slug: str, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    servicos = db.query(ServicosModel).filter(ServicosModel.empresa_id == empresa.id).all()
    horarios = db.query(HorariosModel).filter(HorariosModel.empresa_id == empresa.id).all()
    agendamentos = db.query(AgendamentosModel).filter(AgendamentosModel.empresa_id == empresa.id).all()
    for agendamento in agendamentos:
        db.delete(agendamento)
    for horario in horarios:
        db.delete(horario)
    for servico in servicos:
        db.delete(servico)
    db.delete(empresa)
    db.commit()
    return {'message': f'Empresa {empresa.nome} deletada!'}