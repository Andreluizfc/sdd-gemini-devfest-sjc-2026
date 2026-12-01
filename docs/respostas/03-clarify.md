# Conversa com o Gemini — Passo 3 (/speckit.clarify)

> O `/speckit.clarify` é **interativo**: o Gemini faz uma pergunta, espera a resposta, atualiza a spec e passa para a próxima.
> Aqui usamos o modo não interativo com `--resume latest` para continuar a mesma conversa a cada resposta.

## Rodada 1 — início

```bash
gemini --yolo -p "$(cat docs/prompts/03-clarify.md)"
```

A especificação do recurso e a Constituição do Projeto foram analisadas. Identifiquei algumas ambiguidades e conflitos que precisam de definição para garantir que a implementação siga os princípios de simplicidade e confiabilidade desejados.

Vou apresentar 5 perguntas, uma por vez, conforme solicitado.

### Pergunta 1: Autenticação da API (FR-009)

A especificação contém uma marcação de `[NEEDS CLARIFICATION]` sobre a necessidade de autenticação básica para a API. No entanto, a **Constituição do Projeto** (seção Restrições) proíbe explicitamente o uso de autenticação, login ou sessões para manter o foco na demonstração de SDD e simplicidade.

**Recomendado:** Opção [A] - Sem autenticação. Esta escolha mantém o projeto estritamente alinhado com a Constituição, reduzindo a complexidade da demo e focando no fluxo principal de dados.

| Opção | Descrição |
|--------|-------------|
| A | Sem autenticação (API aberta como o frontend, seguindo a Constituição) |
| B | Chave de API simples (API Key) fixa no arquivo `.env` |
| Curta | Forneça uma resposta curta diferente (<=5 palavras) |

Você pode responder com a letra da opção (ex: "A"), aceitar a recomendação dizendo "sim" ou "recomendado", ou fornecer sua própria resposta curta.

## Rodada 2 — resposta: `A`

```bash
gemini --yolo --resume latest -p "A"
```

> Nesta rodada a cota gratuita acabou logo depois de o Gemini registrar a resposta. Depois de ativar a cobrança, retomamos com `--resume latest -p "Continue para a próxima pergunta."`

## Rodada 3 — continuação

### Pergunta 2: Estratégia de Persistência de Dados

As suposições atuais da especificação sugerem o uso de memória ou arquivos locais para a demo. No entanto, a **Constituição do Projeto** (Princípio III) estabelece o uso de **PostgreSQL** como banco de dados padrão.

**Recomendado:** Opção [A] - PostgreSQL via Docker. Seguir a Constituição garante que a demo utilize uma stack moderna e robusta, conforme planejado para o projeto, evitando a perda de dados mencionada no problema original (planilha).

| Opção | Descrição |
|--------|-------------|
| A | PostgreSQL (Conforme a Constituição, via Docker Compose) |
| B | SQLite (Arquivo local, simplifica se não quiser usar Docker agora) |
| C | Memória (Dados perdidos ao reiniciar, apenas para testes rápidos) |
| Curta | Forneça uma resposta curta diferente (<=5 palavras) |

Você pode responder com a letra da opção (ex: "A"), aceitar a recomendação ("sim") ou fornecer sua própria resposta curta.

## Rodada 4 — resposta: `A`

### Pergunta 3: Flexibilidade das Trilhas de Interesse (FR-002)

O requisito FR-002 lista quatro trilhas fixas (Web, Mobile, Cloud, IA). Para a implementação, precisamos definir se estas trilhas devem ser "hardcoded" (fixas no código) para máxima simplicidade, ou se devem ser gerenciadas via banco de dados para permitir alterações sem mudar o código.

**Recomendado:** Opção [A] - Lista fixa no código. Alinhado com o princípio de **Simplicidade (YAGNI)** da Constituição. Como é uma demo, adicionar uma entidade de "Trilha" no banco aumenta a complexidade desnecessariamente no momento.

| Opção | Descrição |
|--------|-------------|
| A | Fixas no código (Simplicidade máxima, YAGNI) |
| B | Tabela no Banco de Dados (Permite cadastrar novas trilhas via API/DB) |
| Curta | Forneça uma resposta curta diferente (<=5 words) |

Você pode responder com a letra da opção (ex: "A"), aceitar a recomendação ("sim") ou fornecer sua própria resposta curta.

## Rodada 5 — resposta: `A`

### Pergunta 4: Rigor da Validação de E-mail (FR-003 / Edge Cases)

A especificação menciona a validação da estrutura do e-mail nos Casos de Borda (Edge Cases). Devemos definir se utilizaremos uma validação básica (apenas regex de formato) ou algo mais rigoroso (verificação de domínio real, etc).

**Recomendado:** Opção [A] - Validação básica por Regex. É suficiente para evitar erros de digitação comuns e mantém o código didático e simples, conforme a Constituição.

| Opção | Descrição |
|--------|-------------|
| A | Validação de formato via Regex (Simples e didático) |
| B | Validação rigorosa (Domínios válidos, MX records - Complexidade alta) |
| Curta | Forneça uma resposta curta diferente (<=5 words) |

Você pode responder com a letra da opção (ex: "A"), aceitar a recomendação ("sim") ou fornecer sua própria resposta curta.

## Rodada 6 — resposta personalizada: `Formato básico; unicidade ignorando maiúsculas`

### Pergunta 5: Comportamento da Interface após Ações (UX Flow)

Para fechar as definições de comportamento, precisamos definir como a página web deve reagir após uma ação de sucesso (como cadastrar ou editar). A Constituição recomenda Material Design e Fetch API, mas devemos definir o fluxo de navegação.

**Recomendado:** Opção [A] - Feedback visual (Toast/Snackbar) e atualização da lista sem recarregar a página inteira. Isso utiliza o potencial da Fetch API mencionada na Constituição e oferece uma experiência moderna (SPA-like) sem a complexidade de frameworks.

| Opção | Descrição |
|--------|-------------|
| A | Feedback visual + Update via Fetch (Sem recarregar a página) |
| B | Recarregar a página inteira após cada ação (Simplicidade máxima de fluxos) |
| C | Redirecionar para uma "Página de Sucesso" e depois voltar |
| Curta | Forneça uma resposta curta diferente (<=5 words) |

Você pode responder com a letra da opção (ex: "A"), aceitar a recomendação ("sim") ou fornecer sua própria resposta curta.

## Rodada 7 — resposta: `recomendado`

O processo de clarificação foi concluído com sucesso. Todas as ambiguidades críticas identificadas foram resolvidas e integradas à especificação, garantindo total alinhamento com a **Constituição do Projeto**.

### Resumo da Sessão
- **Perguntas respondidas**: 5 de 5.
- **Arquivo atualizado**: `specs/001-devfest-registration/spec.md`
- **Seções modificadas**: `Clarifications`, `Functional Requirements`, `Edge Cases`, `Success Criteria`, `Assumptions`.

### Mapa de Cobertura da Especificação

| Categoria | Status | Comentário |
|-----------|--------|------------|
| Escopo Funcional | **Clear** | Objetivos e histórias de usuário bem definidos. |
| Domínio e Dados | **Resolved** | Entidades e regras de unicidade de e-mail (case-insensitive) definidas. |
| Interação e UX | **Resolved** | Definido uso de Fetch API e feedback visual sem recarga de página. |
| Qualidade (NFR) | **Resolved** | Estratégia de persistência (PostgreSQL) e performance mínima definidas. |
| Segurança | **Resolved** | Confirmada a ausência de autenticação conforme a Constituição. |
| Casos de Borda | **Resolved** | Validação de campos e tratamento de e-mail inválido clarificados. |
| Integrações | **Clear** | API RESTful definida como requisito de integração. |
| Terminologia | **Clear** | Uso consistente de termos (Inscrição, Trilha). |

**Status Final:** A especificação está robusta e pronta para a fase de planejamento técnico.

**Próximo comando recomendado:**
`/speckit.plan`
