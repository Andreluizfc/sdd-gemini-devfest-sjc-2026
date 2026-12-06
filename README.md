# Spec-Driven Development com Gemini — DevFest SJC 2026

> Demo da palestra **"Spec-Driven Development com Gemini"**, de André Castro, no **DevFest São José dos Campos 2026**.

Este repositório mostra, **passo a passo**, como construir um pequeno sistema de
inscrição para o DevFest usando **Spec-Driven Development (SDD)**, com o
[GitHub Spec Kit](https://github.com/github/spec-kit) e o
[Gemini CLI](https://github.com/google-gemini/gemini-cli).

A ideia é simples: **em vez de pedir código direto para a IA ("vibe coding"),
primeiro escrevemos o que queremos (a especificação), e só depois a IA implementa.**

## 📚 Como ler este repositório

Cada etapa do Spec Kit virou um **Pull Request** separado. Leia na ordem:
abra o PR, veja os arquivos que a etapa criou e leia a explicação na descrição.

O tutorial completo está em **[`docs/TUTORIAL.md`](docs/TUTORIAL.md)** (também em [PDF](docs/TUTORIAL.pdf)).

Os slides da palestra estão em **[`docs/slides/`](docs/slides/spec-driven-development-com-gemini.pptx)** (PowerPoint, com as notas do apresentador).

## 🗺️ Linha do tempo

| Passo | Comando | O que acontece | PR |
|---|---|---|---|
| 0 | `specify init` | Prepara o projeto para usar o Spec Kit com o Gemini | [#1](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/pull/1) |
| 1 | `/speckit.constitution` | Define os princípios do projeto | [#2](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/pull/2) |
| 2 | `/speckit.specify` | Escreve os requisitos (o quê e por quê) | [#3](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/pull/3) |
| 3 | `/speckit.clarify` | Tira as dúvidas da especificação | [#4](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/pull/4) |
| 4 | `/speckit.plan` | Decide como construir (stack, dados, API) | [#5](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/pull/5) |
| 5 | `/speckit.tasks` | Quebra o plano em tarefas pequenas | [#6](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/pull/6) |
| 6 | `/speckit.analyze` | Confere se tudo está consistente | [#7](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/pull/7) |
| 7 | `/speckit.implement` | A IA escreve o código seguindo as tarefas | [#8](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/pull/8) |
| 8 | `docker compose up` | Rodamos e testamos o sistema | [#9](https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026/pull/9) |

## 🚀 Rodando o sistema

Precisa só do Docker:

```bash
git clone https://github.com/Andreluizfc/sdd-gemini-devfest-sjc-2026.git
cd sdd-gemini-devfest-sjc-2026
docker compose up -d --build
```

- **Página:** http://localhost:8000
- **API (Swagger):** http://localhost:8000/docs
- **Testes:** `docker compose exec app pytest`

![Sistema de inscrição rodando](docs/imagens/08-sistema-rodando.png)

## 🧰 Para refazer o tutorial do zero

- [uv](https://docs.astral.sh/uv/) para instalar o Spec Kit
- [Node.js 20+](https://nodejs.org/) para instalar o Gemini CLI
- [Docker](https://www.docker.com/) (ou OrbStack, no Mac) para rodar o sistema
- [Git](https://git-scm.com/)
- Uma chave de API do Gemini, gerada no [Google AI Studio](https://aistudio.google.com/apikey)

## Licença

MIT
