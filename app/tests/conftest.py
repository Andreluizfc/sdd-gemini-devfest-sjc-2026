import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool
from app.main import app
from app.database import get_session

# Usamos um banco de dados SQLite em memória para testes unitários rápidos e isolados
# O StaticPool garante que a conexão permaneça aberta durante todo o teste
sqlite_url = "sqlite://"
engine = create_engine(
    sqlite_url,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

@pytest.fixture(name="session")
def session_fixture():
    """
    Cria um banco de dados temporário e fornece uma sessão para cada teste.
    Garante que cada teste comece com um estado limpo.
    """
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)

@pytest.fixture(name="client")
def client_fixture(session: Session):
    """
    Configura o TestClient do FastAPI injetando a sessão de banco de dados de teste.
    Sobrescreve a dependência 'get_session' usada nos endpoints.
    """
    def get_session_override():
        return session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()
