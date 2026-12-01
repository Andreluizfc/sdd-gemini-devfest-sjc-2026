<!-- SPECKIT START -->
For additional context about technologies to be used, project structure,
shell commands, and other important information, read the current plan:
[specs/001-devfest-registration/plan.md](specs/001-devfest-registration/plan.md)

**IMPORTANTE**: Este projeto segue rigorosamente a [Constituição do Projeto](.specify/memory/constitution.md).
Todos os planos e implementações devem estar alinhados com seus princípios de simplicidade,
stack fixa e código didático.
<!-- SPECKIT END -->

## Regras para rodar o projeto

- Rode a aplicação e os testes **sempre pelo Docker**: `docker compose up -d` e `docker compose exec app pytest`.
  Nunca rode `pytest` ou `pip install` no Python da máquina (host).
- Se algo falhar no ambiente, **pare e relate o erro**. Nunca troque o banco de dados (PostgreSQL é exigido pela constituição) nem mude a stack para "fazer funcionar".
