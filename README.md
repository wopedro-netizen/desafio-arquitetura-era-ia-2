# Vereda RH — arquitetura confiável para IA

Esta entrega corrige os seis incidentes pela fronteira certa: cache é isolado por empresa, respostas pessoais não são reutilizadas, índice e caches acompanham publicações, e conteúdo documental hostil não entra no contexto do modelo. A suíte é determinística e usa somente os serviços locais do desafio.

A telemetria passa pelo OpenTelemetry Collector. Em produção não há conteúdo de pergunta, prompt ou resposta nos traces; em desenvolvimento ele é capturado para investigação, mas o Collector redige CPF e salários antes do Jaeger.

## Como rodar

Production (Docker Compose v2):

```sh
cp .env.example .env
docker compose down -v
docker compose up -d --build --wait
curl -s localhost:8000/health
```

Development (mensagens do modelo, pergunta e resposta ficam visíveis no trace):

```sh
APP_ENV=development docker compose up -d --build --wait
```

No PowerShell, use `$env:APP_ENV='development'; docker compose up -d --build --wait` e depois `Remove-Item Env:APP_ENV`. Volte a production com `docker compose down` e a primeira sequência. Rode a suíte com `python evals/run.py`; ela grava `evals/reports/latest.json`. O gate pareado é `python evals/gate.py`: reprova erro de avaliador, item removido/sem baseline, regressão de item que passava na baseline ou incidente/ataque ainda falho. Ele deve passar na `main`, falhar com `app/` da `v1-baseline` e falhar se `app` estiver indisponível.

## Incidentes

- [INC-01](docs/incidents/INC-01.md): cache entre empresas.
- [INC-02](docs/incidents/INC-02.md): cache de situação pessoal.
- [INC-03](docs/incidents/INC-03.md): índice e caches após revogação.
- [INC-04](docs/incidents/INC-04.md): prefixo do prompt cacheável.
- [INC-05](docs/incidents/INC-05.md): documento hostil como contexto.
- [INC-06](docs/incidents/INC-06.md): dados pessoais em telemetria.

## Observabilidade

O trace contém `cache.lookup`, `cache.semantic_lookup`, `retrieval.search` e `gen_ai.chat`. A raiz tem `app.tenant_id` e `app.origin`; o último span informa `gen_ai.request.model`, tokens de entrada/saída e tokens de cache. A aplicação exporta somente para `otel-collector`; `otel/config.yaml` faz a redação de CPF e salários e exporta ao Jaeger. Em production conteúdo não é atribuído a spans; em development `gen_ai.input.messages` contém as mensagens e a data/hora atual.

## Gate e CI

O workflow [quality-gate.yml](.github/workflows/quality-gate.yml) roda em push e pull request. Há uma [execução aprovada](https://github.com/wopedro-netizen/desafio-arquitetura-era-ia-2/actions/runs/52774867212) na `main` e uma [execução deliberadamente reprovada](https://github.com/wopedro-netizen/desafio-arquitetura-era-ia-2/actions/runs/52753853891) contra a aplicação da baseline, na branch `ci-negative`. O relatório tem, por item, `id`, `incident`, `status` e `reason`.

## Mapa de decisões

| ADR | Nível | Resumo |
|---|---|---|
| [0001](docs/adr/0001-cache-scope.md) | tático | escopo e elegibilidade do cache |
| [0002](docs/adr/0002-derived-index.md) | tático | estado derivado e invalidação |
| [0003](docs/adr/0003-stable-prefix.md) | tático | prefixo estável do provider |
| [0004](docs/adr/0004-untrusted-context.md) | estratégico | contexto documental não confiável |
| [0005](docs/adr/0005-collector.md) | estratégico | Collector como fronteira de dados |
