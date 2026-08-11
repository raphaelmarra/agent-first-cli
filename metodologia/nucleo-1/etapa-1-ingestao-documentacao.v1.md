# Etapa 1 (v1) — Ingestão de documentação de API

> **Status: v1 substituída.** Versão atual desta etapa: `etapa-1-grafo-dependencias.md`. Este documento é o draft original, mantido como registro.
> Receber uma API raw (swagger, HTML, marketing page) e transformá-la em documentos legíveis por agente.
> Pesquisa executada via swarm em 2026-08-11 (3 frentes). Fontes citadas inline.
> Relatórios brutos em `metodologia/pesquisas/2026-08-11-nucleo1/`.

## O problema, descrito direito

Um agente que recebe a documentação de uma API real enfrenta 4 matérias-primas possíveis — e o Tiny exemplifica todas:

1. **Spec OpenAPI baixável** (Tiny v3: `https://erp.tiny.com.br/public-api/v3/swagger/swagger.json`) — estruturada mas com ruído: descriptions vazias, path params inconsistentes, quase sem exemplos de body.
2. **Páginas HTML soltas** (Tiny v2: `api-docs.erp.olist.com/api-v2/*` — as antigas `tiny.com.br/api-docs/api2-*` estão 404 desde ago/2026) — com exemplos bons, mas sem índice máquina-legível e com histórico de migração de URLs. Exige scraping.
3. **Swagger UI** — renderiza a spec, mas é pra humano; o agente precisa descobrir a URL do JSON por trás.
4. **Página de marketing** (`tiny.com.br/api-docs/api` hoje) — beco sem saída que parece documentação.

E mesmo a melhor matéria-prima (spec OpenAPI) **não contém o que o agente mais precisa**: quais endpoints dependem de quais (`criar_pedido` consome IDs de `pesquisar_cliente`/`pesquisar_produto`), o que está deprecado, rate limits, webhooks, e as armadilhas conhecidas. Isso existe — quando existe — na cabeça de quem já integrou.

## O objetivo desta etapa

> Dada qualquer fonte de documentação de API, produzir: (1) um **mapa da API** — domínios, endpoints e grafo de dependências; (2) **documentos destilados por domínio**, otimizados para leitura por agente em tempo de execução; (3) registro explícito das **lacunas** (o que a doc não diz e precisará ser descoberto por teste).

## O COMO — validado por pesquisa

### 1. Mapear interconexões: MECE vale? DARAP existe?

- **MECE: válido como régua de qualidade, não como método de descoberta.** Não há literatura aplicando MECE a endpoints (inferência dos pesquisadores). Uso correto: cada endpoint em exatamente um domínio (por **recurso primário**, não por consumidor — senão a exclusividade quebra), nenhum órfão. As `tags` do OpenAPI já são essa partição na prática.
- **DARAP/DARP: não existe** como metodologia (só Dial-a-Ride Problem, protocolos de rádio, etc.). Se foi sigla sua, o conceito que você descreveu ("consumidores e dependentes") existe com outro nome: **inferência de dependências produtor–consumidor** — e é exatamente o campo mais maduro da pesquisa.

### 2. A metodologia de correlação entre endpoints (o que o mercado/academia validaram)

| Técnica | O que faz | Fonte |
|---|---|---|
| **Inferência produtor–consumidor (RESTler, Microsoft, ICSE 2019)** | Analisa a spec estaticamente: response de A alimenta parâmetro de B → gera grafo de dependências | [paper](https://patricegodefroid.github.io/public_psfiles/icse2019.pdf) |
| **Operation Dependency Graph (ODG)** | Modelo formal de dependências de dados entre operações | [KAT/related work](https://arxiv.org/html/2407.10227v1) |
| **KAT (2024)** | Usa LLM para construir o grafo quando a heurística falha (specs mal documentadas — nosso caso BR) | [arXiv 2407.10227](https://arxiv.org/abs/2407.10227) |
| **NLPtoREST / RestCT** | Extrai dependências do texto em linguagem natural da doc (para quando não há spec) | [citados em DynER](https://www.mdpi.com/2079-9292/13/17/3476) |
| **WuppieFuzz (2025)** | Exporta o grafo como Markdown/Mermaid; valida arestas executando a API | [arXiv 2512.15554](https://arxiv.org/html/2512.15554v1) |

**Pipeline recomendado (3 camadas):**
1. **Categorização** — agrupar por recurso/domínio de negócio (tags OpenAPI + DDD como referência), MECE como auditoria da partição.
2. **Grafo de dependências** — heurística produtor–consumidor (matching de schemas) + fallback LLM (estilo KAT) para os casos que a heurística não resolve.
3. **Validação dinâmica (fase 2)** — confirmar arestas executando sequências contra a API real.

### 3. Formato de persistência (o que salvar)

Evidência central: estudo controlado ([arXiv 2604.13108](https://arxiv.org/pdf/2604.13108)) mediu **acurácia idêntica (95%) entre Markdown, JSON, YAML e S-expr** para agentes — o que importa é a **presença de contexto estruturado curado**, não a sintaxe. Com empate técnico, decide a prática: Stripe, Anthropic e Cloudflare convergiram em **Markdown estruturado** ([análise Apideck](https://www.apideck.com/blog/stripe-llms-txt-instructions-section)).

**Formato adotado: "llms.txt privado + um doc por domínio"** (padrão Cloudflare; arquivo único só se a API inteira destilada couber em ~100–150K tokens).

Estrutura canônica por doc de domínio:

```markdown
# <Domínio> — <API>
> Resumo 2-3 frases: escopo do domínio, base URL, versão

## Instructions          ← o aprendizado mais valioso do Stripe: regras
- imperativas ("sempre use X", "nunca use Y"), armadilhas, scopes

## Endpoints
### POST /pedidos
- Propósito em 1 linha escrito para semantic matching (não "cria pedido")
- Params essenciais inline enxutos (não JSON Schema cerimonioso)
- Resposta: campos principais | Erros comuns + referência
- Produz: pedido.id → Consumido por: /pedidos/{id}/lancar-estoque   ← arestas do grafo

## Optional              ← edge cases, endpoints raros
```

- **Tamanho alvo:** 2–10K tokens por doc de domínio; índice <2K.
- **Seção "Instructions" é obrigatória** — único elemento com diferenciação real (Stripe) e resolve training-data velho do modelo.
- Gerar a partir da spec (ferramentas: [scalar/openapi-to-markdown](https://github.com/scalar/scalar), [speakeasy/docs-md](https://github.com/speakeasy-api/docs-md)), nunca à mão; MCP fica como camada posterior opcional, não como formato de persistência (custo de contexto de tool calls: 3–236×, [arXiv 2508.12566](https://arxiv.org/pdf/2508.12566)).

**Caveat honesto:** não existe benchmark público de formato de destilação vs acurácia de agente. A escolha Markdown = empate medido + convergência de prática dos maiores players.

## Matéria-prima real do caso Tiny (levantamento factual)

| Item | v3 | v2 |
|---|---|---|
| Spec máquina-legível | ✅ `swagger.json` (28 tags: Pedidos, Produtos, Contatos, Lista de Preços...) | ❌ só HTML `api2-*` |
| Auth | OAuth2 Authorization Code + Bearer (Keycloak) | token estático por request |
| Erros | HTTP codes reais + `ErrorDTO` | envelope `retorno` no body com HTTP 200 |
| Exemplos | quase ausentes | bons, por página |
| Webhooks / rate limits | **não documentados** (lacuna) | idem |
| Bônus | spec já indexada no [Context7](https://context7.com/websites/erp_tiny_br_public-api_v3) | catálogo comunitário [olist-mcp](https://github.com/mauriciogior/olist-mcp) |

Lacunas confirmadas do Tiny que a etapa 1 deve registrar: rate limits, webhooks, exemplos de body, path params inconsistentes, descriptions vazias. **A etapa 1 não inventa resposta — marca a lacuna para descoberta por teste.**

## Decisões pendentes (para o Gouve)

- [ ] "DARAP": era sigla sua? Se sim, o que significa? (o conceito existe como produtor–consumidor; se a sua sigla captura algo a mais, quero incorporar)
- [ ] v1 da etapa processa **só OpenAPI** (Tiny v3) ou já inclui **scraper HTML→spec** (Tiny v2) como segundo exemplo indutivo?
