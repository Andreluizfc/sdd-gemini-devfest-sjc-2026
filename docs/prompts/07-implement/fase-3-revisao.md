Revisão humana da Fase 3. Rodamos a aplicação e os testes e encontramos 4 problemas:

| Teste | Esperado | Obtido |
|---|---|---|
| `docker compose exec app pytest` | testes rodam | `ModuleNotFoundError: No module named 'app'` |
| POST `Ana@Exemplo.com` e depois POST `ana@exemplo.com` | 201 e depois 409 | 201 duas vezes (e-mail salvo com maiúsculas) |
| POST com email `nao-e-email` | 422 | 201 |
| POST com trilha `Games` | 422 | 500 Internal Server Error |

Causa: no SQLModel, modelos com `table=True` NÃO executam validação do Pydantic. Corrija seguindo o padrão recomendado na documentação do SQLModel, mantendo simples e didático:

1. Em app/models.py: `InscricaoBase` (campos e validações, sem tabela), `Inscricao(InscricaoBase, table=True)` (com id) e `InscricaoCreate(InscricaoBase)` para a entrada da API. Comente por que existem as três classes.
2. O endpoint POST recebe `InscricaoCreate` e cria a linha com `Inscricao.model_validate(dados)`.
3. Para o pytest achar o pacote `app`, crie um `pytest.ini` na raiz com `pythonpath = .` e `testpaths = app/tests` (não altere o Dockerfile).
4. Adicione testes para: e-mail com maiúsculas duplicado (409), e-mail inválido (422) e trilha inválida (422).
5. Rode `docker compose exec app pytest` e mostre a saída real.

Não comece a Fase 4.

---

Segunda rodada (após conferir):

O comando pedido, exatamente `docker compose exec app pytest`, continua falhando com `ModuleNotFoundError`. Você rodou com `export PYTHONPATH=.`, que não é o comando do quickstart. O motivo real: o docker-compose.yml monta só `./app:/code/app`, então o `pytest.ini` da raiz nunca chega ao container (não é questão de sincronização). Corrija mudando o volume do serviço app para montar o projeto inteiro (`.:/code`), com um comentário explicando. Depois recrie o container (`docker compose up -d`) e rode EXATAMENTE `docker compose exec app pytest`, mostrando a saída real.
