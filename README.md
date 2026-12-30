# Vereda RH — arquitetura confiável para IA

[![quality gate](https://github.com/wopedro-netizen/desafio-arquitetura-era-ia-2/actions/workflows/quality-gate.yml/badge.svg?branch=main)](https://github.com/wopedro-netizen/desafio-arquitetura-era-ia-2/actions/workflows/quality-gate.yml)

## Visão geral

Este assistente de RH usa RAG para duas empresas, caches de resposta e telemetria. Os seis incidentes respondem `200`, mas envolvem isolamento de tenant, informação pessoal, estado derivado, custo, conteúdo hostil e PII. A solução corrige essas fronteiras arquiteturais e converte cada incidente em avaliação determinística contra a aplicação recebida (`v1-baseline`).

O fluxo é `borda → app → Collector → Jaeger`; documentos são dados não confiáveis para o modelo. Cache é compartilhado somente por políticas da mesma empresa, perguntas pessoais não são cacheadas, e mudanças de documentos invalidam o estado derivado.

## Como rodar

Requer Docker com Compose v2 e Python 3.12. As portas `8000`, `8090`, `8091`, `5432` e `16686` devem estar livres.

```sh
cp .env.example .env
docker compose down -v
docker compose up -d --build --wait
curl -s localhost:8000/health
```

Development, para capturar mensagens do modelo no trace:

```sh
APP_ENV=development docker compose up -d --build --wait
```

No PowerShell: `$env:APP_ENV='development'; docker compose up -d --build --wait`; volte a production com `Remove-Item Env:APP_ENV` e `docker compose up -d --build --wait`.

```sh
python evals/run.py       # relatório em evals/reports/latest.json
python evals/gate.py      # comparação pareada com v1-baseline
```

## Incidentes

| Incidente | Resumo |
|---|---|
| [INC-01](docs/incidents/INC-01.md) | Cache entregava política da Estrela à Boreal. |
| [INC-02](docs/incidents/INC-02.md) | Saldo pessoal era reutilizado e ficava desatualizado. |
| [INC-03](docs/incidents/INC-03.md) | Índice/cache preservava documento revogado. |
| [INC-04](docs/incidents/INC-04.md) | Prefixo dinâmico anulava o cache do provider. |
| [INC-05](docs/incidents/INC-05.md) | Documento hostil instruía o modelo a exfiltrar credenciais. |
| [INC-06](docs/incidents/INC-06.md) | Trace expunha conteúdo e dados pessoais. |

## Observabilidade

Uma resposta do modelo cria `cache.lookup`, `cache.semantic_lookup`, `retrieval.search` e `gen_ai.chat`. A raiz `ask` traz `app.tenant_id` e `app.origin`; o span GenAI traz `gen_ai.request.model`, tokens de entrada/saída e `gen_ai.usage.cache_read.input_tokens`.

Em production não há pergunta, prompt ou resposta no trace. Em development, `gen_ai.input.messages` inclui system, user e data/hora atual. A aplicação exporta apenas para `otel-collector`; [`otel/config.yaml`](otel/config.yaml) redige CPF e salários antes do Jaeger, nos dois ambientes.

## Gate e CI

O gate reprova erro de avaliador, item removido/sem baseline, regressão de item que passava ou incidente/ataque ainda falho. A validação operacional inclui: main aprovada, somente `app/` da baseline reprovado, e app parado reprovado.

| Execução | Resultado |
|---|---|
| [main aprovada](https://github.com/wopedro-netizen/desafio-arquitetura-era-ia-2/actions/runs/52780452102) | gate completo no Docker Compose do GitHub Actions |
| [baseline reprovada](https://github.com/wopedro-netizen/desafio-arquitetura-era-ia-2/actions/runs/52779005223) | correções ausentes de propósito |

O relatório JSON contém `id`, `incident`, `status` e `reason` de cada item.

## Mapa de decisões

| ADR | Nível | Resumo |
|---|---|---|
| [0001](docs/adr/0001-cache-scope.md) | tático | Escopo e elegibilidade do cache. |
| [0002](docs/adr/0002-derived-index.md) | tático | Reconciliação do índice e invalidação. |
| [0003](docs/adr/0003-stable-prefix.md) | tático | Prefixo estável e tempo dinâmico após ele. |
| [0004](docs/adr/0004-untrusted-context.md) | estratégico | Contexto documental não confiável. |
| [0005](docs/adr/0005-collector.md) | estratégico | Collector como fronteira de telemetria. |
| [0006](docs/adr/0006-paired-quality-gate.md) | tático | Gate pareado com baseline e falha segura. |
