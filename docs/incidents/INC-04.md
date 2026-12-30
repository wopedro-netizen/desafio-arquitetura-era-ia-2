# INC-04 — custo sem erro

Reprodução: `POST localhost:8090/admin/reset`, duas perguntas distintas ao modelo e `GET /admin/calls?last=10`. Na baseline a segunda answer tinha `cached_tokens=0`.

Causa: `app/assistant/prompt.py::system_prompt` iniciava o prefixo com data/hora dinâmica. Correção: manual estático como prefixo e data/hora depois da pergunta. ADR [0003](../adr/0003-stable-prefix.md). Prova: `inc04-provider-prefix`.
