# INC-01 — cache entre empresas
Baseline: `ask tok-ana "Qual o valor do vale-refeição?"` seguido de `ask tok-bruno "qual é o valor do vale-refeição?"` devolvia o valor/fonte Estrela com `origin=exact_cache` ou semântico. Causa: `cache.py` usava só a pergunta. Correção: [ADR 0001](../adr/0001-cache-scope.md); prova `inc01-tenant-cache`.
