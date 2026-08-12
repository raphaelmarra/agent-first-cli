# ADR 0008: N3 — interpretação em runtime, stack Python, journal JSONL e fatiamento núcleo/extensão

**Data:** 2026-08-12
**Status:** accepted

## Contexto

A spec v0.1 do N3 (`metodologia/nucleo-3/spec/`) foi redigida sobre a Pesquisa F e as pesquisas A–E (`metodologia/pesquisas/2026-08-12-nucleo3/`). Quatro decisões de arquitetura com alternativas reais precisavam de registro único:

1. **Como o CLI executa o workflow:** gerar código por contrato (codegen) ou interpretar os artefatos em runtime.
2. **Stack de implementação:** a spec é comportamental, mas a bancada precisa de linguagem e ferramental de teste fixos.
3. **Persistência do estado de execução:** o contrato N2 exige estado persistido a cada transição (`contrato:288`); o mecanismo era escopo N3 (INS-30).
4. **Escopo da v0.1:** a spec completa tem 152 requisitos; o pré-mortem identificou big-bang como modo de falha grave.

## Decisão

1. **Interpretação em runtime, contratos como dados** (modelo botocore): a engine é genérica e carrega FSM, guardas, mapa de erros, ER e idempotência do YAML do contrato; nenhuma regra de negócio no código. Codegen fica como extensão adiável (otimização, nunca arquitetura). Fonte: pesquisa C §6.2.
2. **Python 3**: o pipeline do N1 já é Python e o repo já tem `.venv`, pytest e jsonschema; o ferramental de verificação ancorado na Pesquisa F (Hypothesis stateful, vcrpy/pytest-recording, failpoints) é do ecossistema Python.
3. **Journal JSONL append-only, um arquivo por run** (`<state_dir>/runs/<run-id>.jsonl`), com write-ahead (persiste antes de efeito) e ledger de idempotência por escrita dentro do run. Fonte: pesquisa D (L-D-3) + invariantes da F2.
4. **Fatiamento núcleo/extensão**: a bancada v0.1 cobre só o vertical slice `criar-pedido` (núcleo); linter de contrato, export Arazzo, introspecção rica, multi-comando, codegen e validação contra API real ficam como extensões promovíveis só via ciclo completo (`metodologia/nucleo-3/spec/09-extensoes.md`).

## Alternativas consideradas

- **Codegen** — rejeitada como arquitetura: acopla cada contrato a um artefato gerado, dificulta evolução só-aditiva do formato e contradiz a premissa "qualquer API raw → CLI sem programar" (pesquisa C recomenda interpretação com contratos como dados).
- **Go/Rust/Node para o CLI** — rejeitadas: quebram a continuidade de stack com o pipeline N1 e exigiriam re-ancorar todo o ferramental de verificação (Hypothesis/vcrpy não têm equivalentes maduros equivalentes já presentes no repo).
- **SQLite/banco embutido para o journal** — rejeitada na v0.1: JSONL append-only é inspecionável, diff-able, truncável com segurança e suficiente para um run por vez; crash points e replay são mais simples sobre arquivo texto. Se volume/concorrência aparecerem, migração é extensão.
- **Spec completa numa única bancada** — rejeitada (pré-mortem, modo 3): mede capacidade do executor, não qualidade da spec.

## Consequências

- **Positivas:** engine única serve qualquer contrato sem código novo; continuidade de stack e ferramental de teste já presente; journal auditável por humanos e por script; escopo de bancada pequeno o suficiente para um executor isolado completar.
- **Negativas/custos:** performance de interpretação (mitigável por codegen futuro); Python limita failpoints de fault injection (L-N3-PER-4) e algumas técnicas exigem WSL/Linux (L-N3-BAN-5); JSONL exige disciplina de lock e GC (N3-R-PER-*).

## Notas

- O pré-mortem completo (10 modos de falha) e o plano v2 estão registrados em `memory-bank/activeContext.md` (seção "N3 — plano v2 aprovado") e serão embutidos no `cenario.md` da bancada.
- Numeração da spec: o rascunho em `metodologia/nucleo-3/spec/` consolida como **v0.1** após a bancada.
