import pytest
import os
from sqlalchemy import text
from sqlalchemy.engine import create_engine as create_sa_engine
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from app.main import app
from app.database import get_session

# URL para banco de dados de teste usando SQLite (simples e sem dependências externas)
TEST_DB_URL = "sqlite:///./test.db"

# Engine exclusivo para os testes
# check_same_thread=False é necessário para o SQLite com FastAPI
test_engine = create_engine(TEST_DB_URL, connect_args={"check_same_thread": False})

@pytest.fixture(name="session")
def session_fixture():
    """
    Prepara o banco de teste para cada execução.
    Cria as tabelas, fornece a sessão e limpa tudo ao final.
    """
    SQLModel.metadata.create_all(test_engine)
    with Session(test_engine) as session:
        yield session
    # Limpa o banco após o teste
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
