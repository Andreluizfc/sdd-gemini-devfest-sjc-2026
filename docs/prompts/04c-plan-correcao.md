No arquivo specs/001-devfest-registration/plan.md, a revisão anterior trocou duas decisões que já estavam definidas. Corrija apenas isto, sem mudar mais nada:
- **Language/Version**: Python 3.12 (não "3.11+")
- **Storage**: PostgreSQL 16
- **Testing**: pytest + TestClient do FastAPI, rodando dentro do container app contra o PostgreSQL
