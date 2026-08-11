# ADR 0005: Núcleos 0/1/2 viram Etapas 0/1/2 do Núcleo 1

**Data:** 2026-08-11
**Status:** superseded by ADR-0006 (o modelo "Núcleo 1 com Etapas 0/1/2" durou um dia: a Etapa 2 virou o Núcleo 2 e nasceu o Núcleo 3 — a decisão de renomear para etapas foi o passo intermediário que revelou a estrutura certa)

## Contexto

A nomenclatura fundadora tratava inventário, grafo de dependências e orquestração como três núcleos independentes (0, 1 e 2). Na prática, eles não são peças paralelas — são fases sequenciais de um único arco: **sair da lista raw de endpoints até a entrega** (docs agent-first + workflows de negócio). Chamar de "núcleos" sugeria autonomia que não existe e deixava sem nome o arco completo, que é a unidade que o usuário do framework percebe.

## Decisão

Os antigos Núcleos 0, 1 e 2 passam a ser **Etapas 0, 1 e 2 do Núcleo 1** — o núcleo que cobre o caminho inteiro da lista raw até a entrega:

- **Etapa 0** — inventário de endpoints (ex-Núcleo 0)
- **Etapa 1** — grafo de dependências ODG (ex-Núcleo 1)
- **Etapa 2** — orquestração de tarefas de negócio (ex-Núcleo 2)

Specs vivos movem para `metodologia/nucleo-1/etapa-N-*.md` (com `git mv`, preservando histórico). Documentos datados (auditorias, pesquisas, bench, casos, TILs) **não são reescritos** — mantêm a nomenclatura histórica; ADRs anteriores recebem nota de renomeação, nunca reescrita.

## Alternativas consideradas

- **Manter núcleos separados** — rejeitada: o modelo mental não correspondia à dependência real (cada etapa só existe para alimentar a próxima) e deixava o arco raw→entrega sem nome próprio.
- **Renomear retroativamente também os documentos datados** — rejeitada: viola a regra do projeto de que evidência datada não se reescreve; o rastro histórico vale mais que a consistência cosmética.

## Consequências

- **Positivas:** o modelo mental fica explícito (um núcleo = um arco de entrega; etapas = fases sequenciais); a Etapa 2 ganha endereço fixo (`etapa-2-orquestracao.md`); a nomenclatura "etapa" já existia nos artefatos de aplicação (`casos/*/etapa0-relatorio.md`), então caso e método agora falam a mesma língua; espaço para futuros núcleos paralelos sem colisão de numeração.
- **Negativas/custos:** documentos datados (bench `2026-08-11-nucleo1-escala`, auditorias, pesquisas) ficam com nomes que remetem à numeração antiga — mitigado pelas notas de renomeação no ADR 0004, `activeContext.md` e `progress.md`.

## Notas

Execução registrada em `memory-bank/progress.md` (entrada "Renomeação", 2026-08-11). ADR 0004 recebeu nota de renomeação no topo — sua decisão (YAML como fonte única, Arazzo como export) não mudou.
