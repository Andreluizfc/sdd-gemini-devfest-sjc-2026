# Spec-Driven Development com Gemini — DevFest SJC 2026

Demo da palestra **"Spec-Driven Development com Gemini"** (André Castro, DevFest São José dos Campos 2026).

Um sistema de inscrição para o DevFest construído do zero seguindo o fluxo do
[GitHub Spec Kit](https://github.com/github/spec-kit) com o [Gemini CLI](https://github.com/google-gemini/gemini-cli).
Cada etapa do Spec Kit virou um commit, então o histórico do repositório é o passo a passo da palestra.

## Passo 0 — Setup

```bash
uv tool install specify-cli --from git+https://github.com/github/spec-kit.git
specify init --here --integration gemini --script sh
```
