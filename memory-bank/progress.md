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

## 2026-08-11 — Renomeação: Núcleos 0/1/2 → Etapas do Núcleo 1

- `[decisão]` Modelo mental corrigido pelo Gouve: o que o projeto chamava de Núcleos 0, 1 e 2 são, na verdade, **Etapas 0, 1 e 2 do Núcleo 1** — o núcleo que cobre o caminho inteiro **da lista raw até a entrega**. Mapa: Núcleo 0 → Etapa 0 (inventário), Núcleo 1 → Etapa 1 (grafo ODG), Núcleo 2 → Etapa 2 (orquestração).
- `[refactor]` Specs vivos movidos para `metodologia/nucleo-1/` (`etapa-0-inventario.md`, `etapa-1-grafo-dependencias.md`, `etapa-2-orquestracao.md` — placeholder novo); README, AGENTS.md, metodologia.md e activeContext atualizados. Documentos datados (auditorias, pesquisas, bench, casos, TIL) **não** foram reescritos — seguem com a nomenclatura histórica.
- `[nota]` ADR 0004 recebeu nota de renomeação no topo (ADRs não se reescrevem).
- `[decisão]` [ADR 0005](../docs/adr/0005-nucleos-viram-etapas-do-nucleo-1.md) registra a decisão e as alternativas rejeitadas.

**Próximo:** Etapa 1 executável (passadas 1–3 + linter + render) rodando no Tiny v3 contra `tests/bench/2026-08-11-nucleo1-escala/cenario.md`.

## 2026-08-11 — Bancada de enriquecimento: skill v3.1 testada de ponta a ponta

- `[marco]` Primeira execução completa do ciclo de aperfeiçoamento (`metodologia/ciclo-aperfeicoamento.md`): pesquisa (3 frentes) → spec v3.1 + skill `modelar-api-agent-first` → bancada com cenario commitado → **agente isolado executando só a skill** → auditoria adversarial → gabarito independente → 10 avaliadores blind → veredito.
- `[sucesso]` Qualidade do processo: executor isolado produziu artefato com **98,4% de fidelidade à fonte** (125/127 afirmações confirmadas pelo auditor; 2 correções cirúrgicas), **18/18 lacunas legítimas**, zero alucinação pós-auditoria. A disciplina "lacuna, não suposição" sobreviveu a um agente que nunca viu o projeto.
- `[sucesso]` Score operacional: enriquecido **10/10 (mediana, 5 rodadas)** vs. baseline **7,5/10** — ganho concentra-se em semântica de erros e idempotência, exatamente onde a pesquisa previu.
- `[fracasso parcial]` Veredito **INCONCLUSIVO**: Δ +25 p.p. < threshold commitado de +30 p.p. Causa: threshold calibrado assumindo mesma fonte nos dois braços, mas a **doc do Tiny regrediu** (página nova perdeu as notas numeradas) — confundidor que corta nos dois sentidos. Detalhes e 3 bancadas de destrave em `tests/bench/2026-08-11-enriquecimento-piloto/resultados.md`.
- `[descoberta]` 8 achados do executor para a skill v3.2 (estabilidade 3× não operacionalizável, falta "unknown" em match_role, quem dispara auditoria, citação "nota N" frágil, etc.) — listados no resultados.md.

**Próximo:** decidir — skill v3.2 com os 8 achados + bancada "mesma fonte, dois métodos" (pipeline novo sobre a doc antiga) para destravar o veredito; ou retomar pipeline Etapa 1 (agent-9 pausado).
