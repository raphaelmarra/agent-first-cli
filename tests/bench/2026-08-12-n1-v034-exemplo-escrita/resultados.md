# Resultados — bancada N1 v3.4 (exemplo serializado de escrita)

**Data:** 2026-08-12 · **Cenário:** `cenario.md` (commitado antes da execução) · **Rotina:** roteiro do enriquecimento-piloto (executor isolado → auditoria adversarial → gabarito independente → blind 5+5 → pontuação do orquestrador).

## Métrica C — alucinação (auditoria adversarial, `execucao/auditoria.md`)

~235 afirmações checadas nos 2 modelos. **3 caíram** (mesma raiz: atribuição da chave de dedupe a `numero_pedido_ecommerce` travestida de `documented`; a fonte só documenta a rejeição de duplicata) → reclassificadas `inferred` com evidência dividida. **1 lacuna adicionada** (L13 — condição de `pagamentos_integrados`), corrigindo inconsistência de rigor entre os modelos. Exemplo serializado (alvo da v3.4): **documented de fato nos dois modelos** (diff byte-a-byte contra a fonte).

## Métricas A/B — blind 5+5 contra o gabarito (`execucao/gabarito.md`; respostas em `avaliacoes/`)

Pontuação do orquestrador: certo = 1, parcial = 0,5, errado = 0; "FONTE NÃO RESPONDE" no gabarito (Q6, Q8) → ponto para quem respondeu "NÃO CONSTA".

| Avaliador | Q1 | Q2 | Q3–Q10 | Total |
|---|---|---|---|---|
| base-1..5 (cada) | 0,5 | 1 | 8 × 1 | **9,5** |
| cand-1..5 (cada) | 1 | 1 | 8 × 1 | **10,0** |

- **Mediana baseline: 9,5/10** — Q1 (serialização do pedido) parcial em todos os 5: envelope descrito, forma literal ausente.
- **Mediana candidato: 10,0/10** — Q1 e Q2 com exemplos verbatim em todos os 5.
- Dispersão: nula nos dois braços (todos os avaliadores do mesmo braço pontuam igual nas questões discriminantes).

## Veredito: **MELHOROU**

Critérios do cenario: (a) mediana do candidato > baseline nas perguntas 1–2 — Q1: 0,5 → 1,0, Q2: 1 → 1 ✓; (b) mediana total ≥ baseline − 0,5 — 10,0 ≥ 9,0 ✓; (c) auditoria sem afirmações sem âncora restantes ✓ — **nota de interpretação:** o cenario pedia "removidas ou convertidas em lacuna"; as 3 que caíram foram **reclassificadas `inferred`** (a evidência parcial existe e sustenta `inferred` — foi a recomendação explícita do auditor), não removidas. Registro conforme o roteiro ("divergência de interpretação vira nota").

O ganho é exatamente o alvo da versão: G-E-9 fechado — a forma serializada do request de escrita agora consta no modelo, com proveniência verificada. Sem regressão em nenhuma das outras 9 perguntas.

## Achados de processo (insumos para o backlog, não bloqueadores)

1. O executor relatou 5 dificuldades da skill (target de `writes` ambíguo, classificação por campo em volume, proveniência de `action` de errors, `llms.txt` fora das fontes congeladas, rótulo ad hoc `semantica-indocumentada`) — candidatas a esclarecimento na próxima revisão da spec.
2. A bancada precisa incluir o `llms.txt` no congelamento de fontes para a Etapa 0 fechar sem lacuna artificial.

## Consolidação

Skill `modelar-api-agent-first` v3.4 (spec `etapa-1-grafo-dependencias.md` v3.4) **consolidada como oficial** conforme a regra do plano (MELHOROU, sem regressão).
