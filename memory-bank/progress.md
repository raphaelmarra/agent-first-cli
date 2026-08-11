# progress — CLI AGENT-FIRST

## 2026-08-11 — Sessão de fundação + Núcleos 0 e 1

- `[marco]` Projeto fundado: meta-framework que levanta APIs e produz CLIs agent-first (ADRs [0001](../docs/adr/0001-framework-que-constroi-clis.md)–[0003](../docs/adr/0003-padroes-como-mapa-cognitivo.md)).
- `[sucesso]` Núcleo 1 pesquisado via swarm e pilotado à mão no `pedido.incluir` — metodologia produtor–consumidor provada no conteúdo.
- `[fracasso]` Piloto artesanal não escala: auditoria (`metodologia/auditorias/2026-08-11-nucleo1-escala.md`) achou grafo em prosa sem integridade referencial, sem Passo 0, sem arestas `writes`. Aprendizado virou [TIL](../docs/til/2026-08-11-grafo-em-prosa-nao-escala.md) — **pego antes de virar retrabalho em 300 endpoints**.
- `[decisão]` [ADR 0004](../docs/adr/0004-grafo-yaml-fonte-unica.md): ODG em YAML como fonte única, pipeline 4 passadas, Arazzo adiado para o Núcleo 2 (só export).
- `[sucesso]` Segundo swarm: ODG em escala (RestTestGen/AutoRestTest/KAT), formato (Arazzo + CycloneDX), inventário multi-fonte. Descoberta: ninguém exporta o grafo — é o gap de mercado do framework.
- `[marco]` **Etapa 0 validada em 3 APIs reais** (Inter 112 ops, Tiny v3 197 ops, Meli sem spec mas com MCP oficial). 7 correções incorporadas ao [Núcleo 0](../metodologia/nucleos/00-inventario.md). Consolidação: `casos/validacao-3-apis.md`.
- `[sucesso]` Núcleo 1 v2 especificado (`nucleos/01-grafo-dependencias.md`): schema, confidence normativa, disparo do LLM, linter.
- `[decisão]` Repo organizado: 9 commits convencionais, AGENTS.md + memory-bank criados.

**Próximo:** Núcleo 1 executável (passadas 1–3 + linter + render) rodando no Tiny v3 contra `tests/bench/2026-08-11-nucleo1-escala/cenario.md`.
