# INC-02 — saldo de outro colaborador
Baseline: pergunte o saldo com `tok-ana` e depois `tok-carlos`; o cache reutilizava a resposta pessoal. Causa: `main.py` gravava toda resposta e `cache.py` não conhecia identidade. Correção: [ADR 0001](../adr/0001-cache-scope.md); prova `inc02-personal-no-cache`.
