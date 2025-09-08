from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Turma(Base):
    __tablename__ = "turmas"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)
    capacidade = Column(Integer)
    
    # Relationship with Aluno
    alunos = relationship("Aluno", back_populates="turma")

class Aluno(Base):
    __tablename__ = "alunos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)
    data_nascimento = Column(Date)
    email = Column(String, nullable=True)
    status = Column(String)  # 'ativo' ou 'inativo'
    turma_id = Column(Integer, ForeignKey("turmas.id"), nullable=True)
    
    # Relationship with Turma
    turma = relationship("Turma", back_populates="alunos")
