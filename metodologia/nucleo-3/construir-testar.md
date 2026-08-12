# Núcleo 3 — Construir e testar

> **Status: spec v0.1 oficial em `metodologia/nucleo-3/spec/` (2026-08-12); piloto de implementação em andamento (`tests/bench/2026-08-12-n3-v01-cli-tiny/`).** Consolidação final após o veredito da bancada (`metodologia/ciclo-aperfeicoamento.md`).

> **Ciclo evolutivo oficial:** `ciclo-evolutivo-rastreavel.md` define a cadeia execução → gap confirmado → causa raiz → pesquisa → versão candidata → nova bancada, com versionamento e rastreabilidade obrigatórios (ADR 0009).

> **Plano ativo:** `planos/2026-08-12-replicar-v01-kiss.md` — duas réplicas sequenciais e isoladas do benchmark N3 v0.1 sobre `criar-pedido`. O plano anterior de infraestrutura IV&V foi preservado como superseded.

## O que é

Implementar os workflows desenhados no Núcleo 2 (o CLI agent-first em si, ou o artefato equivalente) e **validar com cenários isolados**.

## Base teórica (estudo 2026-08-12)

Estudo em 5 frentes + matriz de verificação, em `metodologia/pesquisas/2026-08-12-nucleo3/`:

- **A — CLIs de referência (mercado):** o que separa um CLI agent-first excelente de um medíocre (contrato estável, erro = código + ação sugerida, perigo como metadado, não-interatividade de primeira classe). Faróis: pscale, RAVI.
- **B — Benchmarks (academia):** como a excelência se mede — estado final verificado por código, `pass^k`, detecção de efeito colateral; τ²-bench como template de bancada.
- **C — Arquitetura:** codegen vs interpretação em runtime, com recomendação ancorada (interpretação com contratos como dados; codegen como otimização adiável).
- **D — Runtime:** as peças da engine (FSM executável, transporte com retry classificado, journal com checkpoint/resume, HITL graduado, linter de contrato) e o que cada uma precisa receber do N1/N2.
- **E — Engenharia reversa interna:** tentativa de implementar "criar pedido" só com ODG + contrato; 12 gaps concretos (G-E-1..12) com evidência arquivo:linha.
- **`matriz-insumos.md` — a conferência N1+N2:** 42 insumos verificados contra os artefatos reais. Veredito: a camada de decisão de negócio está essencialmente completa; falta pouco no N1, 8 itens fecháveis no N2, e o restante é escopo legítimo do N3/runtime (hoje não especificado).

A matriz é a referência viva do gap-check: todo insumo que a spec do N3 exigir precisa constar lá com status.

## Direção

- **Modelo de avaliação: τ-bench** — o agente opera a API seguindo o workflow; a avaliação compara o **estado final** (ex.: pedido criado corretamente, sem duplicar, sem sobrescrever cadastro indevidamente) e verifica se as **confirmações requeridas foram comunicadas** ao humano.
- Cenários isolados por tarefa de negócio (criar pedido, cadastrar cliente...), com casos felizes e adversariais (match ambíguo, produto sem estoque, retry de escrita).
- A disciplina de bancada é a mesma do projeto: critérios commitados antes de executar (`metodologia/ciclo-aperfeicoamento.md`).

## Dependências antes da spec

A revisão do N1 e do N2 indicada pela matriz (reconciliação do envelope, scorer de ER, exemplo serializado de escrita etc.) segue o ciclo completo por núcleo: spec revisada → skill reescrita → piloto em bancada. A ordem de ataque e os top-5 bloqueadores estão na `matriz-insumos.md`.
