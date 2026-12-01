# Tutorial: Spec-Driven Development com Spec Kit + Gemini CLI

> Um guia para iniciantes, construído **um passo de cada vez**.
> Cada seção abaixo corresponde a um Pull Request deste repositório.

## Sumário

- [Antes de começar: o que é SDD?](#antes-de-começar-o-que-é-sdd)
- [Passo 0 — Preparando o ambiente](#passo-0--preparando-o-ambiente)
- [Passo 1 — A Constituição](#passo-1--a-constituição)
- [Passo 2 — A Especificação](#passo-2--a-especificação)
- [Passo 3 — Tirando as dúvidas (Clarify)](#passo-3--tirando-as-dúvidas-clarify)
- [Passo 4 — O Plano técnico](#passo-4--o-plano-técnico)
- [Passo 5 — As Tarefas](#passo-5--as-tarefas)
- [Passo 6 — A Análise de consistência](#passo-6--a-análise-de-consistência)
- [Passo 7 — A Implementação](#passo-7--a-implementação)
- [Passo 8 — Rodar do zero e validar](#passo-8--rodar-do-zero-e-validar)
- [Conclusão: o que aprendemos](#conclusão-o-que-aprendemos)

---

## Antes de começar: o que é SDD?

### O problema do "vibe coding"

"Vibe coding" é quando a gente abre um chat com a IA e vai pedindo:
*"faz um sistema de inscrição"*, *"agora coloca um botão"*, *"não, assim não, muda isso"*...

Funciona para protótipos. Mas, conforme o projeto cresce:

- a IA **esquece** decisões que tomou antes;
- cada pedido gera código que **contradiz** o anterior;
- ninguém sabe **por que** o código está daquele jeito;
- é difícil **revisar** ou **testar**, porque não existe uma definição do que é "certo".

### A ideia do Spec-Driven Development

No SDD, a **especificação vem antes do código**. Ela é um documento em texto
simples (Markdown) que diz **o que** o sistema deve fazer e **por quê**.
A IA usa esse documento como guia para planejar e implementar.

```
  Constituição  →  Especificação  →  Plano  →  Tarefas  →  Código
  (princípios)     (o quê/por quê)   (como)    (passos)    (implementação)
```

Cada seta é um comando do Spec Kit. A cada etapa você **lê, revisa e ajusta**
o que a IA gerou antes de seguir em frente. É você quem dirige; a IA executa.

### As ferramentas

| Ferramenta | Para que serve |
|---|---|
| **Spec Kit** (`specify`) | Kit open source do GitHub. Cria a estrutura de pastas, os modelos (templates) e os comandos `/speckit.*` |
| **Gemini CLI** (`gemini`) | O agente de IA do Google que roda no terminal. É ele quem executa os comandos `/speckit.*` |

O Spec Kit funciona com vários agentes (Gemini, Claude, Copilot...). Aqui usamos o **Gemini**.

### O que vamos construir

Um **sistema de inscrição para o DevFest**, o mais simples possível:

- uma API com um CRUD básico (criar, listar, editar e excluir inscrições);
- uma página web para usar essa API;
- um banco de dados;
- tudo rodando com Docker.

O sistema em si é simples de propósito: **o foco é aprender o fluxo do Spec Kit**.

---

## Passo 0 — Preparando o ambiente

> **Objetivo:** instalar as ferramentas e preparar a pasta do projeto.
> **PR:** Passo 0 — Setup

### 0.1 Instalar o Spec Kit

O Spec Kit é instalado com o [`uv`](https://docs.astral.sh/uv/), um gerenciador de pacotes Python:

```bash
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
```

Confira se deu certo:

```bash
specify version
```

### 0.2 Instalar o Gemini CLI

```bash
npm install -g @google/gemini-cli
gemini --version
```

### 0.3 Configurar a chave do Gemini

1. Acesse o [Google AI Studio](https://aistudio.google.com/apikey) e clique em **Create API key**.
2. Coloque a chave numa variável de ambiente (troque `SUA_CHAVE`):

```bash
echo 'export GEMINI_API_KEY="SUA_CHAVE"' >> ~/.zshrc
source ~/.zshrc
```

3. Teste:

```bash
gemini -p "responda apenas: ok"
```

> 💡 A chave tem um plano gratuito com limite de uso, suficiente para este tutorial.

> ⚠️ **Por que chave de API e não "Login with Google"?** Desde junho de 2026 o Google não
> aceita mais o login com conta pessoal no Gemini CLI (o erro diz *"This client is no longer
> supported for Gemini Code Assist for individuals"*). Para contas pessoais, o caminho é a
> chave do AI Studio. Se o `gemini` continuar tentando o login antigo, rode `gemini`, digite
> `/auth` e escolha **Use Gemini API Key**.

### 0.3.1 Escolhendo o modelo

No plano gratuito, alguns modelos podem responder com erro `503` (alta demanda) ou `429`
(cota esgotada). Por isso, este projeto fixa o modelo no arquivo `.gemini/settings.json`:

```json
{
  "model": { "name": "gemini-3-flash-preview" }
}
```

Para testar outro modelo sem mudar o arquivo, use `-m`: `gemini -m gemini-3.5-flash -p "oi"`.

### 0.4 Iniciar o projeto com `specify init`

Dentro da pasta do projeto:

```bash
specify init --here --integration gemini --script sh
```

O que cada opção significa:

| Opção | Significado |
|---|---|
| `--here` | Usa a pasta atual (em vez de criar uma nova) |
| `--integration gemini` | Prepara os comandos para o Gemini CLI |
| `--script sh` | Usa scripts de shell (Mac/Linux). No Windows, use `ps` |

> ⚠️ Em versões antigas do Spec Kit a opção era `--ai gemini`. Ela ainda funciona, mas está sendo substituída por `--integration`.

### 0.5 O que o `specify init` criou

```
.
├── GEMINI.md                    ← instruções que o Gemini lê sempre que abre o projeto
├── .gemini/
│   └── commands/                ← os comandos /speckit.* (um arquivo .toml para cada)
│       ├── speckit.constitution.toml
│       ├── speckit.specify.toml
│       ├── speckit.clarify.toml
│       ├── speckit.plan.toml
│       ├── speckit.tasks.toml
│       ├── speckit.analyze.toml
│       ├── speckit.implement.toml
│       ├── speckit.checklist.toml
│       └── speckit.taskstoissues.toml
└── .specify/
    ├── memory/
    │   └── constitution.md      ← a "constituição" do projeto (ainda vazia)
    ├── templates/               ← modelos de spec, plano, tarefas e checklist
    ├── scripts/bash/            ← scripts que os comandos usam (criar pasta da feature etc.)
    └── workflows/               ← definição do fluxo completo
```

**Entenda as três peças principais:**

- **`.gemini/commands/*.toml`**: cada arquivo é um *comando personalizado* do Gemini CLI.
  Quando você digita `/speckit.plan` dentro do Gemini, ele lê `speckit.plan.toml` e segue
  as instruções que estão lá. Ou seja: **os comandos são só prompts muito bem escritos**.
  Pode abrir e ler!
- **`.specify/templates/`**: os modelos que a IA preenche. Por exemplo, `spec-template.md`
  define as seções que toda especificação deve ter.
- **`.specify/memory/constitution.md`**: por enquanto é só um modelo com campos como
  `[PRINCIPLE_1_NAME]`. No próximo passo, o Gemini vai preencher.

### 0.6 Como rodar um comando do Spec Kit

Há duas formas:

**Modo interativo** (o mais comum):

```bash
gemini
```

E dentro do Gemini, digite o comando:

```
/speckit.constitution <seu texto aqui>
```

**Modo não interativo** (bom para scripts e para este tutorial):

```bash
gemini --yolo -p "/speckit.constitution <seu texto aqui>"
```

- `-p` manda o prompt e sai quando termina.
- `--yolo` aprova automaticamente as ações (criar arquivos, rodar scripts).
  Use só em projetos que você controla e **sempre revise o resultado com `git diff`**.

Neste repositório, todos os prompts usados estão salvos em [`docs/prompts/`](prompts/),
para você conseguir reproduzir exatamente o que foi feito.

✅ **Fim do Passo 0.** O projeto está pronto. Ainda não existe nenhuma linha de código do sistema.

---

## Passo 1 — A Constituição

> **Comando:** `/speckit.constitution`
> **Objetivo:** escrever as regras que valem para o projeto inteiro.
> **Arquivos criados/alterados:** `.specify/memory/constitution.md`, `GEMINI.md`
> **PR:** Passo 1 — Constituição

### 1.1 O que é a constituição?

Assim como a constituição de um país, a do projeto define as **regras que ninguém pode
quebrar**. Ela responde perguntas como:

- Qual tecnologia vamos usar (e qual é proibida)?
- O que é mais importante: simplicidade, desempenho, segurança?
- Qual o mínimo de testes aceitável?
- O que está fora do escopo?

**Por que isso importa para a IA?** Sem regras, a IA "inventa": pode decidir usar React num
dia e Vue no outro, criar 5 microsserviços para um CRUD, ou pular os testes. Com a
constituição, **todos os próximos comandos** (`/speckit.plan`, `/speckit.tasks`,
`/speckit.implement`) leem esse arquivo e precisam respeitá-lo. O `/speckit.plan`, por
exemplo, tem uma seção chamada **"Constitution Check"** onde ele confere se o plano obedece
cada princípio.

> 💡 A constituição é escrita **uma vez por projeto**, não uma vez por funcionalidade.

### 1.2 O que escrever no prompt

Um bom prompt de constituição diz:

1. **O contexto** — que projeto é este e para quem.
2. **Os princípios** — de 3 a 7 regras curtas, de preferência numeradas.
3. **As restrições** — o que é proibido ou está fora do escopo.
4. **A governança** — como a constituição pode ser alterada.

O prompt que usamos está em [`docs/prompts/01-constitution.md`](prompts/01-constitution.md).
Os pontos principais:

| Princípio | Por que escolhemos |
|---|---|
| Simplicidade acima de tudo | O público é iniciante: o código precisa caber na cabeça |
| Poucos serviços (máx. 2 containers) | Só a aplicação e o banco. Nada de Nginx, Redis, filas... |
| Stack fixa (FastAPI + PostgreSQL + HTML/JS puro) | Evita que a IA escolha uma stack diferente a cada etapa |
| Testes no essencial (pytest no CRUD) | O mínimo para provar que a API funciona |
| Código didático | Comentários e README pensados para quem está aprendendo |

> 🤔 **Por que não usar Nginx?** Em produção é comum ter um servidor web (Nginx) ou um
> balanceador de carga na frente da aplicação, cuidando de HTTPS, cache e de servir arquivos
> estáticos. Para uma demo local, o próprio FastAPI consegue servir a página HTML — então
> um container a menos para explicar.

### 1.3 Rodando o comando

```bash
gemini --yolo -p "$(cat docs/prompts/01-constitution.md)"
```

Ou, no modo interativo, abra `gemini` e cole o conteúdo do arquivo (que já começa com
`/speckit.constitution`).

O comando levou cerca de **2 minutos e meio**. A resposta completa do Gemini está em
[`docs/respostas/01-constitution.md`](respostas/01-constitution.md).

### 1.4 O que o Gemini fez

1. Leu o modelo `.specify/memory/constitution.md` e encontrou os campos vazios
   (`[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`, ...).
2. Preencheu cada campo com base no nosso prompt.
3. Deu uma **versão** à constituição: `1.0.0` (ela segue versionamento semântico — mudanças
   futuras viram 1.1.0, 2.0.0...).
4. Conferiu se os templates de plano, spec e tarefas continuam coerentes com os princípios.
5. Escreveu um **Sync Impact Report** — um comentário no topo do arquivo dizendo o que mudou.
6. Atualizou o `GEMINI.md` para lembrar a IA de sempre seguir a constituição.

Trecho do resultado ([arquivo completo](../.specify/memory/constitution.md)):

```markdown
### II. Poucos serviços
O sistema deve ser auto-contido e fácil de subir localmente. Utilizaremos no máximo
2 containers Docker: um para a aplicação (backend + frontend) e outro para o banco de
dados. Toda a infraestrutura deve ser iniciada com um único comando `docker compose up`.
```

### 1.5 Revise antes de seguir!

Este é o hábito mais importante do SDD: **ler o que a IA gerou**. Pergunte-se:

- [ ] Os princípios estão do jeito que eu quero?
- [ ] Ficou alguma regra que eu não pedi? (Ex.: a IA adicionou uma seção "Padrões de
      Interface" pedindo Fetch API — faz sentido, então mantivemos.)
- [ ] Falta alguma restrição importante?

Se algo estiver errado, **não edite o código depois — corrija a constituição agora**. Você
pode editar o arquivo à mão ou rodar `/speckit.constitution` de novo pedindo a alteração.

✅ **Fim do Passo 1.** Temos as regras do jogo. Ainda não existe nenhuma linha de código.

---

## Passo 2 — A Especificação

> **Comando:** `/speckit.specify`
> **Objetivo:** descrever **o que** o sistema faz e **por quê** — sem falar de tecnologia.
> **Arquivos criados:** `specs/001-devfest-registration/spec.md`, `.../checklists/requirements.md`, `.specify/feature.json`
> **PR:** Passo 2 — Especificação

### 2.1 O que é a especificação?

A especificação (ou *spec*) é o documento central do SDD. Ela descreve a funcionalidade
do ponto de vista de **quem usa**, não de quem programa.

| A spec fala de... | A spec NÃO fala de... |
|---|---|
| Quem usa o sistema | Qual linguagem ou framework |
| O que a pessoa precisa fazer | Tabelas do banco de dados |
| Por que isso é importante | Endpoints, rotas, JSON |
| Como saber se ficou pronto | Bibliotecas |

> 💡 A regra de ouro: **uma pessoa da organização do evento, que não programa, deve
> conseguir ler a spec e dizer "é isso mesmo que eu quero"**.

A tecnologia vem só no próximo grande passo, o **plano**.

### 2.2 O que escrever no prompt

Um bom prompt de `/speckit.specify` responde:

1. **Quem** vai usar? → a organização do evento
2. **O que** precisa fazer? → cadastrar, listar, editar e excluir inscrições
3. **Por quê?** → a planilha atual perde dados e permite inscrições duplicadas
4. **Limites** → escopo pequeno, é uma demo

Repare que o **"por quê"** é importante: foi ele que fez o Gemini criar sozinho a regra de
*e-mail único* (FR-003), porque citamos que "pessoas se inscreveram duas vezes".

Também pedimos: *"Se algo estiver ambíguo, marque com `[NEEDS CLARIFICATION]` em vez de
supor"*. Isso evita que a IA invente respostas para perguntas que só você pode responder.

O prompt completo está em [`docs/prompts/02-specify.md`](prompts/02-specify.md).

### 2.3 Rodando o comando

```bash
gemini --yolo -p "$(cat docs/prompts/02-specify.md)"
```

Levou cerca de **40 segundos**. Resposta completa:
[`docs/respostas/02-specify.md`](respostas/02-specify.md).

### 2.4 O que o Gemini fez

1. **Deu um nome curto** para a funcionalidade: `devfest-registration`.
2. **Criou a pasta** `specs/001-devfest-registration/` — o `001` é sequencial; a próxima
   funcionalidade do projeto seria `002-...`.
3. **Preencheu o modelo** `.specify/templates/spec-template.md`, gerando o `spec.md`.
4. **Gravou** `.specify/feature.json`, que diz aos próximos comandos qual é a funcionalidade
   ativa.
5. **Criou um checklist de qualidade** (`checklists/requirements.md`) e conferiu a própria
   spec contra ele.
6. **Fez uma pergunta**, porque encontrou uma ambiguidade (veja 2.6).

### 2.5 Anatomia do `spec.md`

Abra [`specs/001-devfest-registration/spec.md`](../specs/001-devfest-registration/spec.md).
Ele tem 4 partes:

**① Histórias de usuário, com prioridade**

```markdown
### User Story 1 - Cadastro de Participante (Priority: P1)
Como membro da organização, quero cadastrar um novo participante informando
seu nome, e-mail e trilha de interesse, para que ele esteja oficialmente inscrito.
```

Cada história tem uma **prioridade** (P1 é a mais importante) e um **teste independente**:
dá para entregar e testar só a P1, sem as outras. Isso permite construir o sistema em
fatias.

**② Cenários de aceite (Dado / Quando / Então)**

```markdown
**Given** que já existe uma inscrição com o e-mail "joao@exemplo.com",
**When** tento cadastrar outra pessoa com o mesmo e-mail,
**Then** o sistema deve impedir a duplicidade e exibir um erro amigável.
```

Esse formato (*Given/When/Then*) vira teste automatizado quase de graça mais tarde.

**③ Requisitos funcionais (FR-001, FR-002...)**

```markdown
- **FR-002**: As Trilhas de Interesse DEVEM ser limitadas a: Web, Mobile, Cloud e IA.
- **FR-003**: O sistema DEVE validar que o e-mail fornecido é único para evitar duplicatas.
```

Cada requisito tem um **código**. Mais à frente, cada tarefa de implementação vai
referenciar esses códigos — assim dá para rastrear *por que* cada linha de código existe.

**④ Critérios de sucesso e suposições**

```markdown
- **SC-004**: O sistema impede 100% das tentativas de cadastro com e-mails duplicados.
```

São metas **mensuráveis**. E a seção *Assumptions* lista o que a IA supôs — **leia com
atenção**, porque é ali que costumam aparecer surpresas.

### 2.6 Revise antes de seguir!

Lendo a spec, encontramos três pontos de atenção:

1. **`[NEEDS CLARIFICATION]` no FR-009** — o Gemini perguntou se a API deveria ter alguma
   autenticação (chave de API), mesmo com a página aberta. Boa pergunta! Vamos responder no
   próximo passo.
2. **Uma suposição errada** — em *Assumptions* ele escreveu que "não há necessidade de
   banco de dados (pode ser arquivo local ou memória)". Mas a nossa **constituição** manda
   usar PostgreSQL. Isso também será corrigido no próximo passo.
3. **Itens que não pedimos, mas fazem sentido** — validação de e-mail, campos obrigatórios
   e "a última edição vence" em edições simultâneas. Mantivemos.

> ⚠️ Repare que **não editamos nada à mão**. Em vez disso, vamos usar o comando feito
> exatamente para isso: `/speckit.clarify`.

✅ **Fim do Passo 2.** Sabemos **o que** construir e **por quê**. Ainda nenhuma linha de código.

---

## Passo 3 — Tirando as dúvidas (Clarify)

> **Comando:** `/speckit.clarify` (opcional, mas muito recomendado)
> **Objetivo:** encontrar e resolver ambiguidades da spec **antes** de planejar.
> **Arquivo alterado:** `specs/001-devfest-registration/spec.md`
> **PR:** Passo 3 — Clarify

### 3.1 Para que serve?

Toda spec tem buracos. O `/speckit.clarify` faz o Gemini agir como um **analista de
requisitos chato (no bom sentido)**: ele lê a spec e a constituição, procura o que está
vago ou contraditório e faz **até 5 perguntas**, uma de cada vez.

Cada pergunta vem com:

- **contexto** (qual requisito está em dúvida);
- **opções** de resposta, em uma tabela;
- **a recomendação dele**, com o motivo.

Você pode responder com a **letra** (`A`), aceitar a recomendação (`recomendado`) ou
escrever uma **resposta curta sua** (até 5 palavras).

Depois de **cada** resposta, o Gemini atualiza a spec: registra a pergunta e a resposta
numa seção `## Clarifications` e ajusta os requisitos afetados.

> 💡 **Por que antes do plano?** Uma dúvida resolvida agora custa uma frase. A mesma dúvida
> descoberta durante a implementação custa refazer código.

### 3.2 Rodando o comando

No modo interativo é o mais natural: abra `gemini`, digite `/speckit.clarify` e vá
respondendo.

No modo não interativo, o truque é o `--resume latest`, que **continua a última conversa**:

```bash
# 1ª chamada: o Gemini analisa a spec e faz a primeira pergunta
gemini --yolo -p "$(cat docs/prompts/03-clarify.md)"

# Para cada pergunta, responda continuando a mesma conversa
gemini --yolo --resume latest -p "A"
gemini --yolo --resume latest -p "recomendado"
gemini --yolo --resume latest -p "Formato básico; unicidade ignorando maiúsculas"
```

A conversa inteira está em [`docs/respostas/03-clarify.md`](respostas/03-clarify.md).

### 3.3 As 5 perguntas e as nossas respostas

| # | Pergunta do Gemini | Recomendação dele | Nossa resposta |
|---|---|---|---|
| 1 | A API precisa de autenticação? (era o `[NEEDS CLARIFICATION]` do FR-009) | A — sem autenticação, como manda a constituição | `A` |
| 2 | Onde guardar os dados? A spec dizia "memória ou arquivo", mas a constituição diz PostgreSQL | A — PostgreSQL via Docker | `A` |
| 3 | As trilhas ficam fixas no código ou numa tabela do banco? | A — fixas no código (YAGNI) | `A` |
| 4 | Quão rigorosa é a validação de e-mail? | A — formato básico (regex) | **Personalizada:** `Formato básico; unicidade ignorando maiúsculas` |
| 5 | O que a página faz depois de salvar? | A — mensagem na tela e atualiza a lista sem recarregar | `recomendado` |

Repare em três coisas:

1. **O Gemini usou a constituição para resolver dúvidas.** Nas perguntas 1 e 2 ele mesmo
   apontou o conflito entre a spec e a constituição e recomendou seguir a constituição.
   É para isso que ela existe.
2. **A pergunta 2 corrigiu a suposição errada** que encontramos na revisão do Passo 2.
3. **Na pergunta 4, não aceitamos a recomendação.** Acrescentamos um detalhe que a IA não
   tinha como adivinhar: `Joao@Exemplo.com` e `joao@exemplo.com` são **o mesmo e-mail**.
   Sem isso, a mesma pessoa poderia se inscrever duas vezes, que é o problema da planilha.
   **Você é quem conhece o negócio; a IA sugere.**

### 3.4 O que mudou na spec

```diff
+## Clarifications
+### Session 2026-12-01
+- Q: Autenticação da API (FR-009) → A: Sem autenticação (...)
+- Q: Estratégia de Persistência de Dados → A: PostgreSQL (...)
+...

-- **FR-009**: [NEEDS CLARIFICATION: A API deve possuir algum mecanismo de autenticação...]
+- **FR-009**: O sistema NÃO DEVE implementar mecanismos de autenticação para a API ou
+  interface Web, mantendo o acesso público conforme a Constituição do Projeto.

-- **SC-004**: O sistema impede 100% das tentativas de cadastro com e-mails duplicados.
+- **SC-005**: O sistema impede 100% das tentativas de cadastro com e-mails duplicados
+  (case-insensitive).
```

A seção `## Clarifications` fica como **histórico de decisões**: daqui a seis meses,
qualquer pessoa sabe *por que* a API não tem login.

> 💰 **Sobre a cota gratuita:** foi neste passo que a cota gratuita do Gemini acabou (20
> requisições por dia no modelo flash). Cada comando do Spec Kit usa várias requisições,
> porque o Gemini lê arquivos, roda scripts e escreve. Para terminar o tutorial, ativamos a
> cobrança na chave. O projeto inteiro deve custar poucos dólares.

✅ **Fim do Passo 3.** A spec não tem mais dúvidas. Agora sim podemos falar de tecnologia.

---

## Passo 4 — O Plano técnico

> **Comando:** `/speckit.plan`
> **Objetivo:** decidir **como** construir: stack, estrutura de pastas, modelo de dados e API.
> **Arquivos criados:** `plan.md`, `research.md`, `data-model.md`, `contracts/api-inscricoes.md`, `quickstart.md`
> **PR:** Passo 4 — Plano

### 4.1 Da spec para o plano

Até aqui falamos só de **o quê** e **por quê**. Agora entra o **como**:

| Spec (Passos 2 e 3) | Plano (Passo 4) |
|---|---|
| "Cadastrar uma inscrição" | `POST /api/inscricoes` → `201 Created` |
| "E-mail não pode repetir" | Coluna `email` única, comparação em minúsculas, `409 Conflict` |
| "Guardar os dados" | PostgreSQL 16 + SQLModel |
| "Página web simples" | `app/static/index.html` servido pelo FastAPI |

> 💡 É no prompt do plano que você diz **qual tecnologia quer**. Se você não disser, a IA
> escolhe — e talvez não seja o que você queria.

### 4.2 O prompt

Repetimos a stack da constituição e acrescentamos detalhes: SQLModel para o banco,
`/api/inscricoes` como rota, pytest com TestClient, exatamente 2 serviços no Docker Compose.
Prompt completo: [`docs/prompts/04-plan.md`](prompts/04-plan.md).

```bash
gemini --yolo -p "$(cat docs/prompts/04-plan.md)"
```

Levou cerca de **35 segundos**.

### 4.3 Os artefatos do plano

O `/speckit.plan` gera **vários arquivos**, cada um com um papel:

| Arquivo | O que tem | Para que serve |
|---|---|---|
| [`plan.md`](../specs/001-devfest-registration/plan.md) | Contexto técnico, **Constitution Check**, estrutura de pastas | O "mapa" da implementação |
| [`research.md`](../specs/001-devfest-registration/research.md) | Cada decisão técnica, o motivo e as **alternativas descartadas** | Lembrar *por que* escolhemos assim |
| [`data-model.md`](../specs/001-devfest-registration/data-model.md) | A entidade `Inscricao`: campos, tipos, regras | Base para a tabela do banco |
| [`contracts/api-inscricoes.md`](../specs/001-devfest-registration/contracts/api-inscricoes.md) | Cada endpoint: método, caminho, corpo, respostas | O "acordo" entre a página e a API |
| [`quickstart.md`](../specs/001-devfest-registration/quickstart.md) | Como subir e testar | Validação no final |

> 🌿 **Atenção ao Git:** o script do `/speckit.plan` (`setup-plan.sh`) **criou e trocou para
> uma branch** com o nome da feature (`001-devfest-registration`). O Spec Kit gosta de uma
> branch por funcionalidade. Neste repositório usamos uma branch por *passo*, então
> movemos os commits de volta. No seu projeto, confira com `git branch` depois do comando.

Também atualizou o `GEMINI.md` para apontar para o plano — assim, em qualquer conversa
futura, o Gemini sabe qual é a stack.

**O Constitution Check** é o "portão" do plano: o Gemini confere cada princípio:

```markdown
2. **Poucos serviços**: Sim, apenas `app` (FastAPI + Static) e `db` (Postgres). (PASS)
```

Se algum princípio fosse violado, ele teria que justificar na tabela *Complexity Tracking*.

**O `research.md`** registra alternativas descartadas — repare que ele mesmo citou o Nginx:

```markdown
- **Alternatives considered**: Frontend em pasta separada com Nginx (rejeitado para manter
  o limite de 2 containers).
```

### 4.4 Revisando o plano (a parte mais importante deste passo)

Lendo os arquivos, encontramos pontos a melhorar:

| O que estava | Problema | O que pedimos |
|---|---|---|
| "Jinja2 template **ou** arquivo estático" e pastas `static/` + `templates/` | Indecisão; Jinja2 é desnecessário | Só `StaticFiles` com `app/static/index.html` |
| Script "wait-for-it" para esperar o banco | Mais um arquivo para explicar | `healthcheck` + `depends_on: service_healthy` (nativo do Compose) |
| E-mail duplicado → `400 Bad Request`, e nada no `PUT` | Código HTTP impreciso e caso esquecido | `409 Conflict` no POST **e** no PUT; `422` para dados inválidos |
| "Planed" e exemplos do modelo na tabela de complexidade | Restos do template | Corrigir |

Pedimos tudo de uma vez ([`docs/prompts/04b-plan-revisao.md`](prompts/04b-plan-revisao.md)):

```bash
gemini --yolo -p "$(cat docs/prompts/04b-plan-revisao.md)"
```

### 4.5 ⚠️ Cuidado: a IA pode "desfazer" decisões

Ao revisar o `git diff` da revisão, notamos que o Gemini aplicou tudo o que pedimos, **mas
também mudou coisas que não pedimos**:

```diff
-**Language/Version**: Python 3.12
+**Language/Version**: Python 3.11+
-**Storage**: PostgreSQL 16
+**Storage**: PostgreSQL
```

Isso acontece porque, ao reescrever um arquivo, a IA às vezes "regenera" partes que não
deveria. Pedimos uma correção pontual ([`docs/prompts/04c-plan-correcao.md`](prompts/04c-plan-correcao.md)):

```bash
gemini --yolo -p "$(cat docs/prompts/04c-plan-correcao.md)"
```

> 🧠 **Lição:** depois de **qualquer** comando, rode `git diff` e leia. Fazer um commit por
> etapa (como neste repositório) torna isso fácil: você sempre compara com a versão anterior.

Repare no histórico deste PR: um commit com o plano **como o Gemini gerou**, e outro com o
plano **depois da revisão humana**. Clique no segundo commit para ver exatamente o que mudou.

✅ **Fim do Passo 4.** Sabemos o quê, por quê e **como**. Ainda nenhuma linha de código —
mas agora a IA tem tudo de que precisa para não "inventar".

---

## Passo 5 — As Tarefas

> **Comando:** `/speckit.tasks`
> **Objetivo:** quebrar o plano em **tarefas pequenas, ordenadas e verificáveis**.
> **Arquivo criado:** `specs/001-devfest-registration/tasks.md`
> **PR:** Passo 5 — Tarefas

### 5.1 Por que quebrar em tarefas?

Pedir "implemente o plano" de uma vez é quase vibe coding de novo: a IA faz tudo num
bloco gigante, difícil de revisar. Com uma lista de tarefas:

- a IA implementa **uma coisa de cada vez**, marcando `[X]` conforme termina;
- você sabe **onde ela parou** se algo der errado;
- cada tarefa diz **qual arquivo** mexer e **qual história** atende.

### 5.2 Rodando o comando

```bash
gemini --yolo -p "$(cat docs/prompts/05-tasks.md)"
```

Pedimos uma lista enxuta, agrupada por história, com testes do CRUD. Levou **30 segundos**.

### 5.3 Como ler o `tasks.md`

Cada linha segue o formato:

```
- [ ] T010 [US1] Implementar endpoint POST /api/inscricoes/ em app/main.py
  │    │     │    └── o que fazer e EM QUAL ARQUIVO
  │    │     └── a história de usuário que ela atende (US1 = Cadastro)
  │    └── identificador da tarefa
  └── caixa de seleção: vira [X] quando a tarefa for feita
```

E algumas têm o marcador **`[P]`** = *pode rodar em paralelo* com outras (arquivos
diferentes, sem dependência).

As 21 tarefas foram organizadas em **6 fases**:

| Fase | Conteúdo | Tarefas |
|---|---|---|
| 1. Setup | Pastas, `requirements.txt`, Docker | T001–T003 |
| 2. Base | Conexão com o banco, app FastAPI, fixtures de teste | T004–T006 |
| 3. US1 — Cadastro 🎯 MVP | Testes de criação e duplicidade → modelo → `POST` → formulário | T007–T011 |
| 4. US2 — Listagem | Teste → `GET` → tabela na página | T012–T014 |
| 5. US3 — Editar/Excluir | Testes → `PUT`/`DELETE` → botões na página | T015–T018 |
| 6. Polimento | Validação de e-mail, mensagens na tela, validação final | T019–T021 |

Repare em dois detalhes:

1. **Os testes vêm antes da implementação** em cada história (T007 e T008 antes de T010).
   Isso é TDD: primeiro escrevemos o teste que define o "certo", depois o código.
2. **Cada história é uma fatia entregável.** Terminando a Fase 3, já existe um MVP: dá para
   cadastrar inscrições. As fases seguintes adicionam funcionalidade sem quebrar a anterior.

### 5.4 Revise antes de seguir

Lendo a lista com atenção, ficamos com algumas dúvidas:

- O contrato da API tem **"buscar por id" (`GET /{id}`)**, mas não vemos uma tarefa para ele.
- A história **US4 (integração via API)** da spec não aparece na lista.
- A regra de **e-mail sem diferenciar maiúsculas** está só no "polimento" (T019), mas é
  um requisito central da US1.
- T007, T008, T012, T015 e T016 estão marcadas `[P]`, mas mexem **no mesmo arquivo**
  (`app/tests/test_api.py`).

Em vez de corrigir à mão, vamos usar o comando feito para encontrar exatamente esse tipo de
problema: o `/speckit.analyze`, no próximo passo. Vamos ver se ele concorda com a gente.

✅ **Fim do Passo 5.** Temos um roteiro de 21 tarefas. Ainda nenhuma linha de código.

---

## Passo 6 — A Análise de consistência

> **Comando:** `/speckit.analyze` (opcional, mas muito recomendado)
> **Objetivo:** conferir se constituição, spec, plano e tarefas **contam a mesma história**.
> **Arquivo alterado:** `specs/001-devfest-registration/tasks.md` (pela correção, não pelo analyze)
> **PR:** Passo 6 — Análise

### 6.1 Para que serve?

Até aqui geramos 4 documentos em momentos diferentes. É fácil eles ficarem
desalinhados: um requisito da spec que nenhuma tarefa implementa, uma tarefa que contradiz o
plano, um termo vago...

O `/speckit.analyze` é um **revisor automático**. Ele:

- cruza **cada requisito** (FR-xxx) e **cada critério de sucesso** (SC-xxx) com as tarefas;
- procura **ambiguidades**, **duplicações** e **inconsistências**;
- confere a **constituição**;
- dá uma **severidade** para cada problema (crítica, alta, média, baixa).

> ⚠️ **Ele é somente leitura.** O analyze não altera nenhum arquivo: ele só gera um
> relatório e pergunta se você quer as correções. A decisão é sua.

### 6.2 Rodando o comando

```bash
gemini --yolo -p "$(cat docs/prompts/06-analyze.md)"
```

Levou cerca de **30 segundos**. Relatório completo em
[`docs/respostas/06-analyze.md`](respostas/06-analyze.md).

### 6.3 O que ele encontrou

| ID | Severidade | Problema | 
|---|---|---|
| G1 | **Alta** | O critério SC-001 (cadastro em menos de 30s) não tem nenhuma tarefa que verifique |
| G2 | Média | A tarefa do modelo não diz que a trilha só aceita Web, Mobile, Cloud e IA |
| A1 | Média | "A API responde de forma consistente" é vago |
| U1 | Média | "Validação de e-mail (regex)" — qual regex? |
| I1 | Baixa | US4 fala em "JSON", o plano fala em contrato formal |
| C1 | Baixa | Nenhuma tarefa garante o princípio V (código didático) |

E uma **tabela de cobertura**: 13 de 14 requisitos/critérios têm tarefa (**93%**).

### 6.4 O que ele NÃO encontrou

No Passo 5 tínhamos anotado 4 dúvidas. Comparando:

| Nossa dúvida do Passo 5 | O analyze pegou? |
|---|---|
| Falta tarefa para `GET /{id}` | ❌ Não |
| US4 (integração via API) sem tarefa | ❌ Não (marcou como coberta) |
| E-mail *case-insensitive* só no polimento | ❌ Não |
| `[P]` em testes no mesmo arquivo | ❌ Não |

> 🧠 **Lição:** o analyze é ótimo para achar lacunas de rastreabilidade (requisito sem
> tarefa), mas **não substitui a sua leitura**. Ele é mais um par de olhos, não o único.

### 6.5 Aplicando as correções

O analyze terminou perguntando *"Gostaria que eu sugerisse as edições?"*. Respondemos
**continuando a mesma conversa** com `--resume latest`, juntando os achados dele com os
nossos ([`docs/prompts/06b-analyze-remediacao.md`](prompts/06b-analyze-remediacao.md)):

```bash
gemini --yolo --resume latest -p "$(cat docs/prompts/06b-analyze-remediacao.md)"
```

Resultado em `tasks.md` (de 21 para **22 tarefas**):

```diff
-- [ ] T009 [US1] Definir modelo SQLModel para a entidade Inscricao em app/models.py
+- [ ] T009 [US1] Definir modelo SQLModel (app/models.py) usando EmailStr, Enum para
+      trilhas (Web, Mobile, Cloud, IA) e normalização de e-mail (lowercase)

+- [ ] T015 [US3] Teste pytest: Buscar inscrição por ID (GET) em app/tests/test_api.py

-- [ ] T007 [P] [US1] Teste pytest: Criar inscrição com sucesso (POST) ...
+- [ ] T007 [US1] Teste pytest: Criar inscrição com sucesso (POST) ...

+- [ ] T021 [P] [US4] Validar documentação automática e endpoints no Swagger UI (/docs)
+- [ ] T022 Executar validação manual final (quickstart.md): cronometrar cadastro (< 30s)
+      e revisar nomes/comentários (Princípio V)
```

Decisões que tomamos sobre os achados:

- **U1 (qual regex?)** → nem regex própria: usamos o `EmailStr` do Pydantic, que já valida
  e-mail. Mais simples (princípio I).
- **A1 e I1** (texto vago na spec) → deixamos como está: são de baixo impacto para uma demo.
  Nem todo achado precisa ser corrigido — **você decide**.

✅ **Fim do Passo 6.** Os documentos estão alinhados. Na próxima etapa, finalmente, código!

---

## Passo 7 — A Implementação

> **Comando:** `/speckit.implement`
> **Objetivo:** o Gemini escreve o código **seguindo as tarefas**, uma fase de cada vez.
> **Arquivos criados:** `app/`, `Dockerfile`, `docker-compose.yml`, `requirements.txt`, `pytest.ini`
> **PR:** Passo 7 — Implementação

### 7.1 Como o `/speckit.implement` funciona

O comando lê **todos** os documentos (constituição, spec, plano, contrato, tarefas) e
executa as tarefas do `tasks.md` **na ordem**, marcando `[X]` em cada uma que termina.
Antes de começar, ele confere os **checklists** da spec — se algum estiver incompleto, ele
para e pergunta.

Ele pode rodar tudo de uma vez, mas aqui pedimos **uma fase por vez**
([`docs/prompts/07-implement/`](prompts/07-implement/)):

```bash
gemini --yolo -p "$(cat docs/prompts/07-implement/fase-1.md)"
# revisar, testar, commitar... e só então:
gemini --yolo -p "$(cat docs/prompts/07-implement/fase-2.md)"
```

Cada prompt diz: *"Execute SOMENTE a Fase N, marque as tarefas com [X] e pare."*

> 💡 **Por que uma fase por vez?** Para revisar pedaços pequenos. Se você deixar a IA fazer
> tudo de uma vez, vai receber 500 linhas para revisar — e os erros se acumulam.

### 7.2 O ciclo de cada fase

```
   ┌──────────────► Gemini implementa a fase
   │                        │
   │                        ▼
   │                 Humano revisa o diff
   │                 e TESTA de verdade
   │                        │
   │          achou problema? ── sim ──► pede correção ao Gemini (--resume latest)
   │                        │                          │
   │                       não ◄───────────────────────┘
   │                        │
   └───── próxima fase ◄── commit
```

Neste PR, **cada fase tem um commit `feat`** (o que o Gemini fez) e, quando precisou, **um
commit `fix`** (a correção depois da revisão humana). Clique nos commits para ver os diffs.

### 7.3 Fase a fase

| Fase | O que o Gemini fez | O que a revisão humana encontrou | Commits |
|---|---|---|---|
| 0 (antes) | — | O checklist da spec ainda tinha o item do `[NEEDS CLARIFICATION]` desmarcado, e o implement parava para perguntar | [`2687e65`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/2687e65) |
| 1. Setup | `requirements.txt`, `docker-compose.yml` | **O `Dockerfile` não foi criado** (veja 7.4), mas a T003 foi marcada como feita | [`55186b2`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/55186b2), [`9a2aa60`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/9a2aa60) |
| 2. Base | `database.py`, `main.py`, `conftest.py`, `.dockerignore` | `.dockerignore` excluía o `requirements.txt` (o build quebraria); testes em SQLite (o plano manda PostgreSQL); a rota `/` escondia a API; os testes apagariam os dados da demo | [`a4c8440`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/a4c8440), [`562c81b`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/562c81b) |
| 3. US1 Cadastro | modelo, `POST`, 2 testes, formulário | **Disse "2 passed", mas:** o `pytest` nem rodava no container; `Ana@X.com` e `ana@x.com` duplicavam; e-mail inválido era aceito; trilha inválida dava erro 500 | [`4c86a2b`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/4c86a2b), [`09c50b5`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/09c50b5) |
| 4. US2 Listagem | `GET`, teste, tabela | **Trocou o PostgreSQL por SQLite** para conseguir rodar os testes no Mac — violando a constituição | [`8c709b4`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/8c709b4), [`b6ff4a5`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/b6ff4a5) |
| 5. US3 Editar/Excluir | `GET/PUT/DELETE /{id}`, testes, botões | API perfeita… mas **a página parou de funcionar** (descoberto só na fase 6) | [`1a93615`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/1a93615) |
| 6. Polimento | mensagens (toasts) na tela | Página travada por erro de sintaxe; nome com apóstrofo quebrava o "Editar"; faltavam ícones, ordem e acessibilidade | [`8b65fa1`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/8b65fa1), [`02178bd`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/02178bd) |

### 7.4 Lição 1 — Algumas coisas exigem um humano (Build File Protection)

Na Fase 1, o Gemini **não conseguiu criar o `Dockerfile`**:

```
Error executing tool write_file: Tool execution denied by policy.
Modifying build configuration files requires explicit user confirmation
```

O Gemini CLI tem uma proteção chamada **Build File Protection**: arquivos de build
(`Dockerfile`, `package.json`, `pyproject.toml`, `Makefile`...) só podem ser alterados com
**confirmação humana**. No modo interativo ele pergunta; no modo `-p` (sem ninguém para
responder), ele **nega**.

O que fizemos: pedimos para o Gemini **mostrar** o conteúdo proposto, revisamos e salvamos
à mão (commit [`9a2aa60`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/9a2aa60)). Não tente contornar essa proteção — ela existe
porque um arquivo de build pode executar qualquer coisa na sua máquina.

> ⚠️ Repare: mesmo sem conseguir criar o arquivo, o Gemini **marcou a T003 como `[X]`**.
> O `[X]` significa "a IA acha que terminou", não "está funcionando".

### 7.5 Lição 2 — "Os testes passaram" precisa ser conferido

Na Fase 3, o Gemini respondeu:

```
app/tests/test_api.py .. [100%]
2 passed
```

Rodamos nós mesmos, com o comando do quickstart:

```
$ docker compose exec app pytest
ERROR app/tests - ModuleNotFoundError: No module named 'app'
```

E testamos a API com `curl`:

| Requisição | Esperado | Obtido |
|---|---|---|
| `Ana@Exemplo.com`, depois `ana@exemplo.com` | 201, depois **409** | 201 duas vezes |
| e-mail `nao-e-email` | **422** | 201 |
| trilha `Games` | **422** | **500** |

A causa era uma pegadinha do SQLModel: classes com `table=True` **não validam** os dados.
A correção segue o padrão da documentação do SQLModel — três classes:

```python
class InscricaoBase(SQLModel):            # campos + validações (sem tabela)
    ...
class Inscricao(InscricaoBase, table=True):  # a tabela, com o id
    id: Optional[int] = Field(default=None, primary_key=True)
class InscricaoCreate(InscricaoBase):     # o que a API recebe (validado!)
    pass
```

E na primeira tentativa de correção, o Gemini rodou os testes com um "atalho"
(`export PYTHONPATH=.`) e disse que funcionava. Só na segunda rodada, quando exigimos
**exatamente** `docker compose exec app pytest`, o problema real foi corrigido (o
`docker-compose.yml` montava só a pasta `app/`, e o `pytest.ini` nunca chegava ao container).

> 🧠 **Lição:** não confie no relatório da IA. **Rode você mesmo**, com o comando exato.

### 7.6 Lição 3 — A IA pode quebrar a constituição para "fazer funcionar"

Na Fase 4, o Gemini tentou rodar os testes no **Python do computador** (não no container).
Lá o driver do PostgreSQL não instalava. A "solução" dele:

```diff
-DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/devfest")
+# Por padrão, usamos SQLite para simplicidade (Princípio I da Constituição)
+DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./devfest.db")
```

Ele até citou a constituição para justificar — mas ela diz **PostgreSQL**. Fizemos duas
coisas:

1. **Revertemos** os dois arquivos com `git restore` (commit [`b6ff4a5`](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/commit/b6ff4a5)).
2. **Ensinamos o agente**, adicionando regras permanentes no `GEMINI.md` (que o Gemini lê
   em toda conversa):

```markdown
- Rode a aplicação e os testes **sempre pelo Docker**: `docker compose exec app pytest`.
  Nunca rode `pytest` ou `pip install` no Python da máquina (host).
- Se algo falhar no ambiente, **pare e relate o erro**. Nunca troque o banco de dados
  nem mude a stack para "fazer funcionar".
```

Resultado: a Fase 5 foi a primeira **sem nenhuma correção na API**.

> 🧠 **Lição:** quando a IA erra de um jeito que pode se repetir, não corrija só o código —
> **corrija as instruções** (`GEMINI.md` ou a constituição).

### 7.7 Lição 4 — Testes da API não testam a tela

Depois da Fase 5, testamos toda a API com `curl` e estava perfeita. **Não abrimos a
página.** Na Fase 6, ao abrir no navegador:

![Página travada em "Carregando inscritos..."](imagens/07-fase6-tela-travada.png)

O console mostrava `Uncaught SyntaxError`. Na Fase 5, o Gemini escreveu crases
"escapadas" (`` \` ``) dentro do JavaScript — um erro de sintaxe que matava o script
inteiro. Os 10 testes passavam, porque eles só testam a API.

Também encontramos: o nome **"Joana D'Ávila"** quebrava o botão Editar (o apóstrofo
fechava a string do `onclick`), e montar a lista com `innerHTML` permitia injetar HTML.
Pedimos para montar a lista com `createElement` + `textContent`, que trata qualquer texto
com segurança.

Depois da correção, testamos o fluxo completo no navegador:

| Cadastro | E-mail duplicado |
|---|---|
| ![](imagens/07-e2e-2-cadastro.png) | ![](imagens/07-e2e-3-duplicado.png) |
| **Edição (Joana D'Ávila → Web)** | **Exclusão** |
| ![](imagens/07-e2e-4-editado.png) | ![](imagens/07-e2e-5-excluido.png) |

> 🧠 **Lição:** "funciona" significa **funciona para quem usa**. Abra a tela.

### 7.8 Resumo do Passo 7

- **13 commits**, 6 fases, 22 tarefas.
- **6 rodadas de correção** pedidas ao Gemini e **2 intervenções manuais** (salvar o
  `Dockerfile` e reverter a troca de banco).
- Nenhuma linha de código da aplicação foi escrita à mão — mas **cada linha foi revisada**.

O SDD não elimina erros da IA. O que ele faz é dar **uma referência** (spec, plano,
constituição) para você **perceber** o erro e **explicar** o que está errado. Repare que
todas as nossas correções citavam um documento: *"o plano diz PostgreSQL"*, *"o contrato
diz 422"*, *"a constituição pede Material Design"*.

✅ **Fim do Passo 7.** O sistema existe! No próximo passo, vamos subir do zero e validar.

---

## Passo 8 — Rodar do zero e validar

> **Comando:** `docker compose up` (e o `quickstart.md`)
> **Objetivo:** provar que o sistema funciona **numa máquina limpa**, seguindo só a documentação.
> **PR:** Passo 8 — Validação

### 8.1 Subindo do zero

O teste mais honesto é apagar tudo — containers **e dados** — e subir de novo:

```bash
docker compose down -v          # -v apaga também o volume do banco
docker compose up -d --build    # constrói a imagem e sobe app + db
```

Em cerca de 8 segundos:

```
db   Up 6 seconds (healthy)     ← o healthcheck com pg_isready
app  Up 1 second                ← só sobe depois que o banco está saudável
```

Acesse:

- **Página:** http://localhost:8000
- **API documentada (Swagger):** http://localhost:8000/docs

![Swagger em /docs](imagens/08-swagger-docs.png)

Repare que o `/docs` atende a **US4** ("outros sistemas podem integrar"): qualquer
desenvolvedor vê os endpoints, os formatos e pode testar ali mesmo — sem escrevermos
uma linha de documentação de API.

### 8.2 Os três níveis de verificação

| Nível | Comando | O que prova | Resultado |
|---|---|---|---|
| 1. Testes automatizados | `docker compose exec app pytest` | As regras da API (FR-001 a FR-009) | ✅ 10 passed |
| 2. Contrato da API | `bash docs/verificacao/crud.sh` | Cada código HTTP do `contracts/api-inscricoes.md` | ✅ todos conferem |
| 3. Uso real | Abrir a página e usar | A experiência de quem usa (US1 a US3) | ✅ sem erros no console |

O script [`docs/verificacao/crud.sh`](verificacao/crud.sh) mostra os códigos obtidos e,
entre parênteses, os esperados:

```
201 201 (criar x2: 201 201)
200 404 (get 1, get 99: 200 404)
409 200 404 422 (put dup, ok, 99, inválido: 409 200 404 422)
204 404 (delete x2: 204 404)
```

### 8.3 Conferindo os critérios de sucesso da spec

Lembra dos critérios de sucesso do Passo 2? É aqui que eles viram um checklist:

| Critério | Como verificamos | OK? |
|---|---|---|
| **SC-001** Cadastro em menos de 30 segundos | Um cadastro automatizado no navegador levou **0,85 s** de clique até a confirmação. O preenchimento por uma pessoa leva uns 15 segundos | ✅ |
| **SC-002** Lista atualiza sem recarregar a página | Após cadastrar/editar/excluir, a lista muda na hora (Fetch API) | ✅ |
| **SC-003** Mensagem de sucesso/erro após cada ação | Toasts verdes e vermelhos (veja as imagens do Passo 7) | ✅ |
| **SC-004** API consistente para integração | Contrato conferido com `crud.sh` + Swagger em `/docs` | ✅ |
| **SC-005** 100% dos e-mails duplicados bloqueados (sem diferenciar maiúsculas) | Teste automatizado + `Carlos@Exemplo.com` vs `carlos@exemplo.com` no navegador → 409 | ✅ |

> 💡 A tarefa **T022** pedia para *cronometrar um cadastro feito por uma pessoa*. O Gemini
> a marcou como feita, mas uma IA não consegue cronometrar um humano. **Faça você:** abra a
> página, cronometre seu próprio cadastro e confira o SC-001. Algumas verificações são
> sempre humanas.

### 8.4 O que existe no final

```
.
├── app/
│   ├── main.py            ← 5 endpoints + /health + página estática  (~100 linhas)
│   ├── models.py          ← InscricaoBase, Inscricao, InscricaoCreate
│   ├── database.py        ← conexão com o PostgreSQL
│   ├── static/index.html  ← a página (HTML + CSS + JS, Material Design)
│   └── tests/             ← 10 testes com pytest
├── docker-compose.yml     ← 2 serviços: app e db
├── Dockerfile
├── requirements.txt
├── pytest.ini
├── specs/001-devfest-registration/   ← spec, plano, contrato, tarefas
└── .specify/memory/constitution.md   ← as regras do projeto
```

**Dois containers, poucos arquivos, nenhum framework de frontend** — exatamente o que a
constituição pediu no Passo 1.

✅ **Fim do Passo 8.** O sistema funciona, e sabemos *por que* ele é do jeito que é.

---

## Conclusão: o que aprendemos

### O fluxo completo

| Passo | Comando | Pergunta que responde | Artefato |
|---|---|---|---|
| 1 | `/speckit.constitution` | Quais são as regras? | `constitution.md` |
| 2 | `/speckit.specify` | O quê e por quê? | `spec.md` |
| 3 | `/speckit.clarify` | O que ainda está ambíguo? | `spec.md` (Clarifications) |
| 4 | `/speckit.plan` | Como? | `plan.md`, `data-model.md`, `contracts/` |
| 5 | `/speckit.tasks` | Em que ordem? | `tasks.md` |
| 6 | `/speckit.analyze` | Está tudo coerente? | relatório |
| 7 | `/speckit.implement` | Mãos à obra | o código |

### Os números deste repositório

- **9 PRs**, um por passo, com cerca de **50 commits**.
- **~28 chamadas** ao Gemini (`gemini -p`), incluindo as rodadas de correção.
- **0 linhas de código** da aplicação escritas à mão — e **100% delas revisadas**.
- Custo: o plano gratuito acabou no Passo 3; o restante custou poucos reais com a cobrança ativada.

### As 7 lições

1. **A constituição evita que a IA "invente"** — e resolveu dúvidas sozinha no Clarify.
2. **O "por quê" na spec gera requisitos melhores** — o e-mail único nasceu de "a planilha tinha duplicados".
3. **Você conhece o negócio; a IA sugere** — no Clarify, discordamos dela no e-mail com maiúsculas.
4. **Leia o diff de tudo** — a IA desfez decisões do plano sem ninguém pedir.
5. **O analyze ajuda, mas não substitui sua leitura** — ele não pegou 4 problemas que nós pegamos.
6. **Confira o que a IA diz que fez** — "2 passed" e `[X]` não significam que funciona.
7. **Quando a IA erra de um jeito que pode se repetir, corrija as instruções** (`GEMINI.md`), não só o código.

### SDD não é "a IA faz tudo"

Repare que, em todos os passos, o trabalho humano foi: **decidir, revisar e verificar**.
A IA escreveu tudo — mas cada decisão importante foi tomada por uma pessoa, e cada correção
citou um documento ("o plano diz...", "o contrato diz...", "a constituição diz...").

**Esse é o valor do SDD:** os documentos viram a **referência** para saber se a IA acertou.
No vibe coding, você só tem a sua memória e o histórico do chat.

> **Menos vibe, mais spec.**
> *A spec é o produto; o código é só o detalhe de implementação.*

---

*Tutorial criado para a palestra "Spec-Driven Development com Gemini" — André Castro,
DevFest São José dos Campos 2026.*
