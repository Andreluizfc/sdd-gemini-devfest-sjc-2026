<!--
SYNC IMPACT REPORT
Version change: [TEMPLATE] → 1.0.0
Modified principles:
- [PRINCIPLE_1_NAME] → I. Simplicidade acima de tudo
- [PRINCIPLE_2_NAME] → II. Poucos serviços
- [PRINCIPLE_3_NAME] → III. Stack fixa e moderna
- [PRINCIPLE_4_NAME] → IV. Testes no essencial
- [PRINCIPLE_5_NAME] → V. Código didático
Added sections:
- Restrições e Fora de Escopo
- Padrões de Interface
Templates requiring updates:
- .specify/templates/plan-template.md (✅ aligned)
- .specify/templates/spec-template.md (✅ aligned)
- .specify/templates/tasks-template.md (✅ aligned)
Follow-up TODOs:
- Nenhuma. Todas as informações foram fornecidas.
-->

# Constituição do Projeto: Inscrição DevFest SJC 2026

Este documento estabelece os princípios fundamentais, restrições e governança para o sistema de inscrição do DevFest São José dos Campos 2026. Estes princípios são soberanos e devem guiar todas as decisões técnicas e de design.

## Princípios Fundamentais

### I. Simplicidade acima de tudo
O código deve ser o mais simples possível e fácil de ler por iniciantes. Devemos seguir o princípio YAGNI (You Ain't Gonna Need It), evitando camadas, padrões ou abstrações que o projeto não precise imediatamente. O projeto deve manter um número reduzido de arquivos para facilitar a compreensão do todo.

### II. Poucos serviços
O sistema deve ser auto-contido e fácil de subir localmente. Utilizaremos no máximo 2 containers Docker: um para a aplicação (backend + frontend) e outro para o banco de dados. Toda a infraestrutura deve ser iniciada com um único comando `docker compose up`.

### III. Stack fixa e moderna
Utilizaremos tecnologias robustas e de fácil aprendizado:
- **Backend**: Python com FastAPI.
- **Banco de Dados**: PostgreSQL.
- **Interface**: HTML + CSS + JavaScript puro (Vanilla JS), sem frameworks (como React ou Vue) e sem etapa de build (Vite/Webpack). A interface será servida diretamente pelo FastAPI.
- **Estética**: Preferência por tecnologias do Google, utilizando Material Design (CSS/Web Components) e Google Fonts.

### IV. Testes no essencial
A qualidade será garantida através de testes automatizados focados na lógica de negócio e integridade dos dados. Cada operação do CRUD da API deve possuir pelo menos um teste automatizado utilizando `pytest`. Testes de interface (E2E/UI) estão fora do escopo para manter a simplicidade.

### V. Código didático
Sendo um projeto de demonstração, o código deve falar por si:
- **Nomenclatura**: Nomes de variáveis, funções e classes devem ser claros e descritivos.
- **Idioma**: Consistência entre português (para termos de negócio) ou inglês técnico, conforme o padrão do time.
- **Comentários**: Incluir comentários curtos e precisos explicando o "porquê" de decisões complexas ou não óbvias.
- **Documentação**: O README deve ser o ponto de entrada, explicando claramente como configurar e rodar o projeto.

## Restrições e Fora de Escopo

- **Sem Autenticação**: Para manter o foco na demonstração do fluxo de SDD, o sistema não terá login, senhas ou gerenciamento de sessões.
- **Infraestrutura Minimalista**: Estão proibidos o uso de filas (RabbitMQ/Redis), sistemas de cache complexos ou dependências de serviços de nuvem específicos (AWS/GCP/Azure).
- **Deploy**: O deploy em produção e a configuração de pipelines de CI/CD complexos estão fora do escopo deste projeto.

## Padrões de Interface

A interface deve ser minimalista, responsiva e seguir as diretrizes visuais do Material Design. Toda a comunicação entre o frontend e o backend deve ser realizada de forma assíncrona utilizando a Fetch API nativa do navegador.

## Governança

Esta constituição é o documento supremo do projeto.
- **Alterações**: Qualquer mudança nestes princípios deve ser proposta via Pull Request, com uma justificativa detalhada do motivo e do impacto da alteração.
- **Revisão**: O cumprimento destes princípios deve ser verificado em todos os code reviews e em cada etapa do processo de Spec-Driven Development.

**Versão**: 1.0.0 | **Ratificada**: 2026-12-01 | **Última Alteração**: 2026-12-01
