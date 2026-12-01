# Tutorial: Spec-Driven Development com Spec Kit + Gemini CLI

> Um guia para iniciantes, construído **um passo de cada vez**.
> Cada seção abaixo corresponde a um Pull Request deste repositório.

## Sumário

- [Antes de começar: o que é SDD?](#antes-de-começar-o-que-é-sdd)
- [Passo 0 — Preparando o ambiente](#passo-0--preparando-o-ambiente)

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
