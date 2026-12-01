# Implementation Plan: Inscrição DevFest SJC 2026

**Branch**: `001-devfest-registration` | **Date**: 2026-12-01 | **Spec**: [specs/001-devfest-registration/spec.md](spec.md)
**Input**: User request for a registration system using Python 3.12, FastAPI, SQLModel, PostgreSQL 16, and a Vanilla JS frontend with Material Design.

## Summary

Implementação de um sistema de gestão de inscritos (CRUD) para o DevFest SJC 2026. A solução utilizará FastAPI com SQLModel para o backend/persistência e uma Single Page Application (SPA) minimalista em Vanilla JS, servida pelo próprio backend. A infraestrutura será baseada em Docker Compose com dois serviços (app e db).

## Technical Context

**Language/Version**: Python 3.12  
**Primary Dependencies**: FastAPI, SQLModel, Uvicorn, psycopg2-binary  
**Storage**: PostgreSQL 16  
**Testing**: pytest, httpx (TestClient)  
**Target Platform**: Docker / Linux  
**Project Type**: Web Service (Backend + Frontend integrado)  
**Performance Goals**: Baixa latência para operações CRUD (< 100ms)  
**Constraints**: Sem build step para o frontend, arquivo único index.html  
**Scale/Scope**: ~100 inscritos (Demo de palestra)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Status |
|-----------|-------------|--------|
| I. Simplicidade | YAGNI, poucos arquivos, sem abstrações complexas | ✅ Planed |
| II. Poucos serviços | Máximo 2 containers (app + db) | ✅ Planed |
| III. Stack fixa | Python, FastAPI, PostgreSQL, Vanilla JS | ✅ Planed |
| IV. Testes essenciais | Testes de lógica/CRUD com pytest | ✅ Planed |
| V. Código didático | Nomes claros, documentação no README | ✅ Planed |

## Project Structure

```text
.
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── app/
│   ├── main.py          # Entry point e rotas FastAPI
│   ├── database.py      # Configuração SQLModel/Engine
│   ├── models.py        # Modelos de dados (SQLModel)
│   ├── static/          # Arquivos estáticos (CSS/JS se separados)
│   └── templates/
│       └── index.html   # Frontend único
├── tests/
│   ├── conftest.py      # Fixtures do pytest
│   └── test_api.py      # Testes do CRUD
└── specs/001-devfest-registration/
    ├── plan.md
    ├── research.md
    ├── data-model.md
    └── quickstart.md
```

**Structure Decision**: Estrutura de projeto único ("Single project") minimalista, conforme solicitado pelo usuário e pela Constituição, mantendo todos os componentes do app sob a pasta `app/`.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
