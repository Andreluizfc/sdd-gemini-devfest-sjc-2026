Sim, aplique as correções diretamente em specs/001-devfest-registration/tasks.md, mantendo a lista enxuta:

Das suas descobertas:
- G2: na T009, deixe explícito que a trilha é um Enum com Web, Mobile, Cloud e IA.
- U1: na validação de e-mail, use o EmailStr do Pydantic (sem regex própria).
- G1 e C1: troque a T021 por uma validação final manual seguindo o quickstart.md, que inclua cronometrar um cadastro (< 30s) e revisar nomes e comentários (Princípio V).

E mais quatro problemas que encontramos na revisão humana:
- Falta a tarefa e o teste de "buscar inscrição por id" (GET /api/inscricoes/{id}), que está no contrato.
- A normalização do e-mail para minúsculas e a unicidade sem diferenciar maiúsculas são requisito central da US1: mova isso da Fase 6 para a Fase 3 (junto da T009/T010).
- Os testes T007, T008, T012, T015 e T016 estão no mesmo arquivo app/tests/test_api.py, então não podem ter o marcador [P]. Remova o [P] deles.
- A US4 (integração via API) é atendida pelos endpoints + documentação automática em /docs; adicione uma tarefa curta para conferir o /docs.

Renumere as tarefas se necessário e atualize a seção de dependências.
