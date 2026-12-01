import pytest
from fastapi import status

def test_criar_inscricao_sucesso(client):
    """
    T007: Testa a criação de uma nova inscrição com dados válidos.
    Deve retornar status 201 Created e os dados do participante.
    """
    payload = {
        "nome": "João Silva",
        "email": "joao.silva@exemplo.com",
        "trilha": "Web"
    }
    
    response = client.post("/api/inscricoes/", json=payload)
    
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["nome"] == payload["nome"]
    assert data["email"] == payload["email"]
    assert data["trilha"] == payload["trilha"]
    assert "id" in data

def test_criar_inscricao_email_duplicado(client):
    """
    T008: Garante que o sistema impede inscrições com o mesmo e-mail.
    Deve retornar status 409 Conflict.
    """
    payload = {
        "nome": "Maria Souza",
        "email": "maria@exemplo.com",
        "trilha": "IA"
    }
    
    # Primeira tentativa: Sucesso
    client.post("/api/inscricoes/", json=payload)
    
    # Segunda tentativa com o mesmo e-mail: Conflito
    response = client.post("/api/inscricoes/", json=payload)
    
    assert response.status_code == status.HTTP_409_CONFLICT
    assert "e-mail já cadastrado" in response.json()["detail"].lower()
