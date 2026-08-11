# Etapa 0 — Inventário da matéria-prima: ERP Olist Tiny

Data: 2026-08-11. Executada sobre a API pública do ERP Olist Tiny (v3 e v2 legada).

## Resumo executivo

- **Existe spec OpenAPI baixável e pública (sem auth)**: `https://erp.tiny.com.br/public-api/v3/swagger/swagger.json` (OpenAPI 3.0.0, ~1,1 MB, baixada com sucesso).
- A spec v3 contém **197 endpoints em 28 domínios** e 345 schemas — matéria-prima de tipo 1 (spec baixável), o melhor cenário do framework.
- A v2 legada **não tem spec**; é documentada em HTML solto (tipo 2) no portal GitBook `api-docs.erp.olist.com` (seção `/api-v2/*`). URLs antigas `tiny.com.br/api-docs/api2-*` retornam **404** (documentação migrou).
- Ground truth comunitário confirmado: `github.com/mauriciogior/olist-mcp` (Olist API v2 MCP). Terceiros relatam 168 tools geradas da OpenAPI (mcpmarket/opastorello) — número defasado vs. os 197 atuais, indicando que a spec é atualizada e cópias envelhecem rápido.

## Artefatos gravados

| Arquivo | Conteúdo |
|---|---|
| `tiny-v3-swagger.json` | Spec OpenAPI 3.0.0 oficial, baixada em 2026-08-11 |
| `inventario.csv` | 197 endpoints (id, method, path, operationId, domain, source, confidence) |
| `etapa0-relatorio.md` | Este relatório |

## Classificação da matéria-prima (4 tipos do framework)

| Fonte | Tipo | Observação |
|---|---|---|
| `erp.tiny.com.br/public-api/v3/swagger/swagger.json` | **1 — Spec baixável** | OpenAPI 3.0.0, pública, sem auth |
| `erp.tiny.com.br/public-api/v3/swagger/index.html` | **3 — Swagger UI** | Aponta para o `swagger.json` acima (mesma matéria-prima) |
| `api-docs.erp.olist.com` (v3 e `/api-v2/*`) | **2 — HTML solto** | Portal GitBook; v2 só existe aqui |
| `tiny.com.br/api-docs/api2-*` | **2 — HTML solto (morto)** | 404; links antigos quebrados |

## Fontes encontradas

| Fonte | URL | Confiança | Notas |
|---|---|---|---|
| Swagger JSON v3 (oficial) | https://erp.tiny.com.br/public-api/v3/swagger/swagger.json | Alta | 200 OK, 197 ops, 345 schemas, bearerAuth |
| Portal GitBook oficial v3 | https://api-docs.erp.olist.com/ | Alta | Guias: criar aplicativo, OAuth, permissões |
| Portal GitBook v2 legada | https://api-docs.erp.olist.com/api-v2/notas-fiscais/obter-xml | Alta | 200 OK; endpoints `POST api.tiny.com.br/api2/*.php` |
| URLs antigas v2 | https://tiny.com.br/api-docs/api2-lista-pedidos.php | — | **404 — falha registrada** |
| olist-mcp (ground truth v2) | https://github.com/mauriciogior/olist-mcp | Média-alta | Repo existe (README 200); catálogo de 92 endpoints v2 |
| MCP de terceiros (v3) | https://mcpmarket.com/server/olist-erp | Média | "168 tools geradas da OpenAPI" — defasado vs. 197 |
| APIs.guru | https://api.apis.guru/v2/list.json | — | **Não listada** (único "tiny" é tinyuid.com, sem relação) |
| Postman Network | — | — | Não verificada em profundidade nesta etapa |

## Inventário v3 (extraído da spec)

- **197 endpoints** (GET/POST/PUT/PATCH/DELETE), **28 domínios**, **345 schemas**.
- Top domínios: CRM 25, Produtos 23, Notas 17, Pedidos 17, Ordem de Serviço 12, Contatos 11, Orçamentos 11, Ordem de Compra 11, Contas a pagar 10, Contas a receber 10, Expedição 8; cauda longa com 18 domínios de 1–6 endpoints.
- Servidor: `https://api.tiny.com.br/public-api/v3`. Auth: `bearerAuth` (OAuth2).

## Lacunas detectadas (o que a doc NÃO conta)

- **Rate limits**: zero ocorrências de "rate limit"/"429" na spec — ausência total de documentação de limites. Lacuna crítica para agentes.
- **Webhooks**: zero ocorrências de "webhook" na spec v3 (a Olist oferece webhooks no produto; a doc da API não os descreve aqui).
- **Deprecações**: nenhum endpoint marcado `deprecated` na v3; a **deprecação da v2 inteira** não é sinalizada na spec v3 nem há guia de migração v2→v3 visível na superfície raspada.
- **Exemplos**: spec tem schemas, mas a cobertura de exemplos por operação precisa ser medida na Etapa seguinte (não verificado exaustivamente).
- **v2 sem spec**: 92 endpoints v2 (ground truth comunitário) existem só em HTML; inventário completo exigiria scraping ou o catálogo do olist-mcp.

## Etapas do pipeline aplicáveis e custo estimado

| Etapa | Aplicável? | Custo estimado |
|---|---|---|
| spec → parse → grafo | **Sim (v3)** | Baixo: horas. Spec válida parseada com script trivial (feito nesta etapa). |
| scraping → OASBuilder | **Sim (v2)** | Médio-alto: dias. ~92 páginas GitBook com tabelas de parâmetros semi-estruturadas; formato regular ajuda. |
| fuzzing lexical | Parcial | Baixo-médio: útil para reconciliar nomes v2 (`nota.fiscal.obter.xml.php`) ↔ v3 (`/notas-fiscais/{id}/xml`) e detectar endpoints v3 não documentados no GitBook. |
| tráfego (proxy/HAR) | Opcional | Alto (requer conta + OAuth app); só justificável para validar rate limits e comportamentos não documentados. |

## O que esta API valida / invalida na metodologia (cético)

**Valida:**
- O pipeline "spec → grafo" no melhor caso é quase gratuito: descoberta do `swagger.json` levou 2 requests (index.html → initializer.js → swagger.json) e o inventário completo saiu em um script.
- A distinção v3-spec/v2-HTML confirma que o framework precisa tratar **múltiplas gerações de API** com matérias-primas de tipos diferentes na mesma empresa.
- Cópias comunitárias defasam (168 vs 197): a fonte primária viva deve ter precedência — ground truth comunitário serve para v2 (única fonte estruturada), não para v3.

**Invalida / tensiona:**
- "Spec baixável ⇒ documentação completa" é falso: rate limits, webhooks e guias de auth ficam **fora** da spec, no GitBook. Pipeline não pode parar no parse da spec.
- "Swagger UI ⇒ spec acessível" não é automático: a URL da spec depende de ler `swagger-initializer.js`; heurística de descoberta precisa contemplar isso.
- A contagem de "92 endpoints v2" do ground truth comunitário não foi reverificada contra as ~30+ páginas `/api-v2/*` nesta etapa — aceitar o número como fato seria erro; ele entra como hipótese a validar na Etapa 1 (scraping de amostra + reconciliação).

## Falhas registradas (não-invenção de dados)

- `tiny.com.br/api-docs/api2-lista-pedidos.php` → 404 (URLs antigas v2 mortas).
- APIs.guru não lista a API do Tiny/Olist.
- Nenhuma doc exigiu login para leitura (spec e GitBook públicos).
