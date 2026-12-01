# Feature Specification: Inscrição DevFest SJC 2026

**Feature Branch**: `001-devfest-registration`  
**Created**: 2026-12-01  
**Status**: Draft  
**Input**: User description: "Quero um sistema de inscrição para o DevFest São José dos Campos 2026. Escreva a especificação em português do Brasil. Quem usa: a organização do evento, que precisa cadastrar e acompanhar as pessoas inscritas. Não existe login: qualquer pessoa com acesso à página consegue usar. O que precisa fazer: - Cadastrar uma inscrição com nome completo, e-mail e a trilha de interesse da pessoa. As trilhas são: Web, Mobile, Cloud e IA. - Ver a lista de todas as inscrições. - Editar uma inscrição (por exemplo, corrigir o nome ou trocar a trilha). - Excluir uma inscrição. Tudo isso deve estar disponível de duas formas: por uma página web simples e por uma API, para que outros sistemas possam integrar no futuro. Por que: hoje as inscrições são controladas numa planilha compartilhada, e já aconteceu de perder dados e de ter pessoas inscritas duas vezes. Mantenha o escopo pequeno: é uma demo para uma palestra. Se algo estiver ambíguo, marque com [NEEDS CLARIFICATION] em vez de supor; vamos resolver no /speckit.clarify."

## User Scenarios & Testing *(mandatory)*

## Clarifications

### Session 2026-12-01
- Q: Autenticação da API (FR-009) → A: Sem autenticação (API aberta como o frontend, seguindo a Constituição)
- Q: Estratégia de Persistência de Dados → A: PostgreSQL (Conforme a Constituição, via Docker Compose)
- Q: Flexibilidade das Trilhas de Interesse (FR-002) → A: Fixas no código (Simplicidade máxima, YAGNI)
- Q: Rigor da Validação de E-mail (FR-003) → A: Formato básico (Regex); unicidade ignorando maiúsculas
- Q: Comportamento da Interface após Ações (UX Flow) → A: Feedback visual + Update via Fetch (Sem recarregar a página)

### User Story 1 - Cadastro de Participante (Priority: P1)

Como membro da organização, quero cadastrar um novo participante informando seu nome, e-mail e trilha de interesse, para que ele esteja oficialmente inscrito no evento.

**Why this priority**: É a funcionalidade principal do sistema. Sem o cadastro, não há dados para gerenciar.

**Independent Test**: Pode ser testado preenchendo o formulário de cadastro e verificando se a nova inscrição aparece na listagem.

**Acceptance Scenarios**:

1. **Given** que estou na página de inscrição, **When** preencho o nome "João Silva", o e-mail "joao@exemplo.com" e seleciono a trilha "Web", **Then** o sistema deve confirmar o sucesso da inscrição.
2. **Given** que já existe uma inscrição com o e-mail "joao@exemplo.com", **When** tento cadastrar outra pessoa com o mesmo e-mail, **Then** o sistema deve impedir a duplicidade e exibir um erro amigável.

---

### User Story 2 - Visualização de Inscritos (Priority: P1)

Como membro da organização, quero ver a lista de todas as pessoas inscritas para acompanhar o total de participantes e a distribuição por trilhas.

**Why this priority**: Essencial para a gestão do evento e substituição da planilha atual.

**Independent Test**: Pode ser testado acessando a página principal/lista e verificando se os dados cadastrados anteriormente são exibidos corretamente.

**Acceptance Scenarios**:

1. **Given** que existem participantes cadastrados, **When** acesso a lista de inscrições, **Then** devo ver uma tabela ou lista com nome, e-mail e trilha de cada um.

---

### User Story 3 - Gestão de Inscrição (Editar/Excluir) (Priority: P2)

Como membro da organização, quero poder corrigir informações de uma inscrição ou remover uma inscrição desistente, para manter os dados atualizados e precisos.

**Why this priority**: Importante para manter a qualidade dos dados, mas secundário ao cadastro inicial e visualização.

**Independent Test**: Pode ser testado alterando a trilha de um participante existente e verificando a mudança na lista, ou excluindo um participante e confirmando sua remoção.

**Acceptance Scenarios**:

1. **Given** uma inscrição existente para "Maria Souza", **When** altero o nome para "Maria Oliveira" e salvo, **Then** o sistema deve refletir o novo nome na listagem.
2. **Given** uma inscrição existente, **When** seleciono a opção de excluir, **Then** o registro deve ser removido permanentemente do sistema.

---

### User Story 4 - Integração via API (Priority: P3)

Como desenvolvedor ou sistema externo, quero realizar as mesmas operações de gestão de inscritos via API, para permitir automações futuras.

**Why this priority**: Requisito de longo prazo para integração, conforme solicitado pelo usuário.

**Independent Test**: Pode ser testado via ferramentas de requisição HTTP (como curl ou Postman) simulando as operações de CRUD.

**Acceptance Scenarios**:

1. **Given** a URL da API, **When** envio uma requisição GET para o endpoint de inscrições, **Then** devo receber a lista de inscritos em formato estruturado (ex: JSON).

### Edge Cases

- O que acontece se o nome ou e-mail for enviado em branco? O sistema deve validar campos obrigatórios.
- Como o sistema se comporta se duas pessoas tentarem editar o mesmo registro simultaneamente? (Para demo, a última alteração salva deve prevalecer).
- E se o formato do e-mail for inválido? O sistema deve validar a estrutura básica via Regex e garantir que a comparação de unicidade ignore maiúsculas/minúsculas.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: O sistema DEVE permitir o cadastro de inscrições com: Nome Completo, E-mail e Trilha de Interesse.
- **FR-002**: As Trilhas de Interesse DEVEM ser limitadas a: Web, Mobile, Cloud e IA. Estas opções serão mantidas fixas no código para simplificar a implementação (YAGNI).
- **FR-003**: O sistema DEVE validar que o e-mail fornecido é único para evitar duplicatas.
- **FR-004**: O sistema DEVE permitir a listagem de todas as inscrições cadastradas.
- **FR-005**: O sistema DEVE permitir a edição de todos os campos de uma inscrição existente.
- **FR-006**: O sistema DEVE permitir a exclusão de uma inscrição.
- **FR-007**: Todas as funcionalidades (CRUD) DEVEM estar disponíveis via interface Web.
- **FR-008**: Todas as funcionalidades (CRUD) DEVEM estar disponíveis via API RESTful.
- **FR-009**: O sistema NÃO DEVE implementar mecanismos de autenticação para a API ou interface Web, mantendo o acesso público conforme a Constituição do Projeto.

### Key Entities *(include if feature involves data)*

- **Inscrição**: Representa o registro de um participante no evento. Possui os atributos: Nome, E-mail e Trilha.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Um membro da organização consegue realizar uma inscrição completa em menos de 30 segundos.
- **SC-002**: A lista de inscritos reflete novas inscrições ou alterações sem necessidade de recarregar a página inteira, utilizando Fetch API.
- **SC-003**: O sistema fornece feedback visual (mensagens de sucesso/erro) imediato após cada ação de CRUD.
- **SC-004**: A API responde a requisições de listagem e criação de forma consistente para integração.
- **SC-005**: O sistema impede 100% das tentativas de cadastro com e-mails duplicados (case-insensitive).

## Assumptions

- O sistema será utilizado prioritariamente em desktops pela organização durante a demo.
- O volume de dados será pequeno (escala de demonstração, ~100 inscrições).
- A persistência de dados será feita em banco de dados PostgreSQL via Docker Compose, garantindo a integridade dos dados conforme exigido pela Constituição do Projeto.
- "Qualquer pessoa com acesso à página consegue usar" significa que não há controles de permissão por usuário (RBAC) nesta fase.
