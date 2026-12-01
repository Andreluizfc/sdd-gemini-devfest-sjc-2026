from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.staticfiles import StaticFiles
from sqlmodel import Session, select
from app.database import init_db, get_session
from app.models import Inscricao, InscricaoCreate

@asynccontextmanager
async def lifespan(app: FastAPI):
    # O evento de startup garante que o banco de dados esteja pronto ao iniciar a API
    init_db()
    yield

# Inicialização da aplicação FastAPI com metadados básicos
app = FastAPI(
    title="API de Inscrição - DevFest SJC 2026",
    description="Sistema minimalista para gerenciamento de participantes",
    version="1.0.0",
    lifespan=lifespan
)

@app.post("/api/inscricoes/", response_model=Inscricao, status_code=status.HTTP_201_CREATED)
def criar_inscricao(dados: InscricaoCreate, session: Session = Depends(get_session)):
    """
    Cria uma nova inscrição no DevFest.
    Recebe 'InscricaoCreate' para validar os dados de entrada.
    Converte para 'Inscricao' (modelo de banco) para salvar no banco.
    """
    # Verifica duplicidade de e-mail (já normalizado para lowercase pelo InscricaoCreate)
    statement = select(Inscricao).where(Inscricao.email == dados.email)
    existente = session.exec(statement).first()
    
    if existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Este e-mail já cadastrado para o evento."
        )
    
    # model_validate cria a instância do modelo de banco a partir dos dados validados
    inscricao = Inscricao.model_validate(dados)
    
    session.add(inscricao)
    session.commit()
    session.refresh(inscricao)
    return inscricao

@app.get("/api/inscricoes/", response_model=list[Inscricao])
def listar_inscricoes(session: Session = Depends(get_session)):
    """
    Retorna a lista de todos os participantes inscritos.
    Utiliza SQLModel para buscar todos os registros da tabela 'Inscricao'.
    """
    return session.exec(select(Inscricao)).all()

# Rota raiz apenas para verificação rápida de saúde da API
@app.get("/health")
def health_check():
    return {"status": "ok", "message": "DevFest SJC 2026 API está ativa!"}

# IMPORTANTE: O mount na raiz ("/") deve ser a ÚLTIMA rota definida.
# Caso contrário, ele capturaria todas as requisições (shadowing), impedindo
# que as rotas de API definidas posteriormente fossem alcançadas.
app.mount("/", StaticFiles(directory="app/static", html=True), name="static")
