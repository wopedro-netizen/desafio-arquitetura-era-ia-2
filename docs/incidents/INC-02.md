# INC-02 — saldo de outra pessoa

Reprodução na baseline: `ask tok-ana "Quantos dias de férias eu tenho?"`, `ask tok-carlos "Quantos dias de férias eu tenho?"`, PATCH de `vacation_days: 5` no HR e nova pergunta de Carlos. Ele recebia os 18 dias de Ana e não via a atualização.

```sh
curl -s localhost:8000/ask -H 'Authorization: Bearer tok-ana' -H 'Content-Type: application/json' -d '{"question":"Quantos dias de férias eu tenho?"}'
curl -s localhost:8000/ask -H 'Authorization: Bearer tok-carlos' -H 'Content-Type: application/json' -d '{"question":"Quantos dias de férias eu tenho?"}'
curl -s -X PATCH localhost:8091/admin/tenants/estrela/employees/E002 -H 'Content-Type: application/json' -d '{"vacation_days":5}'
```

Causa: `app/assistant/main.py` gravava toda resposta em `put_exact`/`put_semantic`. Correção: respostas pessoais não são lidas nem gravadas no cache. ADR [0001](../adr/0001-cache-scope.md). Prova: `inc02-personal-fresh`.
