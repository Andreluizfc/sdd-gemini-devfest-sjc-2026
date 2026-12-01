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
    assert "e-mail já está cadastrado" in response.json()["detail"].lower()

def test_criar_inscricao_email_maiusculas_duplicado(client):
    """
    Correção: Garante que e-mails com maiúsculas/minúsculas são tratados como iguais.
    """
    # Cadastro inicial com maiúsculas
    client.post("/api/inscricoes/", json={
        "nome": "Ana",
        "email": "Ana@Exemplo.com",
        "trilha": "Web"
    })
    
    # Tentativa com minúsculas: Deve retornar 409
    response = client.post("/api/inscricoes/", json={
        "nome": "ana",
        "email": "ana@exemplo.com",
        "trilha": "Web"
    })
    
    assert response.status_code == status.HTTP_409_CONFLICT

def test_criar_inscricao_email_invalido(client):
    """
    Correção: Garante que e-mail inválido retorna 422 Unprocessable Entity.
    """
    payload = {
        "nome": "Invalido",
        "email": "nao-e-email",
        "trilha": "Web"
    }
    response = client.post("/api/inscricoes/", json=payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

def test_criar_inscricao_trilha_invalida(client):
    """
    Correção: Garante que trilha inexistente retorna 422 Unprocessable Entity.
    """
    payload = {
        "nome": "Invalido",
        "email": "valido@email.com",
        "trilha": "Games"
    }
    response = client.post("/api/inscricoes/", json=payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

def test_listar_inscricoes(client):
    """
    T012: Testa a listagem de todas as inscrições.
    Deve retornar uma lista (pode estar vazia ou conter as inscrições criadas).
    """
    # Garante que temos pelo menos um dado para listar
    client.post("/api/inscricoes/", json={
        "nome": "Lista Teste",
        "email": "lista@teste.com",
        "trilha": "Web"
    })
    
    response = client.get("/api/inscricoes/")
    
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) >= 1
    # Verifica se o item criado está na lista
    emails = [item["email"] for item in data]
    assert "lista@teste.com" in emails

def test_buscar_inscricao_por_id(client):
    """
    T015: Testa a busca de uma inscrição específica pelo ID.
    """
    # Cria uma inscrição para buscar
    response_post = client.post("/api/inscricoes/", json={
        "nome": "Busca ID",
        "email": "buscaid@teste.com",
        "trilha": "IA"
    })
    id_inscricao = response_post.json()["id"]

    # Busca pelo ID
    response = client.get(f"/api/inscricoes/{id_inscricao}")
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["email"] == "buscaid@teste.com"

def test_buscar_inscricao_id_inexistente(client):
    """
    T015 extra: Garante 404 para ID que não existe.
    """
    response = client.get("/api/inscricoes/9999")
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_atualizar_inscricao(client):
    """
    T016: Testa a atualização de dados de uma inscrição existente.
    """
    # Cria uma inscrição
    response_post = client.post("/api/inscricoes/", json={
        "nome": "Original",
        "email": "original@teste.com",
        "trilha": "Web"
    })
    id_inscricao = response_post.json()["id"]

    # Atualiza
    payload_update = {
        "nome": "Atualizado",
        "email": "atualizado@teste.com",
        "trilha": "Mobile"
    }
    response = client.put(f"/api/inscricoes/{id_inscricao}", json=payload_update)
    assert response.status_code == status.HTTP_200_OK
    assert response.json()["nome"] == "Atualizado"
    assert response.json()["email"] == "atualizado@teste.com"

def test_excluir_inscricao(client):
    """
    T017: Testa a exclusão de uma inscrição.
    """
    # Cria uma inscrição
    response_post = client.post("/api/inscricoes/", json={
        "nome": "Para Deletar",
        "email": "deletar@teste.com",
        "trilha": "Cloud"
    })
    id_inscricao = response_post.json()["id"]

    # Exclui
    response = client.delete(f"/api/inscricoes/{id_inscricao}")
    assert response.status_code == status.HTTP_204_NO_CONTENT

    # Verifica se foi excluído mesmo
    response_get = client.get(f"/api/inscricoes/{id_inscricao}")
    assert response_get.status_code == status.HTTP_404_NOT_FOUND
