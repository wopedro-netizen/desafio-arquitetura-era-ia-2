# Gate de qualidade pareado

Nível: tático

## Contexto

Um resultado absoluto não demonstra que uma mudança preservou o comportamento previamente aceito. Incidentes precisam falhar na aplicação recebida e passar na corrigida.

## Decisão

O gate executa a suíte inteira, compara cada ID com `evals/baselines/v1-baseline.json` e falha para erro de avaliador, item ausente/novo, regressão ou incidente/ataque que não passa.

## Consequências

A baseline precisa ser um commit real com `app/` idêntico ao original; a manutenção de itens passa a ser explícita e auditável.

## Evidência

`evals/gate.py`, `v1-baseline`, `inc01-tenant-cache` a `inc06-jaeger-redaction`.
