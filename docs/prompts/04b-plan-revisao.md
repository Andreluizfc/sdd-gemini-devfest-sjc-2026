/speckit.plan Revise o plano da feature 001-devfest-registration (specs/001-devfest-registration/) com estes ajustes, sem mudar o resto:

1. Frontend: use somente app/static/index.html servido com StaticFiles do FastAPI. Remova Jinja2 e a pasta templates/ do plano.
2. Espera pelo banco: em vez de script wait-for-it, use healthcheck com pg_isready no serviço db e depends_on com condition: service_healthy no serviço app.
3. Contrato da API: e-mail duplicado deve retornar 409 Conflict tanto no POST quanto no PUT. Dados inválidos retornam 422 (padrão do FastAPI).
4. No plan.md, corrija "Planed" para "Planned" e deixe a tabela Complexity Tracking vazia (sem os exemplos do modelo), pois não há violações.
5. Mantenha research.md e quickstart.md coerentes com essas mudanças.
