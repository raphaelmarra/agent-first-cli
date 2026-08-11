# Pesquisa C — Etapa 0: Inventário exaustivo de endpoints (API sem spec confiável)

> Swarm 2026-08-11 (frente C). Fontes citadas inline.

## (a) O que o mercado de API security faz — metodologias de discovery

O padrão da indústria (Salt, Noname, Wallarm, Traceable) é **multi-fonte com reconciliação**, nunca uma fonte única:

- **Inside-out (passivo)**: coleta de tráfego real via espelhamento (VPC mirror, eBPF, plugins de API gateway, WAF/CDN logs). É a fonte primária — o brief da Noname lista como entradas "API Gateways, WAFs, Public Cloud Services, Network Traffic, **API documentation**" — a doc é só UMA das fontes.
- **Outside-in (ativo)**: crawling da documentação pública, varredura de surface (subdomínios, paths comuns), fuzzing controlado.
- **Classificação por ML**: normalização de paths parametrizados (`/pedidos/123` e `/pedidos/456` → `/pedidos/{id}`), detecção de shadow/zombie APIs (endpoints que respondem mas não estão documentados — exatamente o nosso risco). Ver [Salt Security blog](https://salt.security/blog/beyond-the-noise-achieving-accurate-api-inventory-with-ai) e [Wallarm API Discovery](https://docs.wallarm.com/api-discovery/exploring/).

Lição transferível: **nenhuma fonte é completa sozinha; o inventário confiável é a união reconciliada de ≥2 fontes**, e a divergência entre fontes é o sinal mais valioso (endpoint na doc que não responde = zombie; endpoint que responde e não está na doc = shadow).

## (b) Crawling/scraping de doc HTML → spec

- **OASBuilder** (acadêmico, ACL 2025): pipeline LLM que raspa páginas de doc, segmenta em seções por operação, filtra ruído e gera OpenAPI — validado exatamente para o caso "só HTML solto". [arXiv](https://arxiv.org/html/2507.05316v1).
- **Firecrawl** (hosted): crawl recursivo do site de doc → markdown limpo LLM-ready; modo `extract` com schema JSON. [firecrawl.dev](https://www.firecrawl.dev/).
- **Crawl4AI** (open-source, self-hosted): alternativa local ao Firecrawl. [github.com/unclecode/crawl4ai](https://github.com/unclecode/crawl4ai).
- **ScrapeGraphAI** (open-source Python): extração prompt-driven — bom para extração pontual "liste endpoint, método, parâmetros desta página". [github.com/ScrapeGraphAI/Scrapegraph-ai](https://github.com/ScrapeGraphAI/Scrapegraph-ai).
- Para o Tiny v2 especificamente, a doc tem estrutura regular (bloco `Endpoint`, tabela `Parâmetros`, exemplo curl, exemplo de retorno), o que permite scraping determinístico (HTML→tabelas) **antes** de recorrer a LLM. Determinístico > LLM quando a estrutura é regular.

## (c) Catálogos comunitários como bootstrap

- **[olist-mcp](https://github.com/mauriciogior/olist-mcp)** — achado-chave: servidor MCP open-source que já catalogou os **92 endpoints REST da API v2 do Tiny/Olist**, com schemas de entrada e descrições extraídos da doc oficial. É um inventário pré-pronto e um *ground truth* comunitário para validar cobertura do nosso scraping.
- **APIs.guru OpenAPI Directory** — ~2.200 specs / ~75k endpoints. [github.com/APIs-guru/openapi-directory](https://github.com/APIs-guru/openapi-directory).
- **Postman API Network** — collections públicas convertem para OpenAPI via API do Postman ou `postman-to-openapi` (npm).
- GitHub code search: `api.tiny.com.br/api2` em código público revela endpoints usados na prática (incluindo os não documentados).

## (d) Reconstrução de spec a partir de tráfego

- **mitmproxy2swagger** — captura mitmproxy → OpenAPI 3.0. [github.com/alufers/mitmproxy2swagger](https://github.com/alufers/mitmproxy2swagger).
- **Optic** — captura tráfego (HAR/proxy) e gera/atualiza OpenAPI incrementalmente. [opticdev/optic](https://github.com/opticdev/optic).
- **Dev Proxy (Microsoft)** — intercepta e gera spec. [docs](https://learn.microsoft.com/en-us/microsoft-cloud/dev/dev-proxy/how-to/generate-openapi-spec).
- Para Tiny v2: capturar tráfego de um cliente real (ou exercitar os 92 endpoints do olist-mcp) gera o conjunto "o que realmente responde".

## (e) Validação de completude

Critérios quantitativos:

1. **Cobertura doc→tráfego**: % dos endpoints documentados exercitados com sucesso (probe HTTP controlado; GETs seguros primeiro).
2. **Cobertura tráfego→doc (shadow detection)**: endpoints vistos em tráfego/código público fora do inventário — meta 0.
3. **Consistência inter-fontes**: |doc ∩ olist-mcp ∩ tráfego| / |doc ∪ olist-mcp ∪ tráfego|; toda divergência vira item classificado (zombie/shadow/doc-desatualizada).
4. **Validação estrutural da spec gerada**: `openapi-spec-validator`/`spectral` lint; cada operação com método, path, params e response mínimos.
5. **Sanidade amostral**: revisão humana de ~10% dos endpoints.

## Pipeline recomendado (fontes em ordem de preferência)

1. **Bootstrap comunitário**: clonar olist-mcp → extrair os 92 endpoints como semente; checar APIs.guru e Postman Network.
2. **Scraping determinístico** da doc oficial (Crawl4AI/Firecrawl → parse de tabelas → YAML intermediário). LLM (estilo OASBuilder) só nas páginas irregulares.
3. **Reconciliação** semente × scraping → diff classificado.
4. **Ground truth de tráfego**: HAR/mitmproxy + probes controlados → mitmproxy2swagger/Optic.
5. **Fusão** em OpenAPI único com `x-source` por operação (doc / community / traffic) e `x-confidence`.
6. **Validação** pelos 5 critérios de (e); relatório de completude como artefato da Etapa 0.

## Quando nada disso existe

- **Code search como doc**: GitHub/Sourcegraph por strings da URL base (`api.tiny.com.br/api2`).
- **Fuzzing lexical controlado**: dicionário derivado do domínio (recurso × operação no padrão observado, ex. `*.obter.php`, `*.pesquisa.php`) com rate-limit respeitoso e token próprio — o naming do Tiny é altamente regular. Erros distintos ("endpoint inválido" vs "parâmetro faltando") funcionam como oráculo de existência.
- **App web como oráculo**: interceptar as chamadas do próprio painel (DevTools → HAR).
- **Convenção como hipótese**: com N endpoints identificados, induzir a gramática de naming e gerar candidatos por produto cartesiano, confirmando com probes.
- Tudo com nível de confiança: endpoints de fuzzing entram como `x-confidence: low` até confirmados por tráfego real.

Ressalva: os 92 endpoints do olist-mcp vêm do README do projeto e devem ser confirmados na execução da etapa.
