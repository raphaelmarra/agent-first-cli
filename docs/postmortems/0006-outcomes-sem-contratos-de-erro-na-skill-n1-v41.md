# Postmortem 0006: outcomes sem contratos de erro na N1 v4.1

**Data:** 2026-08-13  
**Severidade:** média  
**Status:** aberto  
**Projeto:** CLI AGENT-FIRST

## Resumo

O smoke N=1 confirmou a correção do YAML, mas reprovou a conformidade semântica. O executor agregou seis status no outcome e detalhou somente um em `errors[]`.

## Causa-raiz

A skill exigia outcomes e contratos de erro, mas não explicitava a cardinalidade entre eles. O executor interpretou o outcome agregado como cobertura suficiente. Faltou uma regra verificável: cada sinal/status documentado precisa de contrato próprio ou gap explícito.

## O que foi bem

- A correção de serialização passou em dois parsers e no round-trip.
- O smoke N=1 evitou o custo de uma nova rodada N=5 defeituosa.
- O `BLOCKED` foi factual, saturado e acionável.

## Ações

- [ ] Exigir equivalência entre sinais de erro documentados e `errors[]` — responsável: projeto — antes do próximo smoke.
- [ ] Preservar integralmente core e formatos ao simplificar a redação — responsável: projeto — antes do próximo smoke.
- [ ] Rodar outro smoke N=1 antes da bancada N=5 — responsável: projeto — após a nova candidata.

## Critério de fechamento

Novo smoke com G1, G2 e G3 aprovados e G4 executado conforme o handoff.
