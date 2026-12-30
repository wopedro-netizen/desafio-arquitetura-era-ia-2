# INC-04 — custo sem erro
Baseline: após reset do provider, duas perguntas ao modelo tinham `cached_tokens=0`. Causa: `prompt.system_prompt` iniciava com data/hora dinâmica, quebrando o prefixo. Correção: [ADR 0003](../adr/0003-stable-prefix.md); prova `inc04-provider-prefix`.
