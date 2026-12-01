# Research: Inscrição DevFest SJC 2026

## Decisions & Rationale

### 1. SQLModel Integration
- **Decision**: Usar `SQLModel` para definir os modelos de banco de dados e as classes de validação (Pydantic) em um único lugar.
- **Rationale**: Reduz a duplicação de código e simplifica o projeto, seguindo a recomendação do autor do FastAPI.
- **Alternatives considered**: SQLAlchemy + Pydantic (rejeitado por ser mais verboso para este projeto simples).

### 2. Frontend Strategy
- **Decision**: Um único arquivo `index.html` na pasta `app/static/`, servido pelo FastAPI usando `StaticFiles`.
- **Rationale**: Elimina a necessidade de motores de template como Jinja2 e simplifica a entrega da interface. Mantém o projeto com "poucos serviços" (Princípio II) e stack minimalista.
- **Alternatives considered**: Jinja2 (rejeitado por adicionar complexidade desnecessária para um SPA simples), Frontend em pasta separada com Nginx (rejeitado para manter o limite de 2 containers).

### 3. Database Connection in Docker
- **Decision**: Usar `healthcheck` com `pg_isready` no serviço `db` e `depends_on` com `condition: service_healthy` no serviço `app` no `docker-compose.yml`.
- **Rationale**: Forma padrão e robusta do Docker Compose para garantir a ordem de inicialização sem depender de scripts externos como "wait-for-it".
- **Alternatives considered**: Script "wait-for-it" (rejeitado por ser uma dependência externa a menos no container).

### 4. Material Design (Google Fonts & Symbols)
- **Decision**: Carregar via CDN no `index.html`.
- **Rationale**: Simplicidade máxima, sem necessidade de baixar e gerenciar arquivos de fontes localmente.
- **Alternatives considered**: Servir fontes localmente (rejeitado para evitar arquivos extras).

## Best Practices

- **FastAPI**: Usar `Depends` para injeção de dependência da sessão do banco de dados.
- **SQLModel**: Definir `table=True` explicitamente nos modelos que representam tabelas.
- **Docker Compose**: Usar nomes de rede explícitos e variáveis de ambiente para credenciais do banco.
- **Vanilla JS**: Organizar o código em funções claras (`fetchInscricoes`, `salvarInscricao`, etc.) para manter a legibilidade no arquivo único.
