# Data Model: Inscrição DevFest SJC 2026

## Entities

### Inscricao (Table)

Representa um participante inscrito no evento.

| Field | Type | Rules | Description |
|-------|------|-------|-------------|
| id | Int (PK) | Auto-increment | Identificador único da inscrição. |
| nome | String | Min 3, Max 100 characters | Nome completo do participante. |
| email | String | Unique, Email format, lowercase | E-mail do participante. |
| trilha | Enum | ['Web', 'Mobile', 'Cloud', 'IA'] | Trilha de interesse escolhida. |

## Validation Rules

1. **Email Uniqueness**: O sistema deve garantir que não existam dois registros com o mesmo e-mail (case-insensitive).
2. **Required Fields**: Todos os campos (`nome`, `email`, `trilha`) são obrigatórios.
3. **Trilha Enumeration**: A trilha deve ser uma das opções pré-definidas.
