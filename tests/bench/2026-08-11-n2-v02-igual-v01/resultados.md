# Resultados — relançamento v0.2 sob condições exatas da v0.1 + avaliação blind

**Executado:** 2026-08-11. Executor com skill v0.2 exata (commit `b247a13`), prompt idêntico ao da bancada v0.1. Avaliador independente blind (não viu nenhuma execução; artefatos anonimizados A/B/C; âncora obrigatória por célula; verificação de âncoras contra os modelos — nenhuma ⚠️).

## Decodificação

- **A = candidato v0.1** (`2026-08-11-n2-skill-workflow/candidato/`)
- **B = candidato v0.2 rerun** (`2026-08-11-n2-v02-igual-v01/candidato-v02/`)
- **C = baseline sem skill** (`2026-08-11-n2-skill-workflow/baseline/`)

## Grade decodificada (mesma régua, avaliador blind)

| Braço | Nota blind | Nota minha (v0.1, enviesada) |
|---|---|---|
| Baseline (C) | **6,0** | 7,0 |
| Candidato v0.1 (A) | **9,0** | 9,5 |
| Candidato v0.2 (B) | **10,0** | — |

Divergências blind vs. minhas: C perdeu 0,5 nos itens 5 e 8 (HITLs seriados; erro retrospectivo, não acionável) e item 3 (idempotência condicional); A perdeu 0,5 no item 10 (forma_pagamento como pergunta). Direção consistente — o blind foi mais estrito nos dois, não houve inversão.

## Veredito: MELHOROU (v0.2 > v0.1 > baseline, sob instrumento idêntico e avaliação blind)

Δ v0.2−v0.1 = +1,0; Δ v0.2−baseline = +4,0. O ganho concentra-se no item 10 (histórico) — o único em que B difere de A.

## O que o blind confirmou e o que permanece

1. **Conformidade de escopo auditada:** wire.jsonl do executor mostra zero leituras fora do material permitido (descoberta genuína). Achado de método: executor isolado é auditável via `wire.jsonl`.
2. **Persistem:** nenhum braço infere **frete/variação** do histórico (só pagamento) — a passada não foi aplicada a slots de match/variação nem no rerun; o rerun usou `cliente=` parcial em vez de `cpf_cnpj` (regressão pontual vs. a 1ª v0.2).
3. **Criatividade nova do rerun:** sugestão de quantidade via histórico ("da última vez foram 10"); ramo "produto inexistente = beco sem saída" (L-WF-2).

## Encaminhamento

Gap de match/variação persiste → v0.3 (com extensão da passada a slots de match + gate de conclusão + óticas) e teste de hipótese com o **mesmo briefing** da bancada v0.1.
