import os
from sqlmodel import create_engine, Session, SQLModel

# A URL do banco de dados é obtida das variáveis de ambiente definidas no docker-compose.yml
# O padrão é o banco PostgreSQL rodando no container 'db'
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/devfest")

# O engine é o componente que gerencia a conexão com o banco de dados
engine = create_engine(DATABASE_URL, echo=True)

# Importamos os modelos aqui para que o SQLModel.metadata.create_all(engine)
# reconheça as tabelas que precisam ser criadas.
from app.models import Inscricao 

def init_db():
    """
    Cria as tabelas no banco de dados se elas ainda não existirem.
    Chamado na inicialização da aplicação.
    """
    SQLModel.metadata.create_all(engine)

def get_session():
    """
    Dependency generator para fornecer uma sessão do banco de dados para os endpoints da API.
    Garante que a sessão seja fechada corretamente após o uso.
    """
    with Session(engine) as session:
        yield session
