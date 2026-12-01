# Tarefas: Inscrição DevFest SJC 2026

**Input**: Documentos de design em `/specs/001-devfest-registration/`
**Pré-requisitos**: plan.md, spec.md, data-model.md, contracts/api-inscricoes.md

## Formato: `[ID] [P?] [Story] Descrição`

- **[P]**: Pode rodar em paralelo (arquivos diferentes, sem dependências)
- **[Story]**: A qual história de usuário esta tarefa pertence (ex: US1, US2, US3)

---

## Fase 1: Setup (Infraestrutura Compartilhada)

- [X] T001 Criar estrutura de pastas do projeto (app/, app/static/, app/tests/)
- [X] T002 [P] Definir dependências (FastAPI, SQLModel, psycopg2, email-validator) em requirements.txt
- [X] T003 [P] Configurar Dockerfile e docker-compose.yml para os serviços app e db

---

## Fase 2: Base da Aplicação (Pré-requisitos Bloqueantes)

- [X] T004 Configurar conexão com o banco de dados PostgreSQL em app/database.py
- [X] T005 [P] Inicializar aplicação FastAPI e montar diretório de arquivos estáticos em app/main.py
- [X] T006 [P] Configurar fixtures do pytest e TestClient em app/tests/conftest.py

---

## Fase 3: História de Usuário 1 - Cadastro de Participante (Prioridade: P1) 🎯 MVP

- [ ] T007 [US1] Teste pytest: Criar inscrição com sucesso (POST) em app/tests/test_api.py
- [ ] T008 [US1] Teste pytest: Impedir e-mail duplicado (409 Conflict) em app/tests/test_api.py
- [ ] T009 [US1] Definir modelo SQLModel (app/models.py) usando EmailStr, Enum para trilhas (Web, Mobile, Cloud, IA) e normalização de e-mail (lowercase)
- [ ] T010 [US1] Implementar endpoint POST /api/inscricoes/ em app/main.py
- [ ] T011 [US1] Criar formulário HTML/CSS básico para cadastro em app/static/index.html

---

## Fase 4: História de Usuário 2 - Visualização de Inscritos (Prioridade: P1)

- [ ] T012 [US2] Teste pytest: Listar todas as inscrições (GET) em app/tests/test_api.py
- [ ] T013 [US2] Implementar endpoint GET /api/inscricoes/ em app/main.py
- [ ] T014 [US2] Implementar listagem dinâmica usando Fetch API em app/static/index.html

---

## Fase 5: História de Usuário 3 - Gestão de Inscrição (Prioridade: P2)

- [ ] T015 [US3] Teste pytest: Buscar inscrição por ID (GET) em app/tests/test_api.py
- [ ] T016 [US3] Teste pytest: Atualizar inscrição (PUT) em app/tests/test_api.py
- [ ] T017 [US3] Teste pytest: Excluir inscrição (DELETE) em app/tests/test_api.py
- [ ] T018 [US3] Implementar endpoints GET /{id}, PUT /{id} e DELETE /{id} em app/main.py
- [ ] T019 [US3] Adicionar botões e lógica de edição/exclusão na interface em app/static/index.html

---

## Fase 6: Polimento e Critérios de Sucesso

- [ ] T020 [P] Implementar feedback visual (toasts/alertas) para ações de sucesso/erro em app/static/index.html
- [ ] T021 [P] [US4] Validar documentação automática e endpoints no Swagger UI (/docs)
- [ ] T022 Executar validação manual final (quickstart.md): cronometrar cadastro (< 30s) e revisar nomes/comentários (Princípio V)

---

## Dependências e Ordem de Execução

### Dependências de Fase

- **Fases 1 e 2**: Infraestrutura básica necessária para qualquer funcionalidade.
- **Fase 3 (MVP)**: Base para a gestão de dados.
- **Fases 4 e 5**: Podem ser desenvolvidas após a Fase 3.
- **Fase 6**: Validação final de UX e critérios de sucesso.

### Observações de Execução

- **Testes**: Como todos os testes de API estão em `app/tests/test_api.py`, eles devem ser executados de forma sequencial ou atômica para evitar conflitos de estado no banco de dados.
- **Paralelismo [P]**: Pode ser aplicado entre arquivos diferentes (ex: T002 e T003) ou entre frontend e backend após a definição dos contratos de API.
