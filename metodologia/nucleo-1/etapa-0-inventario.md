# Núcleo 1 · Etapa 0 — Inventário de endpoints

> Antes de qualquer análise de dependências: descobrir **todos** os endpoints da API, de onde veio cada um, e com que confiança.
> Sem inventário, o matching produtor–consumidor da Etapa 1 não tem contra o quê matchear (achado crítico da auditoria de 2026-08-11).
> Validado em 3 APIs reais em 2026-08-11 — ver `casos/validacao-3-apis.md`.

## O problema

A documentação raw nunca é uma fonte única confiável: specs escondidas, portais híbridos, URLs mortas, catálogos comunitários defasados. O padrão da indústria de API security (Salt, Noname, Wallarm) é **multi-fonte com reconciliação** — nenhuma fonte é completa sozinha, e a divergência entre fontes é o sinal mais valioso (zombie = documentado mas não responde; shadow = responde mas não está documentado).

## Passo 0.0 — Superfície agent-first já existe?

Antes de assumir doc HTML como alvo, checar:

- MCP server oficial (ex.: Mercado Livre já tem `mcp.mercadolibre.com/mcp`)
- `llms.txt` / `llms-full.txt` no domínio
- OpenAPI indexado no Context7 ou APIs.guru

Se existir, documentar e usar como fonte — não raspar o que já está servido.

## Passo 0.1 — Descoberta da matéria-prima (com probes, nunca por suposição)

Classificar cada fonte por **facetas** (não tipo único — portais reais são híbridos):

| Faceta | Probe |
|---|---|
| Spec baixável? | Tentar `/openapi.yaml`, `/openapi.json`, `/swagger.json`, `/api-docs`; inspecionar bundle JS do portal (Inter: spec escondida em `redocusaurus/*.yaml`, só aparece revertendo o bundle); Swagger UI → achar a URL do JSON por trás |
| Render markdown oficial por página? | Tentar `<url>.md` (convenção Mintlify e afins). Se existir, vira a base de extração; o HTML congelado segue como fonte de auditoria — raspar HTML sem tentar o `.md` é desperdício (achado e2e 2026-08-11) |
| `llms.txt` cobre o alvo? | `llms.txt` pode ser **parcial** (ex.: só a versão nova da API). Conferir se os endpoints alvo estão no índice; alvo fora → descartar como superfície e registrar a cobertura encontrada |
| HTML com conteúdo ou shell SPA? | Baixar a página: tem conteúdo no HTML (SSR, scrapável) ou shell vazio (SPA, exige render/parse de bundle)? **Scraper cego falha em silêncio** |
| HTML solto estruturado? | Páginas regulares (bloco endpoint + tabela de params + exemplos) → scraping determinístico antes de LLM |
| Doc exige login? | Registrar como lacuna de acesso |

## Passo 0.2 — Fontes em ordem de preferência

1. **Spec oficial** (mesmo escondida) — fonte primária sempre prevalece
2. **Catálogo comunitário** (repos MCP, Postman Network, APIs.guru) — bootstrap e ground truth, **mas apodrece**: reconciliar contra a primária antes de confiar
3. **Scraping determinístico** da doc (Crawl4AI/Firecrawl) — LLM (estilo OASBuilder) só em páginas irregulares
4. **Tráfego real** (mitmproxy2swagger, Optic, HAR do painel web) — ground truth do que realmente responde
5. **Code search** (GitHub pela URL base) e **fuzzing lexical** (gramática de naming induzida, probes respeitosos) — quando nada mais existe

## Passo 0.3 — Reconciliação e artefato

Fundir as fontes em inventário único: todo endpoint com `id` estável (operationId ou `METHOD /path`), `method`, `path`, `domain`, `x-source` (official/community/scrape/traffic/fuzz) e `x-confidence`. Toda divergência entre fontes vira item classificado (zombie/shadow/doc-desatualizada).

## Critérios de completude (quando a Etapa 0 está "pronta")

- [ ] ≥95% de cobertura contra o melhor ground truth disponível
- [ ] 100% dos endpoints com método, path, params obrigatórios e response mínima
- [ ] Lint da spec/inventário passa (vacuum / openapi-spec-validator)
- [ ] Divergências inter-fontes todas classificadas
- [ ] Revisão amostral de ~10% contra a página fonte

## Lacunas que a Etapa 0 SEMPRE registra (a doc quase nunca conta)

Rate limits, webhooks, deprecações, exemplos de body, regras de negócio em notas de rodapé. **Registrar a lacuna, nunca inventar a resposta** — a descoberta é trabalho da fase de validação dinâmica.
