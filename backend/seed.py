from datetime import date
from database import SessionLocal
import models

def seed_database():
    db = SessionLocal()
    
    # Criar turmas
    turmas = [
        models.Turma(nome="1º Ano A", capacidade=30),
        models.Turma(nome="1º Ano B", capacidade=30),
        models.Turma(nome="2º Ano A", capacidade=25),
        models.Turma(nome="2º Ano B", capacidade=25),
        models.Turma(nome="3º Ano A", capacidade=35),
    ]
    
    for turma in turmas:
        db.add(turma)
    db.commit()
    
    # Criar alunos
    alunos = [
        models.Aluno(
            nome="Ana Silva",
            data_nascimento=date(2015, 3, 15),
            email="ana.silva@email.com",
            status="ativo",
            turma_id=1
        ),
        models.Aluno(
            nome="João Santos",
            data_nascimento=date(2015, 5, 20),
            email="joao.santos@email.com",
            status="ativo",
            turma_id=1
        ),
        models.Aluno(
            nome="Maria Oliveira",
            data_nascimento=date(2015, 7, 10),
            email="maria.oliveira@email.com",
            status="ativo",
            turma_id=2
        ),
        models.Aluno(
            nome="Pedro Costa",
            data_nascimento=date(2014, 2, 25),
            email="pedro.costa@email.com",
            status="ativo",
            turma_id=3
        ),
        models.Aluno(
            nome="Julia Lima",
            data_nascimento=date(2014, 9, 8),
            email="julia.lima@email.com",
            status="inativo"
        ),
        # Mais 15 alunos para atingir os 20 registros solicitados
        models.Aluno(
            nome="Lucas Ferreira",
            data_nascimento=date(2015, 1, 5),
            email="lucas.ferreira@email.com",
            status="ativo",
            turma_id=1
        ),
        models.Aluno(
            nome="Beatriz Souza",
            data_nascimento=date(2015, 4, 12),
            email="beatriz.souza@email.com",
            status="ativo",
            turma_id=2
        ),
        models.Aluno(
            nome="Gabriel Santos",
            data_nascimento=date(2014, 11, 30),
            email="gabriel.santos@email.com",
            status="ativo",
            turma_id=3
        ),
        models.Aluno(
            nome="Sofia Rodrigues",
            data_nascimento=date(2015, 6, 18),
            email="sofia.rodrigues@email.com",
            status="ativo",
            turma_id=4
        ),
        models.Aluno(
            nome="Matheus Lima",
            data_nascimento=date(2014, 8, 22),
            email="matheus.lima@email.com",
            status="ativo",
            turma_id=5
        ),
        models.Aluno(
            nome="Isabella Costa",
            data_nascimento=date(2015, 2, 14),
            email="isabella.costa@email.com",
            status="ativo",
            turma_id=1
        ),
        models.Aluno(
            nome="Davi Oliveira",
            data_nascimento=date(2014, 12, 3),
            email="davi.oliveira@email.com",
            status="ativo",
            turma_id=2
        ),
        models.Aluno(
            nome="Laura Pereira",
            data_nascimento=date(2015, 7, 25),
            email="laura.pereira@email.com",
            status="ativo",
            turma_id=3
        ),
        models.Aluno(
            nome="Enzo Silva",
            data_nascimento=date(2014, 10, 8),
            email="enzo.silva@email.com",
            status="ativo",
            turma_id=4
        ),
        models.Aluno(
            nome="Valentina Santos",
            data_nascimento=date(2015, 5, 1),
            email="valentina.santos@email.com",
            status="ativo",
            turma_id=5
        ),
        models.Aluno(
            nome="Arthur Ferreira",
            data_nascimento=date(2014, 9, 15),
            email="arthur.ferreira@email.com",
            status="inativo"
        ),
        models.Aluno(
            nome="Helena Costa",
            data_nascimento=date(2015, 3, 28),
            email="helena.costa@email.com",
            status="ativo",
            turma_id=1
        ),
        models.Aluno(
            nome="Bernardo Lima",
            data_nascimento=date(2014, 11, 11),
            email="bernardo.lima@email.com",
            status="ativo",
            turma_id=2
        ),
        models.Aluno(
            nome="Alice Rodrigues",
            data_nascimento=date(2015, 1, 20),
            email="alice.rodrigues@email.com",
            status="ativo",
            turma_id=3
        ),
        models.Aluno(
            nome="Miguel Oliveira",
            data_nascimento=date(2014, 7, 7),
            email="miguel.oliveira@email.com",
            status="ativo",
            turma_id=4
        )
    ]
    
    for aluno in alunos:
        db.add(aluno)
    db.commit()
    
    db.close()

if __name__ == "__main__":
    seed_database()
    print("Database seeded successfully!")
