import os
from sqlmodel import create_engine, Session, SQLModel

# Por padrão, usamos SQLite para simplicidade (Princípio I da Constituição)
# Caso exista uma variável DATABASE_URL, ela será utilizada (ex: em produção/docker)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./devfest.db")

# Configurações específicas para SQLite
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

# O engine é o componente que gerencia a conexão com o banco de dados
engine = create_engine(DATABASE_URL, echo=True, connect_args=connect_args)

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
