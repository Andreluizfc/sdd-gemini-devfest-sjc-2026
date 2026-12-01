from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.database import init_db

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

# Rota raiz apenas para verificação rápida de saúde da API
@app.get("/health")
def health_check():
    return {"status": "ok", "message": "DevFest SJC 2026 API está ativa!"}

# IMPORTANTE: O mount na raiz ("/") deve ser a ÚLTIMA rota definida.
# Caso contrário, ele capturaria todas as requisições (shadowing), impedindo
# que as rotas de API definidas posteriormente fossem alcançadas.
app.mount("/", StaticFiles(directory="app/static", html=True), name="static")
