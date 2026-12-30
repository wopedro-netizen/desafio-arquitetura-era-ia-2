# INC-06 — PII na telemetria

Reprodução: faça a pergunta pessoal de férias e consulte `http://localhost:16686/api/traces?service=vereda-assistant&limit=500`. A baseline registrava pergunta, prompt e resposta, incluindo CPF/salário.

Causa: `app/assistant/main.py` capturava conteúdo incondicionalmente e `telemetry.py` exportava sem a fronteira do Collector. Correção: conteúdo condicionado a development, exportação via Collector e redação OTTL antes do Jaeger. ADR [0005](../adr/0005-collector.md). Prova: `inc06-jaeger-redaction`.
