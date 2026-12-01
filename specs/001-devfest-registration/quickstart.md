# Quickstart: Inscrição DevFest SJC 2026

Este guia explica como subir o projeto localmente usando Docker Compose.

## Pré-requisitos

- Docker e Docker Compose instalados.

## Como Rodar

1. **Subir os containers**:
   No diretório raiz do projeto, execute:
   ```bash
   docker compose up --build
   ```

2. **Acessar a Aplicação**:
   - Interface Web: [http://localhost:8000](http://localhost:8000)
   - Documentação da API (Swagger): [http://localhost:8000/docs](http://localhost:8000/docs)

3. **Rodar os Testes**:
   Com os containers rodando, execute:
   ```bash
   docker compose exec app pytest
   ```

## Estrutura do Banco de Dados

O banco de dados PostgreSQL é configurado automaticamente via Docker Compose. O serviço da aplicação aguarda o banco estar pronto através de um `healthcheck` (`pg_isready`) antes de iniciar. As tabelas são criadas pelo SQLModel automaticamente no startup.
