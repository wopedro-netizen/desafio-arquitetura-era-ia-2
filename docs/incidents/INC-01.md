# INC-01 — cache entre empresas

Reprodução na baseline: `ask tok-ana "Qual o valor do vale-refeição?"` e depois `ask tok-bruno "qual é o valor do vale-refeição?"`. Bruno recebia `R$ 35,00`/`vale-refeicao` da Estrela com origem de cache.

```sh
curl -s localhost:8000/ask -H 'Authorization: Bearer tok-ana' -H 'Content-Type: application/json' -d '{"question":"Qual o valor do vale-refeição?"}'
curl -s localhost:8000/ask -H 'Authorization: Bearer tok-bruno' -H 'Content-Type: application/json' -d '{"question":"qual é o valor do vale-refeição?"}'
```

Causa: `app/assistant/cache.py` (`exact_key`, `get_exact`, `get_semantic`) usava somente a pergunta, e `main.py` não informava tenant. Correção: tenant na chave/consulta do cache. ADR [0001](../adr/0001-cache-scope.md). Prova: `inc01-tenant-cache`.
