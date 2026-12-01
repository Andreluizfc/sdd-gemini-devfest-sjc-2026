/speckit.plan Escreva o plano em português do Brasil. Use a stack definida na constituição, da forma mais simples possível:

- Python 3.12 + FastAPI. Para o banco, use SQLModel (biblioteca do mesmo autor do FastAPI, que junta modelo e validação numa classe só).
- PostgreSQL 16.
- Interface: um único arquivo index.html (com CSS e JavaScript no próprio arquivo ou em no máximo dois arquivos extras), servido pelo FastAPI. Visual com Material Design usando Google Fonts (Roboto) e Material Symbols. Sem build.
- API REST em /api/inscricoes (listar, buscar por id, criar, atualizar, excluir), com a documentação automática do FastAPI em /docs.
- Docker Compose com exatamente 2 serviços: app e db.
- Testes com pytest e o TestClient do FastAPI, rodando dentro do container da aplicação contra o PostgreSQL.

Mantenha a estrutura de pastas mínima (poucos arquivos). Gere o modelo de dados, o contrato da API e um quickstart explicando como rodar.
