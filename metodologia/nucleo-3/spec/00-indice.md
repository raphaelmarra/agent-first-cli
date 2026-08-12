# Spec N3 v0 — Índice e decisões globais

> **Status: v0.1 (2026-08-12).** Auditoria de coerência aplicada (4 achados ALTOS corrigidos — `metodologia/auditorias/2026-08-12-auditoria-coerencia-spec-n3.md`). Validação final e consolidação ocorrem na bancada (`metodologia/ciclo-aperfeicoamento.md`). Base normativa: matriz de insumos (`metodologia/pesquisas/2026-08-12-nucleo3/matriz-insumos.md`) + Pesquisa F (`pesquisa-F1..F5-*.md`, 87 instruções candidatas) + pesquisas A–E. Decisões de arquitetura: ADR 0008.

## O que o N3 é

O núcleo que constrói e testa o CLI agent-first: um executável **determinístico** (toda decisão por tabela/dado, nunca pelo modelo LLM) que **interpreta em runtime** o ODG (N1) + o contrato da tarefa (N2) — contratos como dados, modelo botocore (decisão da pesquisa C, a formalizar em ADR na Fase 2).

## Entradas oficiais (insumos que o CLI consome)

1. `odg.yaml` produzido pelo pipeline do N1 (fonte única; Markdown é render — ADR 0004).
2. Contrato N2 v0.3.3 (referência: `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml`).
3. `metodologia/nucleo-2/formato/envelope.schema.json` v0.2 (envelope normativo de saída).

## Fatiamento v0 (decisão do pré-mortem — anti big-bang)

- **Núcleo (escopo da bancada v0):** vertical slice de UM comando de negócio (`criar-pedido` no caso Tiny) cobrindo: superfície mínima (comando + flags por slot + `--json` + `--agent`/`--non-interactive`), sessão com `--resume`, canal HITL (prévia → disposição), journal com crash→resume, transporte numerado, engine (FSM + guardas + ER default + ledger de idempotência + emissor de envelope), config/credenciais, mock dirigido pelo ODG, suíte de conformidade independente + bancada τ-style.
- **Extensões (v0.1+, fora da bancada v0):** linter de contrato N2 (INS-37), introspecção rica/completions (INS-36 parcial), export Arazzo, multi-comando/multi-contrato, codegen (otimização adiável), validação contra API real.

Todo requisito carrega tier `nucleo` ou `extensao`. Requisito de extensão não pode ser pré-condição de requisito de núcleo.

## Numeração e formato de requisito (regra da Pesquisa F4)

- ID único, estável, nunca reatribuído: `N3-R-<TAG>-<NN>`, TAG do bloco (ARQ, SUP, SES, PER, TRA, ENG, CFG, MCK, BAN).
- Todo requisito: enunciado no formato "DEVE/PODE" (RFC 2119), `origem:` (F#-n e/ou INS-nn da matriz), `tier:`, `verificacao:` (como se testa — assertion OASIS).
- **Instrução da pesquisa que não vira requisito numerado está perdida** (ciclo passo 2). Cada bloco termina com a lista das instruções F# consumidas e as descartadas (com motivo).
- RTM (matriz requisito↔teste) é gerada por script, nunca manual (F4). Bidirecional: nenhum requisito órfão, nenhum teste sem cláusula.

## Decisões globais (vale para todos os blocos)

1. **Determinismo do decisor:** o CLI nunca delega decisão ao LLM; o agente é cliente, não componente. Retry, ER, guardas e disposição HITL são tabelas/dados (contrato + `x-kind-table`).
2. **Stack candidata: Python 3** (pipeline do N1 já é Python; `.venv`, pytest e jsonschema já existem no repo). A formalizar em ADR na Fase 2 — blocos especificam comportamento, não código, mas assumem o ecossistema Python (Hypothesis, vcrpy/pytest-recording, jsonschema).
3. **Idempotência por escrita, não só por run:** o ledger nasce prevendo chave por operação de escrita (pivot E sub-pivots) — absorve a pendência da vNext do N2 sem exigir mudança de formato agora (`WF-<16 hex>` por run + sufixo por escrita).
4. **Envelope extensível por adição:** evolução do envelope é só aditiva (campos novos não quebram leitores); verificar `additionalProperties` do schema v0.2 e declarar a política no bloco ARQ.
5. **Lacuna se registra, não se inventa:** o que a API/doc não disser vira lacuna numerada do bloco (L-N3-*), nunca suposição.
6. **Veredito da bancada por rubrica:** 0–2 por cluster de requisitos + gates binários nos críticos (idempotência sob crash, envelope válido em 100% das saídas, resume funcional) — não veredito binário único.

## Blocos

| Arquivo | Bloco | TAG | Cobre (matriz) | Fontes principais |
|---|---|---|---|---|
| `01-arquitetura.md` | Arquitetura, componentes, política de compatibilidade do envelope | ARQ | INS-28 (parcial), decisões C | pesquisa C, D §0/§1, envelope.schema.json |
| `02-superficie.md` | Comandos, flags, slot→flag, modos não-interativos, exit codes, help | SUP | INS-28, 34, 35, 36 (núcleo) | pesquisa A, F1, matriz |
| `03-sessao-hitl.md` | id de run, `--resume`, prévia→disposição, bypass `--yes` por banda | SES | INS-29, 33 | pesquisa D §3/§4, F5, contrato v033 |
| `04-persistencia.md` | journal: formato, local, lock, GC, invariantes, fingerprint, ledger | PER | INS-30, 21 (chave por escrita) | pesquisa D, F2, F3 |
| `05-transporte.md` | classificação de resposta, backoff/jitter numerado, Retry-After, timeouts, replay | TRA | INS-31 | pesquisa D §2, F2 |
| `06-engine.md` | controlador FSM, guardas, ER scorer, retentar_com, emissor de envelope | ENG | INS-39 | pesquisa C §6.2, D §1, F2, F3, contrato v033 |
| `07-config-mock.md` | config/credenciais (CFG) + mock dirigido pelo ODG (MCK) | CFG/MCK | INS-32, 38 | pesquisa A (I21), F5, matriz |
| `08-bancada.md` | suíte de conformidade independente, RTM, harness τ-style, rubrica | BAN | INS-40, 41, 42 | pesquisa B, F1, F4, F5 |
| `09-extensoes.md` | tudo que fica de fora do v0 e por quê | — | INS-36/37 (parcial) | matriz §3.4 |
