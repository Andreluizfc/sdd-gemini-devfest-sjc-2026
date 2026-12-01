# Tarefas: Inscrição DevFest SJC 2026

**Input**: Documentos de design em `/specs/001-devfest-registration/`
**Pré-requisitos**: plan.md, spec.md, data-model.md, contracts/api-inscricoes.md

## Formato: `[ID] [P?] [Story] Descrição`

- **[P]**: Pode rodar em paralelo (arquivos diferentes, sem dependências)
- **[Story]**: A qual história de usuário esta tarefa pertence (ex: US1, US2, US3)

---

## Fase 1: Setup (Infraestrutura Compartilhada)

**Objetivo**: Inicialização do projeto e estrutura básica.

- [ ] T001 Criar estrutura de pastas do projeto (app/, app/static/, app/tests/)
- [ ] T002 [P] Definir dependências (FastAPI, SQLModel, psycopg2) em requirements.txt
- [ ] T003 [P] Configurar Dockerfile e docker-compose.yml para os serviços app e db

---

## Fase 2: Base da Aplicação (Pré-requisitos Bloqueantes)

**Objetivo**: Infraestrutura principal necessária antes das histórias de usuário.

- [ ] T004 Configurar conexão com o banco de dados PostgreSQL em app/database.py
- [ ] T005 [P] Inicializar aplicação FastAPI e montar diretório de arquivos estáticos em app/main.py
- [ ] T006 [P] Configurar fixtures do pytest e TestClient em app/tests/conftest.py

---

## Fase 3: História de Usuário 1 - Cadastro de Participante (Prioridade: P1) 🎯 MVP

**Objetivo**: Permitir que a organização cadastre novos participantes.

**Teste Independente**: Preencher o formulário de cadastro e verificar se a API retorna sucesso (201).

### Testes para US1 (Obrigatório)

- [ ] T007 [P] [US1] Teste pytest: Criar inscrição com sucesso (POST) em app/tests/test_api.py
- [ ] T008 [P] [US1] Teste pytest: Impedir e-mail duplicado (409 Conflict) em app/tests/test_api.py

### Implementação para US1

- [ ] T009 [US1] Definir modelo SQLModel para a entidade Inscricao em app/models.py
- [ ] T010 [US1] Implementar endpoint POST /api/inscricoes/ em app/main.py
- [ ] T011 [US1] Criar formulário HTML/CSS básico para cadastro em app/static/index.html

---

## Fase 4: História de Usuário 2 - Visualização de Inscritos (Prioridade: P1)

**Objetivo**: Exibir a lista de todas as pessoas inscritas.

**Teste Independente**: Acessar a página principal e ver os dados cadastrados refletidos na tabela.

### Testes para US2 (Obrigatório)

- [ ] T012 [P] [US2] Teste pytest: Listar todas as inscrições (GET) em app/tests/test_api.py

### Implementação para US2

- [ ] T013 [US2] Implementar endpoint GET /api/inscricoes/ em app/main.py
- [ ] T014 [US2] Implementar listagem dinâmica usando Fetch API em app/static/index.html

---

## Fase 5: História de Usuário 3 - Gestão de Inscrição (Prioridade: P2)

**Objetivo**: Permitir a edição e exclusão de inscrições existentes.

**Teste Independente**: Alterar a trilha de um participante e confirmar a mudança; excluir um participante e confirmar sua remoção.

### Testes para US3 (Obrigatório)

- [ ] T015 [P] [US3] Teste pytest: Atualizar inscrição (PUT) em app/tests/test_api.py
- [ ] T016 [P] [US3] Teste pytest: Excluir inscrição (DELETE) em app/tests/test_api.py

### Implementação para US3

- [ ] T017 [US3] Implementar endpoints PUT /{id} e DELETE /{id} em app/main.py
- [ ] T018 [US3] Adicionar botões e lógica de edição/exclusão na interface em app/static/index.html

---

## Fase 6: Polimento e Critérios de Sucesso

**Objetivo**: Melhorias de UX e validações finais.

- [ ] T019 [P] Adicionar validação de e-mail (regex) e normalização (lowercase) em app/models.py
- [ ] T020 [P] Implementar feedback visual (toasts/alertas) para ações de sucesso/erro em app/static/index.html
- [ ] T021 Executar validação final conforme o guia quickstart.md

---

## Dependências e Ordem de Execução

### Dependências de Fase

- **Setup (Fase 1)**: Sem dependências.
- **Base (Fase 2)**: Depende da conclusão do Setup. BLOQUEIA as histórias de usuário.
- **Histórias de Usuário (Fase 3+)**: Dependem da Base. Podem rodar em paralelo se houver capacidade.
- **Polimento (Fase Final)**: Depende da conclusão das histórias de usuário.

### Oportunidades de Paralelismo

- Tarefas marcadas com **[P]** podem ser executadas simultaneamente por desenvolvedores diferentes, pois atuam em arquivos distintos ou contextos independentes.
- Exemplos: T002 e T003 (Setup); T007, T008 e T012 (Testes de histórias diferentes).

---

## Exemplo de Execução Paralela: US1

```bash
# Iniciar modelos e testes de contrato para US1 simultaneamente:
Tarefa: "Teste pytest: Criar inscrição com sucesso (POST) em app/tests/test_api.py"
Tarefa: "Definir modelo SQLModel para a entidade Inscricao em app/models.py"
```

---

## Estratégia de Implementação

### MVP Primeiro (Apenas US1)

1. Concluir Setup e Base.
2. Implementar US1 (Cadastro).
3. **VALIDAR**: Testar o fluxo completo de cadastro.

### Entrega Incremental

1. Base pronta -> Infraestrutura ok.
2. Adicionar US1 -> Cadastro funcional (MVP).
3. Adicionar US2 -> Listagem funcional.
4. Adicionar US3 -> CRUD completo.
