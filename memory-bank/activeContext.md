# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-11 (sessão 3, fim — skill N2 v0.3.1 promovida a produção)

## Estado atual

**N1 funcional como MVP** (skill `modelar-api-agent-first` v3.3) e **N2 com skill oficial v0.3.1** (`projetar-workflow-agent-first`) — validada em série de bancadas com avaliação blind: baseline 6,0 → v0.1 9,0 → v0.2 10,0 → v0.3 11,5/12 → estresse v0.3.1 PASSOU. Estratégia vigente: **funcional primeiro, otimizar depois do E2E** — gaps de otimização no backlog (`metodologia/nucleo-1/proximas-etapas.md`).

## O que está pronto

- **N1:** skill v3.3 — links raw → modelos por endpoint (slots, match_role, default_source, risk, constraints, errors) + grafo + lacunas. E2E Tiny v2 (16 endpoints) em `tests/tiny/`.
- **N2:** skill v0.3.1 oficial — modelo → **contrato da tarefa em YAML** (fonte única, ADR 0004). Método: 4 passadas em óticas (escopo → criação → auditoria mecânica → estresse → coerência) + gate externo. Descobertas-chave validadas: estado no CLI (piso 1,38% multi-turn sem isso), confirmação única (terraform plan→apply), erro 2 canais + `retentar_com`, ER 3 bandas, idempotência emulada, passada de autonomia com prova de esgotamento.
- **Formato canônico N2:** `metodologia/nucleo-2/formato/` — contrato YAML + `envelope.schema.json` normativo (sucesso/erro_negocio/erro_protocolo/previa).
- **Inventário de tarefas (Passo 0 do N2):** tarefa = 1 pivot + fecho de leituras, com 3 emendas (pesquisa-K). Tiny: 5 tarefas-pivot + 6 stubs.
- **Contrato de referência:** `tests/bench/2026-08-11-n2-v031-estresse/candidato-v031/contrato-criar-pedido.v031.yaml`.
- **Processo:** ciclo de aperfeiçoamento com bancada blind reproduzível + auditoria de escopo via `wire.jsonl` (executor isolado é auditável).

## Evidências (bancadas, todas commitadas em `tests/bench/`)

- `2026-08-11-n2-skill-workflow/` — A/B v0.1: candidato 9,5 vs baseline 7,0 (INCONCLUSIVO; skill ganha nos arquiteturais)
- `2026-08-11-n2-passada-autonomia/` — hipótese passada de autonomia: VALIDADA
- `2026-08-11-n2-v02-igual-v01/` — rerun v0.2 + blind 3 artefatos: v0.2 10,0 / v0.1 9,0 / baseline 6,0 (MELHOROU) + auditoria de warnings (52%)
- `2026-08-11-n2-v03-mesmo-briefing/` — v0.3: 11,5/12 blind, item variação/frete FECHOU
- `2026-08-11-n2-v031-estresse/` — v0.3.1: PASSOU (parse gate + varredura 73 lacunas; auditoria do orquestrador)

## Pendências conhecidas

- **v0.3.1→v0.4 (backlog):** 3 lacunas ainda escaparam da varredura na v0.3 (L-INC-2, L-OBP-2, L-OBPR-1 — mapeadas na v0.3.1); variação por filtro parcial vs blocking-key (regressão pontual do rerun); linter determinístico do contrato (N3).
- **N1:** segunda API (Meli/Inter) com skill v3.3 sem adaptar passos — critério de "funcional".
- **N3:** CLI simulado a partir do contrato + bancada 0.8B (`tests/bench/2026-08-11-n2-workflow-piloto/cenario.md` já desenhado).
- **Artefatos fora da estrutura:** `pipeline/`, `tests_pipeline/`, `casos/tiny/odg/` (pipeline pausado do N1) — decisão pendente do Gouve.
- **Postmortems:** 0001 (skill single-endpoint), 0002 (regra sem procedimento). Lição-mãe: regra sem procedimento verificável não executa.

## Próximo passo

Abrir o **N3** (construir CLI simulado a partir do contrato YAML de referência) ou rodar a **segunda API do N1** em paralelo — decisão do Gouve.
