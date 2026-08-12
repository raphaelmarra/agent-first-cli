# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-12 (N3 em execução — Pesquisa F concluída; Fase 1 = spec v0)

## N3 — plano v2 aprovado (2026-08-12)

Plano de 6 fases para o N3 v0 (aprovado pelo Gouve após pré-mortem): **0** Pesquisa F (métodos de verificação) → **1** spec v0 fatiada (núcleo mínimo + extensões adiáveis) → **2** ADRs (stack, journal, transporte, fatiamento) → **3** bancada: gerar `odg.yaml` do Tiny via pipeline (artefato novo, não migração) + `cenario.md` commitado antes de codar + suíte de conformidade por agente independente → **4** executor isolado implementa o núcleo (vertical slice: `criar-pedido` Tiny) → **5** verificação (suíte indep. + fault injection + replay + auditoria adversarial) → **6** veredito por rubrica + consolidação.

**Pré-mortem (10 modos de falha — a embutir no cenario.md da Fase 3):** os 3 graves corrigidos no plano: (1) Tiny não tem `odg.yaml` — gerar via pipeline antes da bancada; (2) quem implementa não escreve a suíte que o avalia — suíte independente derivada da spec; (3) big-bang — spec fatiada, bancada v0 cobre só o núcleo. Médios: requisito sem ID não entra (N3-R-xxx); stack é decisão explícita + ADR (candidato Python); replay exige transporte gravado (VCR) + fault injection por enumeração de crash points; HITL na bancada = disposições scriptadas; política de extensão do envelope verificada contra o schema v0.2; veredito por rubrica 0–2 + gates binários nos críticos; executor com inputs permitidos/proibidos declarados (não lê pesquisas/memory-bank).

**Pesquisa F concluída** (commit 7623070): `metodologia/pesquisas/2026-08-12-nucleo3/pesquisa-F1..F5-*.md` — 87 instruções candidatas N3-R, 21 lacunas. Achados-mãe: gate de runtime validando envelope contra schema; meta-testes 100% da árvore de comandos; goldens com comparação semântica; suíte de conformidade versionada estilo test262; invariantes do journal como `@invariant()` Hypothesis; crash testing = enumeração exaustiva de crash points (SQLite/CrashMonkey), sem chaos-monkey; DST mínimo = IO injetado + seed logado (não construir simulador); cobertura da engine ≠ cobertura da FSM (0/1-Switch sobre o grafo do contrato); RTM bidirecional gerada por script (OASIS Test Assertions); harness τ²-bench (estado fresco por fixture, hash canônico do banco inteiro, juiz LLM proibido no gate). Lacunas notáveis: HITL scriptado não existe na literatura (contribuição potencial do projeto); stateful testing de subprocessos que morrem é desenho nosso.

## Estado atual

**N1 v3.4 oficial** (skill `modelar-api-agent-first`) e **N2 v0.3.3 oficial** (skill `projetar-workflow-agent-first`) + **envelope.schema.json v0.2** (formato normativo reconciliado). **N3 com base teórica consolidada** (`metodologia/pesquisas/2026-08-12-nucleo3/` + `matriz-insumos.md`), pronto para a spec.

Trajetória do dia: estudo N3 em 5 frentes + matriz de 42 insumos verificados (veredito: camada de decisão completa; faltava a camada de máquina + 3 buracos no N1 + 8 no N2) → plano aprovado → ADR 0007 (validação híbrida nativo/emulado + divisão de risco N1 binário/N2 bandas) → envelope v0.2 (dry_run, x-kind-table, plano_hash, chave WF-<16 hex>, next_steps.papel) → N1 v3.4 (exemplo serializado obrigatório, papel nativo) → N2 v0.3.3 (gate envelope, scorer ER default, guardas tipadas + emenda `busca_inconclusiva`) → 2 bancadas na rotina documentada: **N1 MELHOROU** (blind 5+5: 9,5→10,0; Q1 serialização 0,5→1,0) e **N2 MELHOROU** (gates parse+envelope PASS 0 violações — D6 morta; blind: 12,0→14,5/16, sem regressão nos 12 originais, salto 1,5→3,5 nos 4 itens novos; desvio de critério por miscalibração registrado — TIL 2026-08-12).

## O que está pronto

- **N1 v3.4:** spec + skill. Exemplo serializado de request obrigatório nos modelos de escrita (G-E-9), metadado `papel` para endpoint nativo de validação/preview/match (ADR 0007), nota de risco (binário N1, bandas N2).
- **N2 v0.3.3:** skill oficial. Gate de conformidade com envelope (ler + validar contra o schema é obrigatório), scorer ER default conservador (auto só com blocking-key exata), guardas tipadas (vocabulário fechado + anti-colisão), `plano_hash`, chave `WF-<16 hex>`, dry_run, next_steps.papel.
- **Estudo N3:** `metodologia/pesquisas/2026-08-12-nucleo3/` (5 frentes + matriz-insumos com atualização pós-bancada §5). Direção de arquitetura ancorada: **interpretação em runtime** (contratos como dados, modelo botocore), Arazzo como export, codegen adiável.
- **Contrato v033 de referência:** `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml` — o primeiro contrato que valida contra o schema (sucessor factual do v031).

## Pendências conhecidas

- **N3 — spec v0:** superfície do CLI (slot→flag), protocolo de sessão/retomada HITL, persistência/journal, transporte numerado, engine (INS-28..39 da matriz) + bancada τ-style (INS-40..42). Top bloqueadores restantes na matriz §4 (itens 2, 3, 5, 6).
- **N1:** segunda API (Meli/Inter) com skill v3.4 sem adaptar passos — critério de "funcional". Backlog v3.5: 5 dificuldades do executor da bancada (ver `proximas-etapas.md`).
- **N2 vNext candidatas:** chave de idempotência em sub-pivots (item 3 do blind), `nextCommand` invocável, `suggestions[]` por similaridade (do RAVI), outcome `blocked` como canal.
- **Artefatos fora da estrutura:** `pipeline/`, `tests_pipeline/`, `casos/tiny/odg/` — decisão pendente do Gouve.
- **Validação dinâmica Tiny:** precisa credencial.
- **Postmortems:** 0001, 0002. Lição-mãe: regra sem procedimento verificável não executa.

## Próximo passo

**Piloto N3 v0.1 em andamento** (2026-08-12): spec v0.1 oficial em `metodologia/nucleo-3/spec/` (10 arquivos, 152 reqs, 4 achados ALTOS da auditoria corrigidos — evidência em `metodologia/auditorias/2026-08-12-auditoria-coerencia-spec-n3.md`); ADR 0008; cenario commitado em `tests/bench/2026-08-12-n3-v01-cli-tiny/cenario.md`. **Desvio de token:** suíte independente ADIADA — verificação dos 3 gates (idempotência sob crash, envelope 100% válido, resume) feita pelo coordenador; suíte completa fica para quando houver budget. Falta: executor isolado implementa `cli/` (briefing no cenario.md) → verificação → veredito + consolidação. Alternativas em aberto: segunda API do N1; vNext do N2 (sub-pivots, nextCommand, blocked).
