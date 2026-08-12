# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-12 (N3: spec v0.1 oficial + piloto de implementação em andamento)

## O que é o projeto

Meta-framework que transforma qualquer API raw em CLI agent-first (ADR 0001: o produto é o meta-framework, não os CLIs; ADR 0002: indutivo — casos primeiro). Macroestrutura em 3 núcleos (ADR 0006).

## Estado dos núcleos

- **N1 — Modelo da API: v3.4 oficial, consolidada.** Spec `metodologia/nucleo-1/etapa-1-grafo-dependencias.md` + skill `skills/modelar-api-agent-first/`. Validada em bancada (`tests/bench/2026-08-12-n1-v034-exemplo-escrita/` — MELHOROU, mediana 9,5→10,0). Entrega: `odg.yaml` via pipeline (`pipeline/`), exemplo serializado em escrita, `papel` nativo, risco binário (ADR 0007). Backlog: `metodologia/nucleo-1/proximas-etapas.md`.
- **N2 — Workflow do agente: v0.3.3 oficial, consolidada.** Skill `skills/projetar-workflow-agent-first/` + `metodologia/nucleo-2/formato/envelope.schema.json` v0.2 (dry_run, x-kind-table kind→exit_code, plano_hash, chave `WF-<16 hex>`, next_steps.papel). Validada em bancada (`tests/bench/2026-08-12-n2-v033-envelope-er/` — MELHOROU, 12,0→14,5; desvio de critério por miscalibração registrado, aceito pelo Gouve). Contrato de referência: `candidato-v033/contrato-criar-pedido.v033.yaml`.
- **N3 — Construir e testar: spec v0.1 oficial, piloto em andamento.** Spec em `metodologia/nucleo-3/spec/` (10 arquivos, 152 requisitos N3-R-* numerados, tier nucleo/extensao, rastreio das 87 instruções da Pesquisa F). Auditoria de coerência aplicada — 4 achados ALTOS corrigidos (evidência: `metodologia/auditorias/2026-08-12-auditoria-coerencia-spec-n3.md`). ADR 0008 (interpretação em runtime, stack Python, journal JSONL, fatiamento).

## O que foi feito nesta sessão (2026-08-12)

1. Estudo N3 (5 pesquisas A–E + matriz de 42 insumos) → fechamento dos gaps N1 (v3.4) e N2 (v0.3.3 + envelope v0.2) com 2 bancadas MELHOROU (commits até `0d4f57b`).
2. Pré-mortem do plano N3 (10 modos de falha) → plano v2 aprovado.
3. Pesquisa F (métodos de verificação) em 5 frentes paralelas → 87 instruções candidatas N3-R (`metodologia/pesquisas/2026-08-12-nucleo3/pesquisa-F1..F5-*.md`, commit `7623070`).
4. Spec N3 v0.1 redigida em 9 blocos + índice (swarm de 8 redatores), auditada, corrigida (commits `f08952e`, `f6a1c0d`); ADR 0008 (`431e50f`).
5. Descoberta: `casos/tiny/odg/odg.yaml` JÁ EXISTE (197 nós, pipeline 2026-08-11) — mas é estrutural; metadados enriquecidos vivem em `tests/tiny/modelos/` (lacuna L-N3-MCK-3 atualizada).
6. Bancada do piloto: `tests/bench/2026-08-12-n3-v01-cli-tiny/cenario.md` commitado antes da execução (`36bfb10`).

## Em andamento AGORA

**Piloto N3 v0.1:** subagente executor isolado implementando o núcleo do CLI em `cli/` (vertical slice `criar-pedido`, Python, mock dirigido pelo ODG, sem rede real). **Retomada em sessão nova:** subagentes não sobrevivem à sessão — se `cli/` não existir ou estiver incompleto/sem `RELATORIO-EXECUTOR.md`, re-despachar o executor com o briefing da seção "Candidato" de `tests/bench/2026-08-12-n3-v01-cli-tiny/cenario.md`. Com o CLI pronto: **a verificação NÃO foi executada (decisão do Gouve, budget de token) — o protocolo completo está salvo em `tests/bench/2026-08-12-n3-v01-cli-tiny/verificacao.md`** (3 gates binários + 6 cenários τ-style + rubrica); executá-lo e então gravar `resultados.md` com o veredito → consolidação.

**Desvio de token (registrado):** suíte de conformidade independente ADIADA por falta de budget; verificação dos gates pelo coordenador. Fazer a suíte completa quando houver budget (requisito BAN-01 segue pendente de instanciação).

## O que precisa ser feito (backlog ordenado)

1. **Concluir o piloto N3** (verificação → veredito → consolidação + registros TIL/ADR/postmortem conforme gatilhos).
2. **Suíte de conformidade independente** da spec N3 (adiada por token).
3. **N2 vNext:** idempotência em sub-pivots, `nextCommand` invocável, `suggestions[]`, outcome `blocked` (informados pelo piloto N3).
4. **N1:** segunda API (Meli/Inter) com skill v3.4; enriquecimento do `odg.yaml` do pipeline com metadados v3.1 (erros/constraints — hoje só em Markdown de `tests/tiny/`).
5. **Decisões pendentes do Gouve:** artefatos fora da estrutura (`pipeline/`, `tests_pipeline/`, `casos/tiny/odg/`); credencial Tiny para validação dinâmica.

## Regras-mãe

Ciclo de aperfeicoamento obrigatório (`metodologia/ciclo-aperfeicoamento.md`); cenario.md commitado antes de rodar; lacuna se registra, não se inventa; Markdown de domínio é render (nunca editar à mão); casos em `casos/` são evidência datada; Conventional Commits; prefixar git com `rtk`. Postmortems 0001/0002 — lição-mãe: regra sem procedimento verificável não executa.
