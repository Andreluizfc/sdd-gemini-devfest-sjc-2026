# Research: Inscrição DevFest SJC 2026

## Decisions & Rationale

### 1. SQLModel Integration
- **Decision**: Usar `SQLModel` para definir os modelos de banco de dados e as classes de validação (Pydantic) em um único lugar.
- **Rationale**: Reduz a duplicação de código e simplifica o projeto, seguindo a recomendação do autor do FastAPI.
- **Alternatives considered**: SQLAlchemy + Pydantic (rejeitado por ser mais verboso para este projeto simples).

### 2. Frontend Strategy
- **Decision**: Um único arquivo `index.html` servido pelo FastAPI como um template Jinja2 ou arquivo estático.
- **Rationale**: Elimina a necessidade de um servidor frontend separado (como Nginx) ou complexidade de build (Vite). Mantém o projeto com "poucos serviços" (Princípio II).
- **Alternatives considered**: Frontend em pasta separada com Nginx (rejeitado para manter o limite de 2 containers).

### 3. Database Connection in Docker
- **Decision**: Usar `pg_isready` ou um script simples de "wait-for-it" no Dockerfile para garantir que o banco esteja pronto antes da aplicação iniciar.
- **Rationale**: Evita erros de conexão no startup do container da aplicação.
- **Alternatives considered**: SQLAlchemy `connect_args` (útil mas menos robusto que garantir o estado do serviço).

### 4. Material Design (Google Fonts & Symbols)
- **Decision**: Carregar via CDN no `index.html`.
- **Rationale**: Simplicidade máxima, sem necessidade de baixar e gerenciar arquivos de fontes localmente.
- **Alternatives considered**: Servir fontes localmente (rejeitado para evitar arquivos extras).

## Best Practices

- **FastAPI**: Usar `Depends` para injeção de dependência da sessão do banco de dados.
- **SQLModel**: Definir `table=True` explicitamente nos modelos que representam tabelas.
- **Docker Compose**: Usar nomes de rede explícitos e variáveis de ambiente para credenciais do banco.
- **Vanilla JS**: Organizar o código em funções claras (`fetchInscricoes`, `salvarInscricao`, etc.) para manter a legibilidade no arquivo único.
