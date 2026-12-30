# INC-03 — documento revogado
Baseline: pergunte auxílio, execute `DELETE /admin/documents/auxilio-academia` como RH e pergunte novamente; R$80 permanecia no cache/índice. Causa: `knowledge.reindex` não removia chunks órfãos e caches não eram invalidados. Correção: [ADR 0002](../adr/0002-derived-index.md); prova `inc03-revoke-invalidates`.
