# INC-06 — PII nos traces
Baseline: a pergunta de férias produzia atributos `app.question`, prompt e resposta com CPF/salário no Jaeger. Causa: `main.py` capturava conteúdo sempre e exportava direto. Correção: [ADR 0005](../adr/0005-collector.md); prova `inc06-telemetry` e inspeção Jaeger.
