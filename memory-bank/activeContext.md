# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-13 (N1: consolidação invalidada para o handoff N2; plano de correção concluído)

## O que é o projeto

Meta-framework que transforma qualquer API raw em CLI agent-first (ADR 0001: o produto é o meta-framework, não os CLIs; ADR 0002: indutivo — casos primeiro). Macroestrutura em 3 núcleos (ADR 0006).

## Estado dos núcleos

- **N1 — Modelo da API: v3.4 reprovada para o handoff N2; consolidação invalidada.** A bancada v3.4 provou apenas o patch estreito de exemplo de escrita. Duas execuções E2E de 2026-08-13 demonstraram ausência de contrato canônico N1→N2, pesquisa sem saturação e ODG insuficiente para consumo isolado pelo N2. Evidências: `docs/postmortems/0004-n1-oficial-sem-contrato-consumivel.md` e `metodologia/auditorias/2026-08-13-plano-correcao-n1-baseado-em-metodos.md`. Skill e spec ainda não foram corrigidas.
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

**Correção do N1:** diagnóstico e desenho metodológico concluídos. Próxima ação é transformar o contrato esperado da seção 9 de `metodologia/auditorias/2026-08-13-plano-correcao-n1-baseado-em-metodos.md` em spec normativa e exemplo semântico de `odg.yaml`, revisar esse exemplo com N2 isolado e só depois reescrever a skill. Não criar pipeline determinístico de extração nesta fase.

**Piloto N3 v0.1 permanece pendente:** a verificação ainda não foi executada. O protocolo está salvo em `tests/bench/2026-08-12-n3-v01-cli-tiny/verificacao.md`; retomar após restabelecer o contrato N1→N2 ou por decisão explícita de prioridade.

## O que precisa ser feito (backlog ordenado)

1. **Corrigir o N1 pelo ciclo obrigatório:** contrato N1→N2 → formato semântico canônico → revisão N2 isolada → spec → skill KISS → nova bancada imutável.
2. **Executar a bancada de consolidação do N1:** baseline/candidato, auditorias independentes, Tiny e segunda API/tarefa, sem reutilizar bancadas anteriores.
3. **Concluir o piloto N3** (verificação → veredito → consolidação + registros TIL/ADR/postmortem conforme gatilhos).
4. **Suíte de conformidade independente** da spec N3 (adiada por token).
5. **N2 vNext:** idempotência em sub-pivots, `nextCommand` invocável, `suggestions[]`, outcome `blocked` (informados pelo piloto N3).
6. **Decisões pendentes do Gouve:** artefatos fora da estrutura (`pipeline/`, `tests_pipeline/`, `casos/tiny/odg/`); credencial Tiny para validação dinâmica.

## Regras-mãe

Ciclo de aperfeicoamento obrigatório (`metodologia/ciclo-aperfeicoamento.md`); cenario.md commitado antes de rodar; lacuna se registra, não se inventa; Markdown de domínio é render (nunca editar à mão); casos em `casos/` são evidência datada; Conventional Commits; prefixar git com `rtk`. Postmortems 0001/0002 — lição-mãe: regra sem procedimento verificável não executa.
