# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-11 (fim da sessão de fundação + Núcleos 0/1)

## Onde estamos

- **Etapa 0 (inventário):** especificada (`metodologia/nucleo-1/etapa-0-inventario.md`) e **validada em 3 APIs reais** — Banco Inter (112 ops, specs baixadas), Tiny v3 (197 ops, swagger.json baixado), Mercado Livre (sem spec; MCP oficial descoberto). Consolidação: `casos/validacao-3-apis.md`.
- **Etapa 1 (grafo ODG):** especificada (`metodologia/nucleo-1/etapa-1-grafo-dependencias.md`) — schema nó/aresta, tabela de confidence, 4 passadas, linter, render. Piloto artesanal: `casos/tiny/pedido.incluir.odg.md`.
- **Etapa 2 (orquestração):** só direção (Arazzo como export) — ADR 0004; placeholder em `metodologia/nucleo-1/etapa-2-orquestracao.md`.
- **Bench pronta:** `tests/bench/2026-08-11-nucleo1-escala/cenario.md` — critérios commitados antes da execução.
- **2026-08-11 — Renomeação:** os antigos "Núcleos 0/1/2" viraram **Etapas 0/1/2 do Núcleo 1** (Núcleo 1 = da lista raw até a entrega). Specs agora em `metodologia/nucleo-1/`.

## Próximo passo (ao retomar)

Construir a **Etapa 1 executável**: script das passadas 1–3 (match `$ref`/nome+tipo → naming → embeddings) + linter + render Nunjucks, rodando no Tiny v3 (`casos/tiny/tiny-v3-swagger.json`, 197 endpoints). Critério de sucesso: reproduzir ≥7 das 8 arestas estáticas do piloto artesanal, 0 arestas órfãs, LLM em <5% dos pares.

## Decisões abertas

- "DARAP" — sigla do Gouve? (o conceito existe como inferência produtor–consumidor; se a sigla captura algo a mais, incorporar)
- Escopo do scraper HTML→spec: núcleo separado (decisão pendente de onde encaixar; Tiny v2 e Meli precisam dele)

## Fatos que custaram descoberta (não re-descobrir)

- Spec do Banco Inter: `https://developers.inter.co/redocusaurus/<nome>.yaml` (URL escondida, achada via bundle JS)
- Spec Tiny v3: `https://erp.tiny.com.br/public-api/v3/swagger/swagger.json` (pública)
- URLs antigas do Tiny v2 (`tiny.com.br/api-docs/api2-*`) estão **404**; doc viva em `api-docs.erp.olist.com/api-v2/*`
- Meli: portal BR é SSR (scrapável), global é shell SPA; MCP oficial em `mcp.mercadolibre.com/mcp`
- Ground truth comunitário Tiny v2: `github.com/mauriciogior/olist-mcp` (92 endpoints — a reverificar)
