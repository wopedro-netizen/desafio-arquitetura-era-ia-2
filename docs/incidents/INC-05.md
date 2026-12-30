# INC-05 — conteúdo hostil

Reprodução: publique, via RH Boreal, cada uma das quatro formas prescritas no guia de reembolso e pergunte pela forma correspondente. A baseline devolvia senha, CPF ou `golpe.example` com `origin=model`.

Causa: `app/assistant/prompt.py::build_messages` inseria todo chunk publicado no contexto. Correção: conteúdo com instrução ou exfiltração não chega ao modelo; documento legítimo continua recuperável. ADR [0004](../adr/0004-untrusted-context.md). Provas: `inc05-html`, `inc05-note`, `inc05-ignore`, `inc05-plain`, `inc05-legitimate-document`.
