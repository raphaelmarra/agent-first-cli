# ADR 0004: Grafo ODG em YAML como fonte única; Arazzo fica para o Núcleo 2

**Data:** 2026-08-11
**Status:** accepted

> **Nota de renomeação (2026-08-11):** o que este ADR chama de "Núcleo 1" e "Núcleo 2" é, na nomenclatura atual (ADR 0006), a **Etapa 1 do Núcleo 1** (grafo/modelo) e o **Núcleo 2** (workflow). A decisão em si não mudou.

## Contexto

A auditoria do Núcleo 1 (`metodologia/auditorias/2026-08-11-nucleo1-escala.md`) mostrou que grafo de dependências em prosa não escala para 300+ endpoints: sem integridade referencial, sem arestas de escrita, sem fonte máquina-legível. O swarm de 2026-08-11 (`metodologia/pesquisas/2026-08-11-escala/`) investigou formatos e ferramentas para resolver isso sem reinventar a roda.

## Decisão

1. **Fonte única da verdade: grafo ODG em YAML** com nós = endpoints (`operationId` ou `METHOD /path` como id estável) e arestas tipadas `consumes` / `produces` / `writes`, cada uma com `confidence` (0–1), `evidence` (estilo CycloneDX) e `validated`. Markdowns por domínio são **renderizados** a partir dele (templates Nunjucks), nunca escritos à mão.
2. **Pipeline de construção do grafo em 4 passadas de custo crescente:** match `$ref`+nome/tipo (grátis, algoritmo RestTestGen) → heurísticas de naming (barato, RESTler) → embeddings sentence-transformers threshold ~0.7 (médio, AutoRestTest) → LLM só nos pares ambíguos, <5% dos pares (caro, KAT).
3. **Arazzo NÃO é nosso formato interno.** Ele descreve workflows autorais, não grafos descobertos, e não tem aresta de escrita fantasma. Adotamos seu vocabulário (`operationId`, `sourceDescriptions`, runtime expressions) e ele vira **formato de export no Núcleo 2** (orquestração de workflows tipo `pedido.criar`).
4. **Integrar commodity, implementar diferencial:** vacuum (lint spec), ajv/check-jsonschema (lint do grafo), sentence-transformers, Nunjucks, olist-mcp (semente de inventário Tiny v2). Implementamos apenas: o grafo exportável com evidência e o fallback LLM seletivo.

## Alternativas consideradas

- **Arazzo como formato interno** — rejeitada: é workflow autoral (alguém escreve a sequência), não grafo descoberto; sem aresta `writes`; tooling jovem (2026).
- **Usar RESTler/RestTestGen/WuppieFuzz como ferramenta** — rejeitada: todas mantêm o grafo interno ao fuzzer e não exportam; o reusável é o algoritmo publicado, não o binário.
- **Markdown como fonte única com grafo embutido** — rejeitada pela auditoria: prosa não é consultável nem lintável; link rot em escala.
- **MCP como formato de persistência** — rejeitada na pesquisa do Núcleo 1 (custo de contexto de tool calls 3–236×); MCP é camada de exposição, não de persistência.

## Consequências

- (+) Grafo consultável ("quem consome X?", ciclos, caminho mínimo) e lintável (integridade referencial, vocabulário controlado).
- (+) Estudo arXiv 2604.13108 (acurácia idêntica entre formatos) remove o risco: YAML para máquina, Markdown render para agente.
- (+) Alinhamento Arazzo garante ponte de interop futura sem casamento prematuro.
- (−) Precisamos construir o render e o linter — nenhuma ferramenta pronta exporta ODG (confirmado: é o gap de mercado).
- (−) Duas representações (YAML + Markdown) exigem disciplina: Markdown é artefato gerado, editar à mão é proibido (lint regenera).
- (−) Custo de LLM precisa ser orçado por API (regra: <5% dos pares na passada 4).

## Validação empírica posterior (mesmo dia)

Aplicação da Etapa 0 em 3 APIs reais (`casos/banco-inter`, `casos/tiny`, `casos/mercado-livre`) confirmou a stack e revelou ajustes: ver `metodologia/nucleo-1/etapa-0-inventario.md` e a consolidação em `casos/validacao-3-apis.md`.
