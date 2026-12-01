# Tutorial: Spec-Driven Development com Spec Kit + Gemini CLI

> Um guia para iniciantes, construído **um passo de cada vez**.
> Cada seção abaixo corresponde a um Pull Request deste repositório.

## Sumário

- [Antes de começar: o que é SDD?](#antes-de-começar-o-que-é-sdd)
- [Passo 0 — Preparando o ambiente](#passo-0--preparando-o-ambiente)
- [Passo 1 — A Constituição](#passo-1--a-constituição)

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
