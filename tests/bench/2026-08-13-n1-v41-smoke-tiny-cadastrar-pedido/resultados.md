# Resultado — smoke N1 v4.1

**Data:** 2026-08-13  
**Veredito:** `SMOKE_FAIL`

## Resultado

| Gate | Resultado |
| --- | --- |
| G1 — serialização e contrato | PASS |
| G2 — conformidade N1 | FAIL |
| G3 — handoff honesto | PASS |
| G4 — consumo N2 | NOT_RUN |

A v4.1 eliminou a falha sistêmica de YAML da v4.0. O arquivo passou em PyYAML e ruamel.yaml, preservou strings no round-trip, não criou chaves inesperadas e manteve IDs e refs íntegros.

O smoke falhou porque cada operação declarou seis status documentados no outcome, mas modelou somente um objeto em `errors[]`. O gap existente cobria ações corretivas desconhecidas; não cobria os contratos ausentes de sinal, condição e ação.

O `BLOCKED` foi considerado factual, saturado e legítimo. Isso não compensa `CONFORMIDADE_N1=FAIL`, e por isso o N2 não foi executado.

## Decisão

Não abrir a bancada N=5. Criar nova candidata preservando o core e o formato, com equivalência obrigatória entre outcomes de erro documentados e contratos `errors[]`; depois executar outro smoke N=1 em diretório novo.

## Limitação

O auditor leu `memory-bank/activeContext.md` por exigência do `AGENTS.md`. Não o usou como evidência. O executor N1 permaneceu isolado conforme o cenário.
