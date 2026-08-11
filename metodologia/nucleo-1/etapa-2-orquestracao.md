# Núcleo 1 · Etapa 2 — Orquestração de tarefas de negócio

> **Status: só direção, ainda não especificado.** Este documento é um placeholder que dá endereço fixo à Etapa 2; a especificação sai do que as Etapas 0 e 1 destilarem em casos reais.

## Direção (ADR 0004)

A Etapa 1 entrega o **grafo de dependências** (`odg.yaml`) e os docs por domínio. A Etapa 2 pega daí e sobe um nível: de endpoints para **tarefas de negócio** — sequências de chamadas com um outcome ("cria um pedido pra Fabiana"), com resolução de entidades, HITL e JSON estruturado de saída (ver `README.md` e `contratos/`).

- **Formato de export: Arazzo** — workflows autorais referenciando os `operationId` e arestas do grafo (`sourceDescriptions`, runtime expressions). Arazzo **não** é formato interno; é só a saída.
- **Insumos fixos da Etapa 1:** ids estáveis dos nós, arestas `consumes`/`produces`/`writes` com confidence, e o registro de lacunas.
- Os passos 4–7 da metodologia v1 (`metodologia/metodologia.md` — FSM, DMN, idempotência, JSON de saída) seguem vigentes como rascunho até esta etapa ser especificada de verdade.

## Quando começa

Quando a Etapa 1 estiver executável e validada na bancada (`tests/bench/2026-08-11-nucleo1-escala/cenario.md`), e houver pelo menos um caso real de workflow de negócio para destilar (candidato: `pedido.criar` no Tiny — ver `casos/tiny/pedido.criar.md`).
