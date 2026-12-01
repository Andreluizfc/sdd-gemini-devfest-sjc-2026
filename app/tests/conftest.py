import pytest
import os
from sqlalchemy import text
from sqlalchemy.engine import create_engine as create_sa_engine
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from app.main import app
from app.database import get_session

# Define a URL para o banco de dados de teste (separado do banco da demo/dev)
# PostgreSQL permite múltiplos bancos na mesma instância
DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/devfest")
TEST_DB_URL = DB_URL.replace("/devfest", "/devfest_test")

def setup_test_db():
    """
    Garante que o banco de dados de teste exista.
    Conecta no banco 'postgres' padrão para criar o 'devfest_test'.
    """
    admin_url = DB_URL.replace("/devfest", "/postgres")
    # isolation_level="AUTOCOMMIT" é necessário para comandos como CREATE DATABASE
    admin_engine = create_sa_engine(admin_url, isolation_level="AUTOCOMMIT")
    
    with admin_engine.connect() as conn:
        # Verifica se o banco já existe antes de tentar criar
        exists = conn.execute(
            text("SELECT 1 FROM pg_database WHERE datname='devfest_test'")
        ).fetchone()
        if not exists:
            conn.execute(text("CREATE DATABASE devfest_test"))
    admin_engine.dispose()

# Engine exclusivo para os testes
test_engine = create_engine(TEST_DB_URL)

@pytest.fixture(name="session")
def session_fixture():
    """
    Prepara o banco de teste para cada execução.
    Cria as tabelas, fornece a sessão e limpa tudo ao final.
    """
    setup_test_db()
    SQLModel.metadata.create_all(test_engine)
    with Session(test_engine) as session:
        yield session
    # O drop_all aqui só afeta o banco de teste, mantendo o banco real seguro
    SQLModel.metadata.drop_all(test_engine)

@pytest.fixture(name="client")
def client_fixture(session: Session):
    """
    Configura o TestClient injetando a sessão do banco de teste.
    """
    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()
