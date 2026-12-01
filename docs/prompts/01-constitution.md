/speckit.constitution Crie a constituição de um projeto de DEMONSTRAÇÃO para uma palestra para iniciantes no DevFest São José dos Campos 2026: um sistema de inscrição para o evento. Escreva tudo em português do Brasil. Use estes princípios:

1. Simplicidade acima de tudo: o código deve ser o mais simples possível, fácil de ler por iniciantes. Nada de camadas, padrões ou abstrações que o projeto não precise (YAGNI). Poucos arquivos.
2. Poucos serviços: no máximo 2 containers Docker — a aplicação e o banco de dados. Tudo deve subir com um único comando `docker compose up`.
3. Stack fixa: backend em Python com FastAPI, banco PostgreSQL, interface em HTML + CSS + JavaScript puro (sem frameworks e sem etapa de build), servida pelo próprio FastAPI. Preferir tecnologias do Google na interface: Material Design e Google Fonts.
4. Testes no essencial: cada operação do CRUD da API deve ter um teste automatizado com pytest. Não precisamos de testes de interface.
5. Código didático: nomes claros em português ou inglês consistente, comentários curtos explicando o "porquê", e um README que explique como rodar.

Restrições: sem autenticação/login, sem filas, sem cache, sem serviços de nuvem. Fora de escopo: deploy em produção.
Governança: qualquer mudança na constituição deve ser feita por Pull Request explicando o motivo. Data de ratificação: 2026-12-01.
