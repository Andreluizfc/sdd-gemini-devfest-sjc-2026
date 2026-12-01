Revisão humana da interface (app/static/index.html). Os 10 testes passam, mas eles só testam a API. Abrimos a página no navegador e encontramos:

1. **A página não funciona.** O console mostra `Uncaught SyntaxError: Invalid or unexpected token` na linha 198. Nas linhas 198 e 217 as crases dos template literals estão escapadas (`\`` e `\${...}`), o que é inválido em JavaScript. Resultado: o script inteiro não roda e a lista fica em "Carregando inscritos..." para sempre. (O bug entrou na Fase 5.)
2. **Nomes com apóstrofo quebram o botão Editar.** Com a inscrição "Joana D'Ávila", o `onclick="prepararEdicao(..., 'Joana D'Ávila', ...)"` gera JavaScript inválido. Além disso, inserir dados do usuário com innerHTML permite injetar HTML na página. Monte a lista com `document.createElement` + `textContent` e `addEventListener` (sem onclick em string). Mantenha simples e comentado para iniciantes.
3. A constituição pede Material Design com Google Fonts e o plano cita Material Symbols, mas a página não usa os ícones. Use Material Symbols (Google Fonts) nos botões Editar e Excluir.

Corrija só o index.html. Depois rode `docker compose exec app pytest` para garantir que nada quebrou.

---

Segunda rodada (testando no navegador, ponta a ponta):

Cadastrar, recusar duplicado, editar (inclusive "Joana D'Ávila") e excluir agora funcionam. Três detalhes finais:

1. Depois de editar, a inscrição pula para o fim da lista: o GET /api/inscricoes/ não define ordem. Ordene por id.
2. A mensagem de e-mail duplicado diz "Este e-mail já cadastrado para o evento." — falta o verbo: "Este e-mail já está cadastrado para o evento." (ajuste também os testes que conferem o texto, se houver).
3. Os botões Editar e Excluir têm só ícone: adicione `title` e `aria-label` ("Editar inscrição" / "Excluir inscrição") para acessibilidade.

Depois rode `docker compose exec app pytest`.
