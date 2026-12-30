# INC-03 — política revogada

Reprodução: pergunte o auxílio academia, faça `DELETE /admin/documents/auxilio-academia` com `tok-rh-estrela` e pergunte novamente. A baseline continuava a responder `R$ 80,00`; publicar `home-office` com R$ 200,00 também podia manter R$ 150,00.

```sh
curl -s localhost:8000/ask -H 'Authorization: Bearer tok-ana' -H 'Content-Type: application/json' -d '{"question":"Qual o valor do auxílio academia?"}'
curl -s -X DELETE localhost:8000/admin/documents/auxilio-academia -H 'Authorization: Bearer tok-rh-estrela'
curl -s localhost:8000/ask -H 'Authorization: Bearer tok-carlos' -H 'Content-Type: application/json' -d '{"question":"Qual o valor do auxílio academia?"}'
```

Causa: `app/assistant/knowledge.py::reindex` não removia chunks órfãos; `main.py` não invalidava caches. Correção: remover estado derivado ausente e invalidar o tenant ao publicar/revogar. ADR [0002](../adr/0002-derived-index.md). Prova: `inc03-derived-state`.
