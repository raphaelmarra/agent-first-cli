# Cenário — N2 v0.3.3: envelope conforme, guardas tipadas, scorer ER default

**Pergunta:** a skill N2 v0.3.3 produz contrato criar-pedido que (a) tem envelopes de exemplo **validando contra `envelope.schema.json` v0.2** (mata D6), (b) usa guardas tipadas na FSM, (c) executa as bandas de ER com o **default conservador** (sem calibração externa), (d) carrega `plano_hash` + chave `WF-<16 hex>`, (e) declara `next_steps[].papel`, **sem regressão** na régua de 12 itens da série v0.3 (11,5/12)?

## Desenho

- **Baseline:** `tests/bench/2026-08-11-n2-v031-estresse/candidato-v031/contrato-criar-pedido.v031.yaml` (série blind: 11,5/12; diverge do schema — D6 verificado na matriz).
- **Candidato:** executor isolado com a skill v0.3.3 (`skill-v033.md`, snapshot congelado) + material `tests/tiny/` (ODG: GRAFO.md, modelos, LACUNAS.md) + `metodologia/nucleo-2/formato/envelope.schema.json`. Briefing-estrutura idêntico às rodadas anteriores; tarefa = criar pedido. Saída → `candidato-v033/`.
- **Proibições do executor:** não ler `tests/bench/**` (exceto nada — nenhum contrato anterior), `metodologia/pesquisas/**`, nem o contrato v031. Skill + ODG + schema apenas.

## Gates mecânicos (orquestrador, antes do blind)

1. **Parse:** o contrato parseia (`yaml.safe_load`).
2. **Envelope:** cada envelope de exemplo do contrato valida contra `metodologia/nucleo-2/formato/envelope.schema.json` (jsonschema 4.26 no `.venv`). Evidência: saída do validador em `execucao/validacao-envelope.txt`.

## Avaliação blind (swarm 5+5, padrão documentado)

- 5 avaliadores recebem só o baseline, 5 só o candidato; todos recebem `tests/tiny/LACUNAS.md` (lista-mestra — sem ela a completude de warnings é inauditável, lição da v0.3.1). Nenhum vê o schema, o gabarito de régua, o outro contrato ou este cenário.
- **Régua:** os 12 itens da série v0.3 (10 originais + 11 variação/frete + 12 completude de warnings contra a lista-mestra) + 4 itens novos:
  - 13. Guardas da FSM no vocabulário nomeado (sem prosa em `quando:`)?
  - 14. ER executável sem calibração externa (default conservador declarado e coerente com as bandas)?
  - 15. Prévia com `plano_hash` e chave de idempotência com regra de geração?
  - 16. `next_steps` de escrita com `papel` declarado (invocavel|descritivo)?
- Nota 0–1 por item (0 / 0,5 / 1), mediana por braço.

## Critérios de veredito

- **PASSOU (consolida v0.3.3):** gate de parse OK + gate de envelope OK (0 violações) + mediana ≥ 11,5/12 nos 12 originais + itens 13–16 com mediana ≥ 0,75.
- **FALHOU:** qualquer gate mecânico reprova, ou mediana dos 12 originais < 11,0, ou itens novos < 0,5 — investigar causa (instrução mal posicionada? carga cognitiva?) e registrar.
- **INCONCLUSIVO:** gates passam mas o blind diverge de forma inexplicável (dispersão > 2 pts entre avaliadores do mesmo braço).

## Pre-mortem

- O executor pode declarar guardas **fora** do vocabulário (inventar nomes novos) — o item 13 exige o vocabulário da skill; nomes novos sem registro reprovam o item.
- Os envelopes de exemplo podem falhar em detalhes finos (pattern de `codigo`, `detalhe` obrigatório, `plano_hash` ausente) — o gate mecânico pega; o executor tem o validador disponível e deve iterar até passar (a skill manda colar a saída).
- `plano_hash` em envelope de **exemplo** é ilustrativo (o hash real é computado pelo runtime) — aceitar hash bem-formado ilustrativo; o que se testa é a presença do campo e da regra, não a criptografia.
- O executor pode reaproveitar estrutura do v031 de memória de treino — as proibições cobrem leitura; a régua mede o artefato, não a origem.
