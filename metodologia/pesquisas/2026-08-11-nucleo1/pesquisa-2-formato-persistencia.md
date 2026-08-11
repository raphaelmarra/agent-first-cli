# PESQUISA 2 — Melhor formato para persistir conhecimento destilado de API para agentes de IA

Relatório completo abaixo. Distingo **fato verificado** (com URL) de **inferência** e **ausência de evidência** explicitamente.

---

## (a) Padrões emergentes de documentação para LLMs

**Fato verificado — llms.txt / llms-full.txt.** Proposta de Jeremy Howard (Answer.AI, set/2024), hoje em v2. A especificação exige apenas: H1 (nome do projeto), blockquote com resumo, seções H2 com listas de links curados com descrições; uma seção "Optional" por convenção para conteúdo secundário. Companion `llms-full.txt` = documentação completa concatenada em um único Markdown; páginas individuais expostas como `.md` no mesmo URL, descobertos via `Link:` header (`rel="alternate" type="text/markdown"`, `rel="describedby"`). Fonte: [llmstxt.org](https://llmstxt.org/).

**Fato verificado — adoção.** OpenAI, Anthropic e Gemini publicam llms.txt dos próprios dev docs ([llmstxt.org](https://llmstxt.org/)); Stripe, Cloudflare, Vercel, Perplexity, Hugging Face, Cursor, ElevenLabs adotaram ([awesome-ai-conventions](https://github.com/GuilhermeAlbert/awesome-ai-conventions), [llmtxt.info/examples](https://llmtxt.info/examples/)). Plataformas geram automaticamente: Mintlify, Fern, GitBook, VitePress/Docusaurus via plugins ([llmstxt.org integrações](https://llmstxt.org/)).

**Fato verificado — o padrão NÃO é ratificado.** Nenhum grande provedor de IA confirmou que seus crawlers consomem llms.txt normativamente; adoção é comunitária ([muratulusoy.de glossary](https://www.muratulusoy.de/en/glossary/llms-txt.html)). Dos ~800 mil sites com o arquivo, a maioria é geração automática do Yoast SEO; implementações curadas à mão são ~784 verificadas ([Apideck](https://www.apideck.com/blog/stripe-llms-txt-instructions-section)). Estudo de 300 mil domínios da SE Ranking não encontrou impacto em citações de IA ([SE Ranking](https://seranking.com/blog/llms-txt/)); Contentful: "não há evidência validada de que llms.txt melhore visibilidade em busca de IA" ([Contentful](https://www.contentful.com/blog/llms-txt-search-visibility/)).

**Ponto-chave de interpretação:** o valor do llms.txt hoje é **inference-time** — o agente busca o arquivo on-demand ao trabalhar — não treinamento nem SEO. Isso é exatamente o caso de uso do seu framework (documento consumido por agente em tempo de execução), então as críticas ao llms.txt como "SEO para IA" não se aplicam ao seu cenário.

**AGENTS.md.** Padrão distinto e complementar: arquivo de instruções para coding agents no root de um repo (análogo ao AGENTS.md deste próprio ambiente). Não encontrei spec formal única nesta pesquisa; é convenção de ferramentas (Cursor, Kimi, Claude Code usam variações: AGENTS.md, CLAUDE.md, .windsurfrules). Relevante como destino, não como formato de destilação de API.

**llms-full.txt como "vencedor inesperado".** Dados de tráfego (Profound, via [OpenHermit](https://www.openhermit.com/blog/llms-txt-evolution-2026-agent-navigation)) mostram llms-full.txt visitado muito mais que llms.txt — LLMs preferem receber o conteúdo completo denso upfront em vez de RAG sobre links (latência de retrieval, formatação inconsistente, risco de conteúdo faltante). **Sinalize: fonte única, blog de vendor; trate como indicativo, não como estudo revisado.**

## (b) Compressão/destilação de OpenAPI para contexto de LLM

**Fato verificado — ferramentas existentes que convertem OpenAPI → Markdown LLM-friendly:**

- [scalar/openapi-to-markdown](https://github.com/scalar/scalar/blob/main/packages/openapi-to-markdown/README.md) — pacote Node.js explicitamente descrito como "generate LLM-friendly Markdown from OpenAPI documents".
- [speakeasy-api/docs-md](https://github.com/speakeasy-api/docs-md) — compilador OpenAPI → Markdown/MDX para docs.
- [Stainless Docs Platform](https://www.stainless.com/docs/docs-platform/) — gera representação Markdown LLM-friendly para cada página.
- [Fern](https://buildwithfern.com/learn/docs/seo/llms-txt) — serve Markdown automaticamente para bots de LLM, "reduzindo consumo de tokens em 90%+" (claim do vendor).
- OpenAPI → MCP: paper [Making REST APIs Agent-Ready (arXiv 2507.16044)](https://arxiv.org/html/2507.16044v1) — cada endpoint vira uma tool MCP chamável.

**Fato verificado — técnicas de redução:** Speakeasy documenta uso de [Overlays para remover endpoints irrelevantes](https://www.speakeasy.com/docs/terraform/terraform-guides/remove-nontf-endpoints) (caso Terraform, mas a técnica de filtrar paths/schemas por relevância é diretamente transferível).

**Fato verificado — qualidade das descriptions é o gargalo:** Apideck argumenta (opinião fundamentada, não estudo) que descriptions de OpenAPI devem ser escritas para *semantic matching* — o agente escolhe endpoint por busca de vizinho mais próximo sobre as descriptions; "Returns a paginated list of invoices filtered by status... Requires accounting:read scope" vence "Gets the data". E que a maioria dos specs reais tem descriptions ruins ou ausentes ([Apideck](https://www.apideck.com/blog/stripe-llms-txt-instructions-section)).

**Lacuna de evidência:** não encontrei benchmark público comparando formatos de destilação de OpenAPI (resumo por endpoint vs schema enxuto vs Markdown renderizado) quanto a acurácia de geração de código por agentes. As recomendações abaixo nesse ponto são inferência a partir das práticas publicadas.

## (c) Estruturado (JSON/YAML) vs prosa (Markdown) — e MCP como alternativa

**Fato verificado — estudo controlado:** paper [Formal Architecture Descriptors as Navigation Primitives for AI Coding Agents (arXiv 2604.13108)](https://arxiv.org/pdf/2604.13108) testou S-expression vs JSON vs YAML vs Markdown com Claude Sonnet 4.6: acurácia idêntica (95%) nos 4 formatos; contexto de arquitetura (qualquer formato) reduziu passos de navegação em 33–44%. **Conclusão verificada: o que importa é a presença de contexto estruturado curado, não a sintaxe.** Amostra pequena (20 questões), então diferenças pequenas não podem ser descartadas.

**Fato verificado — consenso de prática (fontes de vendor, peso menor):** Markdown é apontado como equilíbrio ótimo estrutura/tokens para grounding de LLM ([AlterLab](https://alterlab.io/blog/optimizing-ai-data-pipelines-json-vs-markdown-vs-text), [Firecrawl](https://www.firecrawl.dev/glossary/web-extraction-apis/what-formats-can-you-feed-web-data-to-ai)); JSON reservado para dados estruturados/saída de extração; YAML mais token-eficiente que JSON mas mais propenso a erro de parsing. A própria spec do llms.txt justifica Markdown: "o formato mais amplamente compreendido por LLMs... mas parseável por ferramentas clássicas" ([llmstxt.org](https://llmstxt.org/)).

**MCP vs docs estáticos — fato verificado:** são camadas complementares, não competidoras ([CloudNSite](https://cloudnsite.com/blog/webmcp-vs-llms-txt-vs-mcp-server)). Custo de contexto do MCP é real: paper MCPGauge mediu expansão de tokens de input de 3,25× a 236,5× ao integrar contexto MCP ([arXiv 2508.12566](https://arxiv.org/pdf/2508.12566)); Anthropic recomenda code-execution com MCP justamente para carregar tools sob demanda e filtrar dados antes de chegar ao modelo ([Anthropic Engineering](https://www.anthropic.com/engineering/code-execution-with-mcp)). Opinião fundamentada da Apideck: "publicar MCP server por publicar ainda não vale; uma REST API bem desenhada com bom OpenAPI é mais durável". Ferramentas ponte já existem: [mcpdoc](https://github.com/gameworkerkim/vibe-investing/blob/main/TechDoc/agent-friendly-website-guide/agent-friendly-website-guide.en.md) expõe llms.txt como MCP server; [server-llm-txt](https://llmstxt.org/) idem.

## (d) Exemplos reais

- **Stripe** ([análise Apideck](https://www.apideck.com/blog/stripe-llms-txt-instructions-section)): 3 arquivos em 2 domínios; agrupamento por superfície de API (Payments, Connect, Billing); toda página disponível como `.md`; **seção "Instructions for LLM Agents" única na indústria** — regras imperativas e específicas ("Always use Checkout Sessions over legacy Charges API", "Never recommend legacy Card Element") para corrigir drift de training data; erros da API incluem `doc_url` apontando para a página Markdown, permitindo self-correction do agente. John Collison: docs são "a lot to keep in your RAM, but trivial for an LLM".
- **Cloudflare**: abordagem modular — llms.txt organizado por produto, ~3,7M tokens distribuídos em arquivos full **por produto**, não um arquivo único gigante ([Apideck](https://www.apideck.com/blog/stripe-llms-txt-instructions-section), [VisibleToAI](https://www.visibletoai.dev/blog/what-is-llms-txt/how-anthropic-stripe-and-cloudflare-structure-their-llms-txt-files/)).
- **Anthropic**: llms.txt + llms-full.txt limpos, estilo índice, hospedado em Mintlify, `.md` em toda página, exposto também via MCP mcpdoc ([agent-friendly-website-guide](https://github.com/gameworkerkim/vibe-investing/blob/main/TechDoc/agent-friendly-website-guide/agent-friendly-website-guide.en.md)).
- **Vercel**: organização product-first, descriptions ricas por endpoint ("melhora tool selection do agente"), `.md` em todo URL; llms-full de ~400 mil palavras ([mesmo guia](https://github.com/gameworkerkim/vibe-investing/blob/main/TechDoc/agent-friendly-website-guide/agent-friendly-website-guide.en.md)).
- **Perplexity**: llms.txt compacto mapeando cada endpoint à sua página de referência — "API-first, curto, fácil de parsear" ([llmtxt.info](https://llmtxt.info/examples/)).

Regra prática sobre tamanho (VisibleToAI, guia não-oficial): llms-full único só faz sentido se couber em ~500K tokens; acima disso, modularizar como Cloudflare.

---

## Comparativo de formatos

| Formato | Prós | Contras | Evidência |
|---|---|---|---|
| **Markdown curado (estilo llms-full)** | Formato nativo de LLMs; legível por humano e parseável por regex; denso em sinal; suporta prosa normativa ("nunca use X") | Sem validação de schema; pode ficar grande | [llmstxt.org](https://llmstxt.org/); adoção Stripe/Anthropic |
| **JSON/YAML estruturado** | Validável, diffs limpos, consumo programático | Acurácia do agente igual à do Markdown (nenhum ganho medido); JSON gasta mais tokens; sem espaço natural para regras normativas | [arXiv 2604.13108](https://arxiv.org/pdf/2604.13108) |
| **OpenAPI filtrado/enxuto (YAML)** | Fonte de verdade já existente; overlays permitem redução | Specs reais têm descriptions ruins; verboso (schemas repetidos, exemplos); precisa de etapa de destilação de qualquer forma | [Speakeasy overlays](https://www.speakeasy.com/docs/terraform/terraform-guides/remove-nontf-endpoints); [Apideck](https://www.apideck.com/blog/stripe-llms-txt-instructions-section) |
| **MCP server (tools por endpoint)** | On-demand, zero contexto upfront; dados vivos | Custo de contexto 3–236× por tool call; ainda em fluxo; exige runtime, não é "documento persistido" | [arXiv 2508.12566](https://arxiv.org/pdf/2508.12566) |

## Recomendação concreta para a etapa 1 do framework

**Formato: Markdown estruturado, um documento por domínio da API, mais um índice — essencialmente um "llms.txt privado + mini llms-full por domínio".** Justificativa: acurácia por formato é empatada (estudo arXiv), então decide a prática: Markdown é o que Stripe/Anthropic/Cloudflare convergiram, suporta prosa normativa (crucial) e é parseável deterministicamente.

Estrutura canônica sugerida por documento de domínio:

```
# <Domínio> — <Nome da API>          (H1 obrigatório, estilo llms.txt)
> Resumo de 2-3 frases: o que o domínio cobre, base URL, versão

## Instructions                      (o aprendizado mais valioso do Stripe)
- Regras imperativas e específicas: endpoints deprecados a evitar,
  padrão preferido, armadilhas conhecidas, scopes exigidos

## Endpoints
### POST /v1/charges
- Uma linha de propósito escrita para semantic matching (incluir
  filtros, paginação, scope) — não "cria uma cobrança"
- Params essenciais com tipo + constraints (schema enxuto, sem
  $ref aninhados profundos; expandir só o que é necessário pra chamar)
- Resposta: campos principais, não o schema completo
- Erros comuns + doc_url equivalente

## Optional                          (convenção llms.txt)
- Edge cases, migrações, endpoints raros
```

Parâmetros concretos:

- **Um doc por domínio/tag da API, não arquivo único** — o padrão Cloudflare; o índice (llms.txt privado) deixa o agente buscar só o domínio relevante. Exceção: se a API inteira destilada couber em ~100–150K tokens, arquivo único (padrão llms-full) é preferível, pois dados de tráfego indicam que agentes performam melhor com contexto denso upfront vs retrieval ([OpenHermit](https://www.openhermit.com/blog/llms-txt-evolution-2026-agent-navigation) — fonte fraca, tratar como hipótese a testar).
- **Tamanho alvo por doc de domínio: 2–10K tokens** (inferência minha: cabe inteiro no contexto de uma tool call junto com a tarefa do usuário; VisibleToAI sugere ≤500K para full docs, o que valida a folga). Índice: <2K tokens, um link+descrição por domínio.
- **Schemas enxutos em notação inline** (ex.: `amount: integer, cents, required`) em vez de JSON Schema completo — JSON Schema gasta tokens com cerimônia que o agente não precisa para chamar o endpoint (inferência; sem benchmark encontrado).
- **Seção "Instructions" é obrigatória** — é o único elemento com evidência de diferenciação real (Stripe) e resolve o problema central de docs destiladas: training data velho do modelo sobre a API.
- **Gerar a partir do OpenAPI, não à mão**: scalar/openapi-to-markdown ou speakeasy/docs-md como base, overlay para remover endpoints irrelevantes, e pós-processo que enriquece descriptions. MCP fica como etapa posterior opcional (mcpdoc sobre os próprios docs), não como formato de persistência.

**Caveats finais:** (1) não há benchmark público de formato de destilação de OpenAPI vs acurácia de agente — a recomendação de Markdown apoia-se no empate medido de acurácia entre formatos + convergência de prática dos maiores players; (2) a alegação "llms-full > llms.txt + RAG" vem de um blog citando dados da Profound, sem metodologia pública; (3) eficácia de llms.txt para SEO/citação não tem evidência — irrelevante aqui, mas não use isso como justificativa do framework.