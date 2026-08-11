# Etapa 0 — Inventário: Mercado Livre / MercadoLibre API

**Data:** 2026-08-11
**Base URL da API:** `https://api.mercadolibre.com`
**Portais:** `developers.mercadolivre.com.br` (BR), `developers.mercadolibre.com` + 17 ccTLDs (LATAM)

## 1. Classificação da matéria-prima

| Tipo do framework | Veredito | Evidência |
|---|---|---|
| Spec OpenAPI/Swagger baixável | **NÃO existe (oficial)** | Nenhum link para openapi/swagger/yaml nas páginas do portal; repo comunitário [api-evangelist/mercado-libre](https://github.com/api-evangelist/mercado-libre) confirma ausência de spec publicada (só `apis.yml` de perfil); APIs.guru não lista Meli |
| HTML solto (portal custom SSR) | **SIM — principal fonte** | Portal próprio (stack interna "Nordic"/React SSR). Páginas em `.com.br/pt_br/<slug>` trazem conteúdo completo server-side (~180–350 KB), com endpoints em blocos de código |
| Swagger UI | NÃO | — |
| Página de marketing | Parcial | Home do portal é marketing; a doc em si é técnica |

**Achado inesperado (relevante para o framework):** a Meli já opera um **servidor MCP oficial** — `https://mcp.mercadolibre.com/mcp` (página `/pt_br/server-mcp`, com botão de instalação para Cursor/Windsurf/Cline). Ou seja, o fornecedor já publica uma superfície agent-first; o pipeline pode ser validado *contra* ela (diff do que o MCP expõe vs. o que a doc cobre).

## 2. Tabela de fontes

| Fonte | URL | Status | Confiança |
|---|---|---|---|
| Portal dev (BR, SSR completo) | https://developers.mercadolivre.com.br/pt_br/<slug> | 200, conteúdo íntegro | **alta** (fonte primária) |
| Portal dev (global) | https://developers.mercadolibre.com/en_us/<slug> | 200, mas só shell SPA (~67 KB, sem conteúdo) | média (exige headless) |
| API base | https://api.mercadolibre.com | 403 sem token/User-Agent mesmo em GET público (`/sites/MLB/search`) | alta (comportamento observado) |
| Spec OpenAPI oficial | — | **não encontrada** | — |
| Perfil APIs.json (comunitário) | https://github.com/api-evangelist/mercado-libre | existe, sem OpenAPI | média |
| Coleções Postman oficiais | — | só coleções de terceiros (ex. workshops antigos) | baixa |
| Scrapers "MercadoLibre API" (Apify etc.) | vários | irrelevantes — são scrapers, não a API | descartado |
| MCP Server oficial | https://mcp.mercadolibre.com/mcp | documentado no portal | **alta** |
| Sitemap/robots do portal | /sitemap.xml, /robots.txt | **não existem** (retornam HTML 200 soft-404) | — |

**Auth para ler a doc:** não — doc pública sem login. `sitemap.xml` ausente; a lista de páginas veio do menu lateral embutido no HTML (221 slugs extraídos).

## 3. Inventário (amostra)

- **Artefato:** `inventario.csv` — 103 operações únicas extraídas de **12 páginas** de amostra (regex sobre `api.mercadolibre.com/...` e `METHOD /path` em blocos de código).
- **Domínios na amostra:** itens/publicações (28), perguntas (15+2), reclamações (14), envios (13), usuários (9), mensagens (8), sites/categorias (5), catálogo (3), reviews (3), auth (1), pedidos (1).
- **Extrapolação:** 221 páginas de doc × densidade média da amostra ⇒ estimativa de **400–800 operações** na API completa (a confirmar com scraping integral).
- **Limitação conhecida do inventário:** o método HTTP nem sempre está no texto adjacente ao path (52 entradas marcadas `(n/d)`, confidence `media`); dedup por path+arquivo pode ter duplicatas residuais de paths idênticos em páginas distintas. Crawling completo exigiria: (a) baixar as 221 páginas, (b) parser HTML→blocos de código com contexto do heading, (c) reconciliar método via tabela de "Recursos" presente em cada página.

## 4. Lacunas detectadas (o que a doc NÃO conta)

- **Sem spec OpenAPI** — nenhum contrato machine-readable oficial.
- **Rate limits:** não documentados numericamente (api-evangelist marca "RateLimits — partial; RPS não público"). Doc fala em "boas práticas" sem números.
- **Deprecações:** histórico fragmentado — há páginas de changelog/"novidades" por unidade de negócio, sem feed único machine-readable.
- **Método HTTP ausente** em parte dos exemplos (problema concreto observado na extração).
- **Multi-site/multi-país:** comportamento por site (MLB/MLA/MLM…) descrito em prosa, não parametrizado.
- **Webhooks/notificações:** existem (`recebendo-notificacoes`, tópicos de notificação), mas sem catálogo de payloads por tópico na amostra.
- **Portal global vs BR divergem**: o global serve só shell SPA (conteúdo via JS); o BR é SSR. Scraping cego no global falharia silenciosamente (67 KB "200 OK" sem conteúdo — armadilha real para o pipeline).
- **api.mercadolibre.com retorna 403** até em endpoints historicamente públicos a partir desta rede — fuzzing/tráfego exigiria token OAuth real.

## 5. Etapas do pipeline aplicáveis

| Etapa | Aplica? | Custo estimado |
|---|---|---|
| spec→parse→grafo | **NÃO** (sem spec) | — |
| scraping→OASBuilder | **SIM — rota principal** | Médio: 221 páginas SSR estáticas, ~2 req/s ⇒ ~2h de crawl + parser de blocos de código + reconciliação de métodos. Estimativa: 1–2 dias de engenharia para OAS parcial cobrindo os ~15 domínios principais |
| fuzzing lexical (validar paths vivos) | Parcial | Alto/bloqueado sem credenciais: API responde 403 sem token; exige conta de dev + app OAuth |
| tráfego (HAR de app real) | Opcional | Alto (exige seller real); baixo valor marginal vs. scraping, dada a doc rica |
| **diff contra MCP oficial** | SIM (extra) | Baixo: introspection do MCP (`tools/list`) dá o conjunto que a Meli considera agent-ready — ground truth barato para validar cobertura do OAS gerado |

## 6. O que este caso valida / invalida na metodologia

**Valida:**
- O fallback "scraping→OASBuilder" é o caminho majoritário no mundo real: um dos maiores marketplaces do hemisfério **não publica spec**. Framework que depende de spec morreria aqui.
- A distinção SSR vs SPA importa *antes* de escolher o scraper: o mesmo portal, em domínios diferentes, muda de renderização (BR=SSR, global=SPA). A Etapa 0 precisa de um probe de "conteúdo real vs shell" (tamanho + presença de blocos de código), não só HTTP 200.
- Amostragem de ~12 páginas já produz inventário útil (103 ops, 11+ domínios) — a estratégia de amostra antes do crawl massivo funciona.

**Invalida / tensiona:**
- "Soft-404" quebra heurísticas ingênuas: `/sitemap.xml`, `/robots.txt` e slugs inexistentes retornam **200 com HTML**. Detecção de 404 não pode confiar em status code.
- A regex simples de endpoint perde ~50% dos métodos HTTP → o OASBuilder precisa de extração com contexto estrutural (heading + tabela de recursos), não grep solto.
- **Ceticismo necessário:** a existência do MCP oficial muda o jogo. Se o objetivo final é "doc otimizada para agentes", competir com o MCP do fornecedor via OAS gerado por scraping pode ser esforço mal alocado para esta API — o valor real do pipeline aqui seria (a) cobrir os ~90% da superfície que o MCP não expõe e (b) documentar o que o MCP omite. O framework deveria incluir um passo de "descoberta de superfície agent-first existente" (MCP/llms.txt) antes de assumir que o alvo é doc HTML crua.

## Artefatos gerados

- `inventario.csv` — 103 operações (id, method, path, domain, source, confidence)
- `slugs.txt` — 221 slugs de páginas de doc (mapa completo do portal BR)
- `amostras/` — 12 páginas HTML baixadas + 1 shell SPA global (evidência)
- `api-docs-en.html` — shell do portal global
