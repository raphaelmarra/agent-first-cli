# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-12 (fim de ciclo — estudo N3 + fechamento dos gaps N1/N2 validados em bancada)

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

**Escrever a spec v0 do N3** (superfície, sessão, journal, transporte, engine) sobre a base teórica consolidada — depois bancada τ-style com mock dirigido pelo ODG. Alternativas em aberto: segunda API do N1 (critério de funcional) ou vNext do N2 (itens acima).
