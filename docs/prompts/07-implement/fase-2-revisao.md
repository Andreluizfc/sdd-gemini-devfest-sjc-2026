Revisão humana da Fase 2. Corrija estes 3 problemas, sem começar a Fase 3:

1. .dockerignore exclui requirements.txt, mas o Dockerfile faz `COPY requirements.txt .` — o build vai falhar. Tire requirements.txt do .dockerignore.
2. app/tests/conftest.py usa SQLite em memória, mas o plano diz que os testes rodam contra o PostgreSQL (e a unicidade de e-mail precisa se comportar como no banco real). Use o mesmo engine do app/database.py (PostgreSQL do docker compose), criando as tabelas antes de cada teste e apagando depois, para cada teste começar limpo.
3. Em app/main.py, o `app.mount("/", StaticFiles(...))` montado na raiz captura TODAS as rotas registradas depois dele, então os endpoints /api/inscricoes das próximas fases nunca seriam alcançados. Deixe o mount sempre como a última linha do arquivo, com um comentário explicando por quê.

---

Segunda rodada (após ler o diff):

4. Agora os testes usam o mesmo banco `devfest` da aplicação e fazem drop_all no final: rodar `pytest` apagaria as inscrições reais (por exemplo, no meio da demo). Faça os testes usarem um banco separado `devfest_test` no mesmo PostgreSQL: no conftest.py, crie o banco se ele não existir (conectando no banco `postgres` com AUTOCOMMIT) e use um engine próprio apontando para `devfest_test`. Mantenha simples e comentado.
