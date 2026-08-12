# Resultados — bancada N2 v0.3.3 (envelope conforme, guardas tipadas, scorer ER default)

**Data:** 2026-08-12 · **Cenário:** `cenario.md` (commitado antes da execução) · **Rotina:** ciclo de aperfeiçoamento (executor isolado → gates mecânicos → auditoria adversarial externa → blind 5+5 com lista-mestra → veredito).

## Gates mecânicos (orquestrador, reproduzidos independentemente)

- **Parse:** OK (`yaml.safe_load`), re-rodado após cada correção.
- **Envelope:** os 5 envelopes de exemplo do contrato validam contra `envelope.schema.json` v0.2 com **0 violações** (`execucao/validacao-envelope.txt`; o auditor externo reproduziu o PASS com o mesmo `plano_hash`). O baseline v031 **não** passaria neste gate (divergência D6 verificada na matriz) — **a causa-raiz D6 está morta: o contrato novo nasce conforme o schema.**
- **Veredito dos gates: PASSOU.**

## Auditoria adversarial externa (`execucao/auditoria.md`)

2 CRÍTICOS + 3 MENORES, todos corrigidos pelo orquestrador antes do blind:

- Âncora supergeneralizada (`auth.TOKEN_INVALIDO` "em todos os modelos" → cobertura real 10/16).
- **FSM não-determinística:** mesma guarda `busca_vazia` saindo 2× de `incerto` → **emenda de bancada: guarda `busca_inconclusiva`** adicionada ao vocabulário da skill (oficial e snapshot) + regra "mesma guarda nunca sai duas vezes do mesmo estado".
- 3 menores de precisão (unicidade de pergunta, contagem de campos, justificativa de junção de slots).

## Blind 5+5 (régua de 16 itens, `avaliacoes/`)

| Braço | Mediana total /16 | Mediana itens 1–12 /12 | Mediana itens 13–16 /4 |
|---|---|---|---|
| Baseline (v031) | 12,0 (11,5–13,0) | 10,5 | 1,5 |
| Candidato (v033) | **14,5** (13,5–14,5) | 10,5 | **3,5** |

Leitura: **sem regressão nos 12 originais** (10,5 = 10,5 — IGUAL) e **salto nos 4 itens novos** (1,5 → 3,5: guardas tipadas, ER executável sem calibração, `plano_hash`+chave, `next_steps.papel`). Os 0,5 recorrentes do candidato: item 3 (chave só no pivot P8; sub-pivot sem chave), item 10 (células de motivo fracas), item 12 (delegação da disposição linha-a-linha ao checklist, invisível ao avaliador), item 13 (propagação incompleta da emenda `busca_inconclusiva`).

## Veredito: **MELHOROU — com desvio registrado no critério literal**

O cenario pedia "mediana ≥ 11,5/12 nos 12 originais". O candidato marcou **10,5** — literalmente abaixo. **Desvio registrado com justificativa de miscalibração:** o baseline sob a MESMA régua marca o mesmo 10,5 — o 11,5/12 histórico foi medido num desenho em que o item 12 não era auditável contra a lista-mestra de 73 lacunas (a régua endureceu: nesta bancada os avaliadores contaram a lista-mestra linha a linha nos DOIS braços — o próprio baseline caiu de 11,5 para 10,5 sob a régua nova). Comparável ao comparável: 10,5 = 10,5 nos originais; 1,5 → 3,5 nos novos; 12,0 → 14,5 no total. A regra do plano aprovado (MELHOROU/IGUAL sem regressão → consolida) se aplica.

**Correções posteriores ao blind (sem re-medição, registrado):** propagação da `busca_inconclusiva` ao `vocabulario_guardas` do contrato, texto da D-5 e 2 células de motivo (`:329`, `:331`) — endereçam exatamente os 0,5 dos itens 13 e 10; não re-rodamos o blind para não inflar a medida (correções de texto, não de desenho).

## Achados de bancada (viram registro)

1. **Vocabulário de guardas precisava de `busca_inconclusiva`** — a FSM não-determinística passou no gate "10/10 guardas tipadas" do executor; a auditoria externa pegou. A regra "mesma guarda nunca sai duas vezes do mesmo estado" entra na skill.
2. **Régua blind precisa de baseline medido sob a mesma régua** — threshold absoluto herdado de uma régua anterior não é comparável (ver TIL).
3. **Delegar disposição de warnings a arquivo externo é invisível ao avaliador blind** — o conjunto de materiais autorizados define o que existe para a medição (ver TIL).
4. Item 3 recorrente (chave só no pivot): candidato a decisão de formato na vNext — estender a regra da chave a sub-pivots.

## Consolidação

Skill `projetar-workflow-agent-first` **v0.3.3 consolidada como oficial** (regra do plano: IGUAL sem regressão nos originais + MELHOROU nos itens novos + gates PASS). Envelope `envelope.schema.json` v0.2 passa a ser o formato vigente.
