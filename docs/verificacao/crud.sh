#!/bin/bash
# Verificação manual do CRUD contra o contrato (specs/001-devfest-registration/contracts/api-inscricoes.md).
# Uso: com o sistema rodando (docker compose up -d), execute: bash docs/verificacao/crud.sh
# Cada linha mostra os códigos HTTP obtidos e, entre parênteses, os esperados.
# Rode com o banco vazio (ex.: logo após "docker compose down -v && docker compose up -d"), pois o script usa os ids 1 e 2.
B=localhost:8000/api/inscricoes
H='content-type: application/json'
r(){ curl -s -o /dev/null -w "%{http_code} " "$@"; }
r -X POST $B/ -H "$H" -d '{"nome":"Ana","email":"ana@x.com","trilha":"Web"}'
r -X POST $B/ -H "$H" -d '{"nome":"Bia","email":"bia@x.com","trilha":"IA"}'; echo "(criar x2: 201 201)"
r $B/1; r $B/99; echo "(get 1, get 99: 200 404)"
r -X PUT $B/2 -H "$H" -d '{"nome":"Bia","email":"ANA@x.com","trilha":"IA"}'
r -X PUT $B/2 -H "$H" -d '{"nome":"Beatriz","email":"bia@x.com","trilha":"Cloud"}'
r -X PUT $B/99 -H "$H" -d '{"nome":"Z","email":"z@x.com","trilha":"Web"}'
r -X PUT $B/2 -H "$H" -d '{"nome":"Beatriz","email":"ruim","trilha":"Cloud"}'; echo "(put dup, ok, 99, inválido: 409 200 404 422)"
r -X DELETE $B/1; r -X DELETE $B/1; echo "(delete x2: 204 404)"
curl -s $B/; echo
