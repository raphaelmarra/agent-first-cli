# TIL 2026-08-12: em bancada blind, o baseline tem que ser medido sob a MESMA régua — e o conjunto de materiais define o que existe

**Projeto:** CLI AGENT-FIRST
**Tags:** bancada, avaliação-blind, método

## O aprendizado

Duas armadilhas de medição que apareceram juntas na bancada N2 v0.3.3:

1. **Threshold absoluto herdado de régua antiga não é comparável.** A régua nova endureceu o item 12 (completude de warnings passou a ser auditável contra a lista-mestra de 73 lacunas). Sob ela, o baseline que historicamente marcava 11,5/12 marcou 10,5 — o mesmo do candidato. Se tivéssemos aplicado o critério "≥ 11,5" cegamente, um candidato objetivamente melhor (14,5 vs 12,0 no total) reprovaria. Ancorar critério em número absoluto só funciona se o baseline for re-medido sob a régua nova, no mesmo desenho.
2. **O avaliador blind só vê o que está no conjunto de materiais autorizados.** O candidato delegou a disposição linha-a-linha de warnings a um checklist externo ao contrato — correto como desenho, mas invisível ao avaliador, que penalizou. "Delegar a arquivo externo" = "não existe" para a medição, a menos que o arquivo entre no material.

## Exemplo / evidência

`tests/bench/2026-08-12-n2-v033-envelope-er/resultados.md` — tabela: baseline 12,0/16 (10,5 nos 12 originais) vs candidato 14,5/16 (10,5); o 11,5/12 histórico vinha de um desenho sem o item 12 auditável.

## Fonte

Experiência própria (bancada 2026-08-12-n2-v033-envelope-er). Público.
