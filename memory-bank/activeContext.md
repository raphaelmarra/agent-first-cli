# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-11 (fim da sessão de fundação + Núcleos 0/1)

## Onde estamos

- **Núcleo 0 (inventário):** especificado (`metodologia/nucleos/00-inventario.md`) e **validado em 3 APIs reais** — Banco Inter (112 ops, specs baixadas), Tiny v3 (197 ops, swagger.json baixado), Mercado Livre (sem spec; MCP oficial descoberto). Consolidação: `casos/validacao-3-apis.md`.
- **Núcleo 1 (grafo ODG):** especificado (`metodologia/nucleos/01-grafo-dependencias.md`) — schema nó/aresta, tabela de confidence, 4 passadas, linter, render. Piloto artesanal: `casos/tiny/pedido.incluir.odg.md`.
- **Núcleo 2 (orquestração):** só direção (Arazzo como export) — ADR 0004.
- **Bench pronta:** `tests/bench/2026-08-11-nucleo1-escala/cenario.md` — critérios commitados antes da execução.

## Próximo passo (ao retomar)

Construir o **Núcleo 1 executável**: script das passadas 1–3 (match `$ref`/nome+tipo → naming → embeddings) + linter + render Nunjucks, rodando no Tiny v3 (`casos/tiny/tiny-v3-swagger.json`, 197 endpoints). Critério de sucesso: reproduzir ≥7 das 8 arestas estáticas do piloto artesanal, 0 arestas órfãs, LLM em <5% dos pares.

## Decisões abertas

- "DARAP" — sigla do Gouve? (o conceito existe como inferência produtor–consumidor; se a sigla captura algo a mais, incorporar)
- Escopo do scraper HTML→spec: núcleo separado (decisão pendente de onde encaixar; Tiny v2 e Meli precisam dele)

## Fatos que custaram descoberta (não re-descobrir)

- Spec do Banco Inter: `https://developers.inter.co/redocusaurus/<nome>.yaml` (URL escondida, achada via bundle JS)
- Spec Tiny v3: `https://erp.tiny.com.br/public-api/v3/swagger/swagger.json` (pública)
- URLs antigas do Tiny v2 (`tiny.com.br/api-docs/api2-*`) estão **404**; doc viva em `api-docs.erp.olist.com/api-v2/*`
- Meli: portal BR é SSR (scrapável), global é shell SPA; MCP oficial em `mcp.mercadolibre.com/mcp`
- Ground truth comunitário Tiny v2: `github.com/mauriciogior/olist-mcp` (92 endpoints — a reverificar)
