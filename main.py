from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
import models, schemas
from database import engine, SessionLocal
from typing import List
from sqlalchemy.orm import joinedload

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/', response_class=HTMLResponse)

def home_page():
    index = '''
        <html>
        <head>
            <title>Sistema Acadêmico</title>
            <style>
                body { font-family: Arial, sans-serif; background-color: #f4f4f9; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
                .container { text-align: center; padding: 50px; background: white; border-radius: 15px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); }
                h1 { color: #2c3e50; }
                p { color: #7f8c8d; font-size: 1.2rem; }
                .btn { display: inline-block; margin-top: 20px; padding: 10px 20px; background-color: #3498db; color: white; text-decoration: none; border-radius: 5px; transition: 0.3s; }
                .btn:hover { background-color: #2980b9; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📚 Bem-vindo ao Sistema de Gestão Acadêmica</h1>
                <p>API desenvolvida com <strong>FastAPI</strong> e <strong>PostgreSQL</strong>.</p>
                <a href="/docs" class="btn">Ver Documentação (Swagger)</a>
            </div>
        </body>
    </html>'''
    return index

@app.post('/estudantes/', response_model=schemas.Estudante)

def criar_estudante(estudante: schemas.EstudanteCreate, db: Session = Depends(get_db)):
    db_estudante = models.Estudante(
        nome = estudante.nome,
        perfil = models.Perfil(**estudante.perfil.dict())
    )
    db.add(db_estudante)
    db.commit()
    db.refresh(db_estudante)
    return db_estudante

@app.get('/estudantes/', response_model= List[schemas.Estudante])

def listar_estudantes(db: Session = Depends(get_db)):
    estudantes = db.query(models.Estudante).options(
        joinedload(models.Estudante.perfil)
    ).all()
    return estudantes

@app.post('/disciplinas/', response_model= schemas.Disciplina)

def criar_disciplina(disciplina: schemas.DisciplinaCreate, db: Session = Depends(get_db)):
    db_disciplina = models.Disciplina(**disciplina.dict())
    db.add(db_disciplina)
    db.commit()
    db.refresh(db_disciplina)
    return db_disciplina

@app.get('/disciplinas/', response_model= List[schemas.Disciplina])

def listar_disciplinas(db: Session = Depends(get_db)):
    disciplinas = db.query(models.Disciplina).all()
    return disciplinas

@app.post('/professores', response_model= schemas.Professor)

def criar_professor(professor: schemas.ProfessorCreate, db: Session = Depends(get_db)):
    db_professor = models.Professor(**professor.dict())
    db.add(db_professor)
    db.commit()
    db.refresh(db_professor)
    return db_professor

@app.get('/professores', response_model=List[schemas.Professor])

def listar_professores(db: Session = Depends(get_db)):
    professores = db.query(models.Professor).all()
    return professores

@app.post('/matriculas/', response_model= schemas.Matricula)

def criar_matricula(matricula: schemas.MatriculaCreate, db: Session = Depends(get_db)):
    db_matricula = models.Matricula(**matricula.dict())
    db.add(db_matricula)
    db.commit()
    db.refresh(matricula)
    return db_matricula

@app.get('/matriculas/', response_model= List[schemas.Matricula])

def listar_matriculas(db: Session = Depends(get_db)):
    matriculas = db.query(models.Matricula).all()
    return matriculas