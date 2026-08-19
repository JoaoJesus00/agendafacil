from fastapi import APIRouter, Depends
from database import get_db
from sqlalchemy.orm import Session
from schemas import ServicosSchema
from models import Servicos as ServicoModel
from models import Empresas as EmpresaModel

router = APIRouter()

@router.get("/empresas/{slug}/servicos")
def listar_servicos(slug: str, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    servicos = db.query(ServicoModel).filter(ServicoModel.empresa_id == empresa.id).all()
    return servicos


@router.post("/empresas/{slug}/servicos", status_code = 201)
def cadastrar_servico(slug: str, servico: ServicosSchema, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    novo_servico = ServicoModel(**servico.model_dump())
    novo_servico.empresa_id = empresa.id
    db.add(novo_servico)
    db.commit()
    db.refresh(novo_servico)
    return novo_servico


@router.delete("/empresas/{slug}/servicos/{servico_id}")
def deletar_servico(slug: str, servico_id: int, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    servico = db.query(ServicoModel).filter(ServicoModel.empresa_id == empresa.id).filter(ServicoModel.id == servico_id).first()
    db.delete(servico)
    db.commit()
    return {'message': f'Serviço {servico.nome} deletado!'}


@router.put("/empresas/{slug}/servicos/{servico_id}")
def atualizar_servico(slug: str, servico_id: int, servicoschema: ServicosSchema, db: Session = Depends(get_db)):
    empresa = db.query(EmpresaModel).filter(EmpresaModel.slug == slug).first()
    servico = db.query(ServicoModel).filter(ServicoModel.empresa_id == empresa.id).filter(ServicoModel.id == servico_id).first()
    servico.nome = servicoschema.nome
    servico.preco = servicoschema.preco
    servico.duracao_minutos = servicoschema.duracao_minutos
    servico.descricao = servicoschema.descricao
    db.commit()
    return servico