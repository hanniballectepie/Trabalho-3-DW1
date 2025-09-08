from fastapi import FastAPI, HTTPException, Depends, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import date
import models
import database
from pydantic import BaseModel, EmailStr, constr

# Create FastAPI app instance
app = FastAPI(title="Gestão Escolar API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins in development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class TurmaBase(BaseModel):
    nome: str
    capacidade: int

class TurmaCreate(TurmaBase):
    pass

class Turma(TurmaBase):
    id: int
    
    class Config:
        orm_mode = True

class AlunoBase(BaseModel):
    nome: constr(min_length=3, max_length=80)
    data_nascimento: date
    email: Optional[EmailStr] = None
    status: str = "inativo"
    turma_id: Optional[int] = None

class AlunoCreate(AlunoBase):
    pass

class Aluno(AlunoBase):
    id: int
    
    class Config:
        orm_mode = True

class Matricula(BaseModel):
    aluno_id: int
    turma_id: int

# Create database tables
models.Base.metadata.create_all(bind=database.engine)

# Endpoints
@app.get("/alunos", response_model=List[Aluno])
def listar_alunos(
    search: Optional[str] = None,
    turma_id: Optional[int] = None,
    status: Optional[str] = None,
    db: Session = Depends(database.get_db)
):
    query = db.query(models.Aluno)
    
    if search:
        query = query.filter(models.Aluno.nome.ilike(f"%{search}%"))
    if turma_id:
        query = query.filter(models.Aluno.turma_id == turma_id)
    if status:
        query = query.filter(models.Aluno.status == status)
        
    return query.all()

@app.post("/alunos", response_model=Aluno)
def criar_aluno(aluno: AlunoCreate, db: Session = Depends(database.get_db)):
    db_aluno = models.Aluno(**aluno.dict())
    db.add(db_aluno)
    db.commit()
    db.refresh(db_aluno)
    return db_aluno

@app.put("/alunos/{id}", response_model=Aluno)
def atualizar_aluno(id: int, aluno: AlunoCreate, db: Session = Depends(database.get_db)):
    db_aluno = db.query(models.Aluno).filter(models.Aluno.id == id).first()
    if not db_aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    
    for key, value in aluno.dict().items():
        setattr(db_aluno, key, value)
    
    db.commit()
    db.refresh(db_aluno)
    return db_aluno

@app.delete("/alunos/{id}")
def deletar_aluno(id: int, db: Session = Depends(database.get_db)):
    db_aluno = db.query(models.Aluno).filter(models.Aluno.id == id).first()
    if not db_aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    
    db.delete(db_aluno)
    db.commit()
    return {"message": "Aluno removido com sucesso"}

@app.get("/turmas", response_model=List[Turma])
def listar_turmas(db: Session = Depends(database.get_db)):
    return db.query(models.Turma).all()

@app.post("/turmas", response_model=Turma)
def criar_turma(turma: TurmaCreate, db: Session = Depends(database.get_db)):
    db_turma = models.Turma(**turma.dict())
    db.add(db_turma)
    db.commit()
    db.refresh(db_turma)
    return db_turma

@app.post("/matriculas")
def realizar_matricula(matricula: Matricula, db: Session = Depends(database.get_db)):
    # Verificar se aluno existe
    aluno = db.query(models.Aluno).filter(models.Aluno.id == matricula.aluno_id).first()
    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    
    # Verificar se turma existe
    turma = db.query(models.Turma).filter(models.Turma.id == matricula.turma_id).first()
    if not turma:
        raise HTTPException(status_code=404, detail="Turma não encontrada")
    
    # Verificar capacidade da turma
    alunos_na_turma = db.query(models.Aluno).filter(
        models.Aluno.turma_id == matricula.turma_id,
        models.Aluno.status == "ativo"
    ).count()
    
    if alunos_na_turma >= turma.capacidade:
        raise HTTPException(status_code=400, detail="Turma está cheia")
    
    # Realizar matrícula
    aluno.turma_id = matricula.turma_id
    aluno.status = "ativo"
    
    db.commit()
    db.refresh(aluno)
    return {"message": "Matrícula realizada com sucesso"}
