from typing import List, Optional
from pydantic import BaseModel

class Estudante(BaseModel):
    id: int
    nome: str
    perfil: Optional[Perfil] = None

    class Config:
        from_attributes = True

class EstudanteCreate(BaseModel):
    nome: str
    email: str
    perfil: PerfilCreate

class Perfil(BaseModel):
    id: int
    idade: int
    endereco: str

    class Config:
        from_attributes = True

    
class PerfilCreate(BaseModel):
    idade: int
    endereco: str

class Disciplina(BaseModel):
    id: int
    nome: str
    descricao: str

    class Config:
        from_attributes = True

class DisciplinaCreate(BaseModel):
    nome: str
    descricao: str

class Matricula(BaseModel):
    id: int
    estudante_id: int
    disciplina_id: int

    class Config:
        from_attributes = True

class MatriculaCreate(BaseModel):
    estudante_id: int
    disciplina_id: int

class Professor(BaseModel):
    id: int
    nome: str

    class Config:
        from_attributes = True

class ProfessorCreate(BaseModel):
    nome: str