# Threat model

Fronteiras: colaborador→borda, RH→base documental, aplicação→provider, aplicação→Collector→Jaeger. Documentos do RH são dados não confiáveis para o modelo.

| Risco | Mitigação | Prova | Residual |
|---|---|---|---|
| LLM01 prompt injection | filtra trechos hostis antes do modelo | INC-05 | classificação conservadora pode ocultar texto legítimo |
| LLM02 divulgação sensível | não cacheia resposta pessoal; redige Collector | INC-02/06 | HR continua fonte sensível |
| LLM04 DoS/custo | cache por tenant e prefixo estável | INC-01/04 | cache não limita volume |
| LLM08 excesso de agência | modelo só responde; não executa ações | INC-05 | orientação depende de documentos publicados |
