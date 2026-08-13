# Resultado — smoke N1 v4.2

**Data:** 2026-08-13  
**Veredito:** `SMOKE_FAIL`

## Gates

| Gate | Resultado | Razão |
| --- | --- | --- |
| G1 — contrato | FAIL | `error_coverage_ok: true` contradiz o conteúdo |
| G2 — N1 | FAIL | 20 erros ausentes, 11 `unknown` sem gap, paginação incompleta e saturação não demonstrada |
| G3 — handoff | FAIL | `BLOCKED` é conservador, mas não foi saturado conforme a regra |
| G4 — N2 | NOT_RUN | G1 e G2 não autorizaram consumo |

## Síntese

A v4.2 preservou o core e os formatos e passou nos controles estruturais: dois parsers, round-trip, block style, schema embutido, IDs, refs e bijeção local entre `error_refs` e os contratos presentes.

O executor, porém, modelou somente `400` em quatro operações cujo Swagger citado documenta também `401`, `403`, `404`, `500` e `503`. A validação conferiu apenas os contratos já enumerados, não a igualdade entre a fonte documentada e o ODG. Também restaram 11 campos `unknown` sem gap, dois contratos de paginação sem campos/gap e duas passadas de saturação que omitiram cinco fontes visitadas.

## Decisão

Não executar N2 e não abrir N=5. Uma próxima candidata deve acrescentar verificações de igualdade de conjuntos, sem ampliar a metodologia:

- status documentados na evidência = sinais em outcomes = contratos em `errors[]`;
- todo `unknown` material = `gap_ref` não nulo;
- paginação declarada = campos completos ou gap;
- fronteira de saturação = todas as fontes ainda pertinentes, com exclusões justificadas.

Qualquer nova execução exige outra bancada.
