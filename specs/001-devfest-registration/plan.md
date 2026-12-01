# Implementation Plan: Inscrição DevFest SJC 2026

**Branch**: `001-devfest-registration` | **Date**: 2026-12-01 | **Spec**: [specs/001-devfest-registration/spec.md](spec.md)
**Input**: Feature specification from `/specs/001-devfest-registration/spec.md`

## Summary

O sistema permitirá o cadastro e gerenciamento de participantes para o DevFest SJC 2026. A solução consiste em uma API REST robusta desenvolvida com FastAPI e SQLModel, persistindo dados em um banco PostgreSQL. A interface do usuário será uma Single Page Application (SPA) minimalista em Vanilla JS, servida como arquivo estático, garantindo simplicidade e aderência à Constituição do Projeto.

## Technical Context

**Language/Version**: Python 3.12
**Primary Dependencies**: FastAPI, SQLModel, Uvicorn, psycopg2-binary
**Storage**: PostgreSQL 16
**Testing**: pytest + TestClient do FastAPI, rodando dentro do container app contra o PostgreSQL
**Target Platform**: Docker / Linux
**Project Type**: Web service + SPA (Static Files)
**Performance Goals**: Baixa latência para CRUD básico em escala de demonstração (~100 usuários).
**Constraints**: Sem autenticação, stack fixa, máximo de 2 containers, sem etapa de build no frontend.
**Scale/Scope**: Protótipo funcional para demonstração em palestra.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

1. **Simplicidade**: Sim, CRUD direto sem camadas desnecessárias. (PASS)
2. **Poucos serviços**: Sim, apenas `app` (FastAPI + Static) e `db` (Postgres). (PASS)
3. **Stack fixa**: Sim, FastAPI, SQLModel, Postgres, Vanilla JS. (PASS)
4. **Testes no essencial**: Sim, foco no CRUD da API com pytest. (PASS)
5. **Código didático**: Sim, nomenclatura clara e estrutura enxuta. (PASS)

## Project Structure

### Documentation (this feature)

```text
specs/001-devfest-registration/
├── plan.md              # This file
├── research.md          # Research and technical decisions
├── data-model.md        # Entity definitions
├── quickstart.md        # Setup and execution guide
├── contracts/           # API Contract
│   └── api-inscricoes.md
└── checklists/
    └── requirements.md
```

### Source Code (repository root)

```text
app/
├── main.py              # FastAPI app and static mounting
├── models.py            # SQLModel database entities
├── database.py          # DB engine and session management
├── static/
│   └── index.html       # Vanilla JS SPA
└── tests/
    ├── conftest.py      # Test setup (client, db session)
    └── test_api.py      # API integration tests

docker-compose.yml       # Orchestration (app + db)
Dockerfile               # Backend container
requirements.txt         # Python dependencies
```

**Structure Decision**: Single project structure with `app/` directory containing both backend logic and `static/` files for the frontend.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| | | |

## Status: Planned
