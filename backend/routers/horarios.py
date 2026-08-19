from fastapi import APIRouter, Depends
from database import get_db
from sqlalchemy.orm import Session
from schemas import HorarioFuncionamentoSchema as HorarioSchema
from models import HorarioFuncionamento as HorarioModel
from models import Empresas as EmpresaModel

router = APIRouter()

@router.get("/empresas/{slug}/horarios")
def mostrar_horarios(slug: str, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    horarios = db.query(HorarioModel).filter(HorarioModel.empresa_id == empresa.id).all()
    return horarios


@router.post("/empresas/{slug}/horarios", status_code = 201)
def cadastrar_horario(slug: str, horario: HorarioSchema, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    novo_horario = HorarioModel(**horario.model_dump())
    novo_horario.empresa_id = empresa.id
    db.add(novo_horario)
    db.commit()
    db.refresh(novo_horario)
    return novo_horario


@router.delete("/empresas/{slug}/horarios/{horario_id}")
def deletar_horario(slug: str, horario_id: int, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    horario = db.query(HorarioModel).filter(HorarioModel.empresa_id == empresa.id).filter(HorarioModel.id == horario_id).first()
    db.delete(horario)
    db.commit()
    return {'message': 'Horário deletado com sucesso!'}


@router.put("/empresas/{slug}/horarios/{horario_id}")
def atualizar_horario(slug: str, horario_id: int, horarioschema: HorarioSchema, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    horario = db.query(HorarioModel).filter(HorarioModel.empresa_id == empresa.id).filter(HorarioModel.id == horario_id).first()
    horario.dia_semana = horarioschema.dia_semana
    horario.hora_inicio = horarioschema.hora_inicio
    horario.hora_fim = horarioschema.hora_fim
    db.commit()
    return horario
    