# INC-02 — saldo de outra pessoa

Reprodução na baseline: `ask tok-ana "Quantos dias de férias eu tenho?"`, `ask tok-carlos "Quantos dias de férias eu tenho?"`, PATCH de `vacation_days: 5` no HR e nova pergunta de Carlos. Ele recebia os 18 dias de Ana e não via a atualização.

Causa: `app/assistant/main.py` gravava toda resposta em `put_exact`/`put_semantic`. Correção: respostas pessoais não são lidas nem gravadas no cache. ADR [0001](../adr/0001-cache-scope.md). Prova: `inc02-personal-fresh`.
