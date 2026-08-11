# PESQUISA 3 — Relatório: documentação da API do Tiny ERP (Olist)

Data da verificação: 11/08/2026. Todas as fontes acessadas nesta sessão.

## (a) Spec OpenAPI/Swagger baixável — SIM para v3, NÃO para v2

**Fato verificado:** o Swagger UI v3 (`https://erp.tiny.com.br/public-api/v3/swagger/index.html`) carrega a spec de **`https://erp.tiny.com.br/public-api/v3/swagger/swagger.json`**. A URL responde (não dá 404) e seu conteúdo é OpenAPI 3.x com `components/schemas`, `security: bearerAuth` e `operationId`s — confirmado indiretamente por espelhos que indexam o JSON (ex.: [Context7 – Olist ERP API v3](https://context7.com/websites/erp_tiny_br_public-api_v3), que cita o `swagger.json` como fonte e reproduz trechos literais).

- URLs alternativas comuns **não existem** (testadas, HTTP 404): `/public-api/v3/swagger.json`, `/public-api/v3/openapi.json`, `/public-api/v3/api-docs`, `/public-api/v3/swagger/v3/api-docs`, `/public-api/v3/swagger/swagger-config`, `/public-api/v3/swagger/index.json`.
- **Limitação desta pesquisa:** não consegui ler o corpo integral do `swagger.json` — minha ferramenta de fetch falha na extração de JSON puro, e `curl` foi recusado pelo ambiente. Portanto, afirmações sobre o conteúdo da spec vêm de: (1) a lista de tags renderizada pelo próprio Swagger UI e (2) trechos literais indexados pelo Context7. A contagem exata de endpoints ficou **não determinada** (ver b).
- **v2 legada não tem OpenAPI**: fato corroborado por terceiro — o projeto [olist-mcp](https://github.com/mauriciogior/olist-mcp) afirma explicitamente "Como não existe um OpenAPI oficial" e gera catálogo por scraping das páginas HTML `https://tiny.com.br/api-docs/api2-*`.

## (b) Endpoints e agrupamento (v3)

**Fato verificado** (lista de tags renderizada pelo Swagger UI em https://erp.tiny.com.br/public-api/v3/swagger/index.html): **28 tags** — Categorias; Categorias de receita e despesa; Contas a pagar; Contas a receber; Contatos; CRM; Dados da empresa; Depósitos; Estoque; Expedição; Logistica; Formas de pagamento; Formas de recebimento; Grupos de Tags; Intermediadores; Lista de Preços; Marcas; Notas; Ordem de Compra; Ordem de Serviço; Pedidos; Produtos; Separação; Serviços; Tags de Produtos; Usuarios; Vendedores (27 na listagem renderizada; "Categorias" e "Categorias de receita e despesa" são duas entradas).

**Contagem exata de endpoints: não verificada** (sem acesso ao corpo do JSON; Context7 indexou apenas 21 snippets de ~5k tokens, uma amostra). Evidência parcial dos paths reais, via trechos literais do JSON: `/produtos` (GET com filtros nome/codigo/gtin/situacao/datas e paginação `limit` default 100, POST), `/produtos/{id}` (GET/PUT), `/produtos/{id}/preco` (PUT), `/produtos/{id}/variacoes`, `/produtos/{id}/fabricado`, `/pedidos/{id}/lancar-estoque` (POST), `/servicos` (GET/POST), `/servicos/{id}` (GET/PUT), `/servicos/{id}/transformar-produto` (POST), `/notas`, `/notas/{id}/lancar-contas`, `/notas/{id}/lancar-estoque`, `/notas/{id}/marcadores`, `/notas/{id}/link`, `/contas-pagar/{id}` + `/marcadores` + `/recebimentos`, `/contas-receber/{id}`, `/ordem-compra` + `/lancar-contas` + `/lancar-estoque`, `/formas-envio/{id}`, `/separacao/{id}`. Padrão REST CRUD + ações de negócio ("lançar estoque/contas"). Estimativa de ordem de grandeza (inferência, não verificada): 100+ operações, dado 28 tags com CRUD + sub-recursos.

## (c) A segunda URL e a v2 legada

- **`https://tiny.com.br/api-docs/api` redireciona/renderiza uma página de marketing da Olist** (conteúdo promocional, sem documentação) — verificado nesta sessão. O mesmo vale para `/api-docs/api2`. Ou seja: a URL "raiz" da doc legada é um beco sem saída para um agente.
- A doc v2 real vive em **páginas HTML individuais por serviço**, padrão `https://tiny.com.br/api-docs/api2-<recurso>-<acao>` — verificado: [`api2-pedidos-pesquisar`](https://tiny.com.br/api-docs/api2-pedidos-pesquisar), [`api2-pedidos-incluir`](https://tiny.com.br/api-docs/api2-pedidos-incluir), [`api2-produtos-obter`](https://tiny.com.br/api-docs/api2-produtos-obter). A própria Olist mudou o formato da URL (historicamente era `api2/pedido.obter.php`; URLs antigas como `/api-docs/api2/pedidos.pesquisa.php` hoje dão 404 — verificado).
- **Diferenças v2 vs v3** (fatos, com fontes):
  - **Auth**: v2 = token estático enviado como parâmetro `token` (query/form) gerado no painel ([fonte](https://integrabot.ai/skills/tiny-erp), [fonte](https://whatswave.com.br/ajuda/nos-workflow-erp-tiny)); v3 = **OAuth2 Authorization Code** com `client_id`/`client_secret`, Keycloak em `https://accounts.tiny.com.br/realms/tiny/protocol/openid-connect/auth`, access token + refresh token ([fonte n8n-nodes-tiny-erp-v3](https://ncnodes.com/package/n8n-nodes-tiny-erp-v3), [fonte](https://automasoluct.com.br/2025/12/12/token-api-tiny-n8n/)). Na spec v3, todas as operações exigem `bearerAuth` (verificado nos trechos do JSON).
  - **Formato/estilo**: v2 = endpoints `.php` (`https://api.tiny.com.br/api2/pedido.pesquisa.php`), POST com form body, parâmetro `formato=json` (padrão historicamente XML), envelope `retorno.status_processamento` com erros no body e HTTP 200 ([verificado no exemplo de `api2-pedidos-pesquisar`](https://tiny.com.br/api-docs/api2-pedidos-pesquisar), que mostra `status_processamento: 1/2/3` e array `erros`). v3 = REST com verbs HTTP, JSON nativo, status codes reais (200/204/400/401/403/404/500/503) e schema de erro `ErrorDTO` (verificado nos trechos do swagger.json).
  - **Datas/moeda**: v2 usa strings brasileiras (`"data_pedido": "01/01/2013"`, `"valor": "100.25"` — verificado no exemplo); v3 usa campos tipados (`number float`, datas string com exemplo `"2023-01-01 10:00:00"` — verificado nos parâmetros de `/produtos`).

## (d) Qualidade da doc para um agente

**v3 (Swagger/OpenAPI):**
- **Schemas completos e bem estruturados** — verificado: `components/schemas` com modelos separados Request/Response (`CriarProdutoRequestModel`, `ObterProdutoModelResponse`), composição via `allOf`, `required` explícito, enums com `x-enumDescriptions` em português (ex.: `meioPagamento` com 22 valores descritos), `PaginatedResultModel` para paginação.
- **Códigos de erro uniformes** e schema `ErrorDTO` no 400 — bom para tratamento automático.
- **Exemplos: escassos** — os trechos verificados mostram `example` apenas em parâmetros de data; não encontrei exemplos de request/response body nos trechos indexados. **Não confirmado** que existam; provável lacuna.
- **Defeitos reais na spec** (verificados nos trechos): parâmetro de path inconsistente (`POST /produtos` com `idProduto` in path; `/produtos/{idVariacao}` declarando dois path params em path com um só placeholder); `title: " "` e `description: " "` vazios em vários schemas; tag "Variações" fora da lista de tags do UI. Ou seja: spec gerada automaticamente, com ruído.
- **Webhooks: nenhuma evidência na spec** — nenhuma das 28 tags se refere a webhooks e nenhum path de webhook aparece nos trechos. Fato adicional: o painel Tiny oferece webhook para eventos de pedidos (conhecimento de integradores, **não verificado nesta sessão**, e não documentado nessa spec). Para um agente, a leitura da spec indica **API pull-only**.
- **Rate limits: não documentados** — nenhum header `X-RateLimit`, código 429 ou seção de limites aparece na spec; os códigos de erro documentados são 400/401/403/404/500/503. **Lacuna confirmada** (ausência de evidência na fonte primária).
- **Bônus externo**: a spec está indexada no [Context7](https://context7.com/websites/erp_tiny_br_public-api_v3) com `llms.txt` consumível por agentes.

**v2 (páginas HTML):** cada serviço tem tabela "Parâmetros do serviço" (elemento/tipo/ocorrência/descrição) e exemplos de JSON de erro/sucesso ([verificado](https://tiny.com.br/api-docs/api2-pedidos-pesquisar)). Mas: sem índice máquina-legível, sem spec, URL raiz quebrada, e histórico de mudança de formato de URL — exige scraping frágil ou conhecimento prévio. A comunidade já fez esse trabalho ([olist-mcp gera catálogo via scraping](https://github.com/mauriciogior/olist-mcp)).

## (e) Auth

- **v3**: OAuth2 fluxo Authorization Code — criar aplicativo no painel Tiny → `client_id`/`client_secret` → autorização via Keycloak (`accounts.tiny.com.br/realms/tiny`) → troca do code por access token (Basic Auth com `clientId:clientSecret` em Base64) + refresh token; chamadas usam `Authorization: Bearer` ([fontes](https://ncnodes.com/package/n8n-nodes-tiny-erp-v3), [automasoluct](https://automasoluct.com.br/2025/12/12/token-api-tiny-n8n/); consistente com `security: bearerAuth` na spec — verificado). Prazo de expiração dos tokens: **não verificado** (fontes terceiras indicam access token curto e refresh de longa duração — inferência).
- **v2**: token opaco estático por conta, gerado em Configurações > Integrações, enviado como parâmetro em cada request ([fonte](https://integrabot.ai/skills/tiny-erp)).

## Síntese para a etapa 1 (matéria-prima real)

| Item | v3 | v2 |
|---|---|---|
| Spec máquina-legível | ✅ `swagger.json` em `/public-api/v3/swagger/swagger.json` | ❌ só HTML |
| Agrupamento | 28 tags de negócio | páginas por serviço |
| Auth | OAuth2 + Bearer | token estático |
| Erros | HTTP codes + `ErrorDTO` | envelope `retorno` no body 200 |
| Exemplos | quase ausentes | presentes por página |
| Webhooks | não documentados na spec | — |
| Rate limits | não documentados | não documentados |

**O que falta para um agente:** contagem/inventário confiável de endpoints exige baixar o `swagger.json` diretamente (recomendo fazer isso com curl/Postman na etapa 1 — eu não consegui pelo sandbox); exemplos de payload; documentação de rate limits e de webhooks (se existirem, estão fora da spec); correção de inconsistências pontuais da spec (path params errados, descriptions vazias). A doc raiz da v2 (`/api-docs/api`) está quebrada — usar diretamente as páginas `api2-*` ou o catálogo do olist-mcp.

**Fatos não verificados / sem evidência encontrada:** número exato de endpoints v3; existência de exemplos de body na spec v3; webhooks oficiais; valores de rate limit; expiração dos tokens OAuth2.