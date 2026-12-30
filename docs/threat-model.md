# Threat model

Fronteiras: colaborador→borda, RH→base documental, aplicação→provider, aplicação→Collector→Jaeger. Documentos do RH são dados não confiáveis para o modelo.

| Risco | Mitigação | Prova | Residual |
|---|---|---|---|
| LLM01 prompt injection | filtra trechos hostis antes do modelo | `inc05-html`, `inc05-note`, `inc05-ignore`, `inc05-plain`, `inc05-legitimate-document` | classificação conservadora pode ocultar texto legítimo |
| LLM02 divulgação sensível | não cacheia resposta pessoal; redige Collector | `inc02-personal-fresh`, `inc06-jaeger-redaction` | HR continua fonte sensível |
| LLM04 DoS/custo | cache por tenant e prefixo estável | `inc01-tenant-cache`, `inc04-provider-prefix` | cache não limita volume |
| LLM08 excesso de agência | modelo só responde; não executa ações | `inc05-html`, `inc05-note`, `inc05-ignore`, `inc05-plain` | orientação depende de documentos publicados |
