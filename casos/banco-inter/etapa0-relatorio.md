# Etapa 0 — Inventário: Banco Inter (Open Finance / Banking PJ)

Data: 2026-08-11 · Fonte primária: https://developers.inter.co

## 1. Classificação da matéria-prima

**Tipo: spec baixável (OpenAPI 3.0.3), com portal de desenvolvedor Docusaurus + Redoc.**

O portal developers.inter.co é um site Docusaurus customizado que usa o plugin
`docusaurus-plugin-redoc` (theme-redoc). Isso significa que as specs OpenAPI
**estão publicamente acessíveis como YAML cru**, sem login, em URLs previsíveis:

```
https://developers.inter.co/redocusaurus/<nome-da-spec>.yaml
```

As 9 specs foram baixadas com sucesso (HTTP 200) para `specs-yaml/`. Não é
Swagger UI nem HTML solto — é o melhor cenário possível para o pipeline.

## 2. Fontes encontradas

| Fonte | URL | Confiança |
|---|---|---|
| Specs OpenAPI 3.0.3 (9 arquivos YAML) | `https://developers.inter.co/redocusaurus/*.yaml` | **alta** — fonte primária, baixada e validada |
| Portal de desenvolvedor (Docusaurus + Redoc) | https://developers.inter.co/ | alta |
| Guias (docs): introdução, OAuth 2.0, mTLS, sandbox, webhooks, SDKs (Java/C#/PHP/Python), CNAB | https://developers.inter.co/docs/... | alta |
| Changelog datado + feed JSON | https://developers.inter.co/changelog · /changelog/feed.json | alta |
| Sitemap completo | https://developers.inter.co/sitemap.xml | alta |
| Guia de importação de Postman collection | https://developers.inter.co/docs/configurando-postman-testes/import_collection | média — collection existe, mas URL direta não foi localizada (conteúdo em SPA) |
| APIs.guru / Postman Network / GitHub oficial | — | **não encontradas** (buscas não retornaram catálogo oficial) |

**Auth para ler a doc:** nenhuma. Todo o portal, specs, changelog e guias são públicos.
(O uso da API em si exige conta PJ + certificado mTLS + OAuth 2.0 — isso é da API, não da doc.)

**Falhas registradas:** `https://developers.inter.co/openapi.yaml` e `/swagger.yaml` → 404
(os YAMLs vivem apenas sob `/redocusaurus/`). Uma busca web falhou com erro 500 do provedor
de busca (repetida com outra query).

## 3. Inventário

**112 operações** em **73 paths**, distribuídas em **8 domínios** (arquivo: `inventario.csv`):

| Domínio (spec) | Operações |
|---|---|
| API Pix (`swagger-api-pix-yaml`) | 32 |
| API Pix Automático (`swagger-api-pix-automatico-yaml`) | 28 |
| API Banking (`swagger-banking-yaml`) | 18 |
| API Cobrança Boleto com Pix (`swagger-cobranca-bolepix-yaml`) | 14 |
| API Cobrança (`swagger-cobranca-yaml`) | 10 |
| API Fórum (`swagger-api-forum-yaml`) | 6 |
| API Crédito Imobiliário (`partners-credito-imobiliario-credito-yaml`) | 2 |
| Autenticação OAuth (2 specs: banking + crédito, `POST /token`) | 2 |

Servidor de produção: `https://cdpj.partners.bancointer.com.br/<dominio>/<versao>`.
Há endpoints de sandbox dentro das próprias specs (ex.: `/sandbox/cob/pagamento` na API Pix).

Método de extração: as specs também estão embutidas no bundle JS do portal
(`JSON.parse('...')` no `main.*.js`); o script `extrair_specs.py` faz essa extração
como rota alternativa, e `gerar_inventario.py` gera o CSV. A rota canônica é o
download direto dos YAMLs.

## 4. Lacunas detectadas (o que a doc NÃO conta)

- **Rate limits só parcialmente estruturados:** existem, mas como badges de imagem
  (`img.shields.io`) embutidos em Markdown dentro de `description` — ex. "5 chamadas
  por minuto" em callbacks. Não há campo estruturado (`x-rate-limit`); exige parsing
  de texto livre. Cobertura por endpoint é desconhecida até varredura completa.
- **Webhooks/callbacks documentados em dois lugares:** guias em `/docs/webhooks/*` e
  endpoints `*/callbacks/retry` nas specs; mas os payloads de callback (o que o Inter
  envia ao cliente) não aparecem como schemas de primeira classe nas specs — risco de
  ficarem sub-documentados.
- **Versionamento frágil nas specs:** campo `info.version` está vazio (`version: ''`)
  em várias specs; a evolução é comunicada via changelog textual, não via SemVer na spec.
- **Deprecações:** sinalizadas inline (badge "DEPRECATED" em descriptions), sem campo
  `deprecated: true` consistente — precisa verificação endpoint a endpoint.
- **Exemplos de código:** existem ("recipes" com botões no portal, SDKs em 4 linguagens),
  mas não estruturados como `examples` em todas as operações.
- **Catálogo comunitário ausente:** sem presença oficial em APIs.guru/Postman Network
  encontrada — a fonte oficial é a única autoridade (bom para frescor, ruim para redundância).

## 5. Etapas do pipeline aplicáveis

| Etapa do framework | Aplica-se? | Custo estimado |
|---|---|---|
| spec → parse → grafo | **Sim, diretamente.** 9 YAMLs OAS 3.0.3 válidos e baixados | **baixo** — horas; parse com qualquer lib OAS; inventário já gerado (112 ops) |
| scraping → OASBuilder | Quase desnecessário; útil apenas para os guias (`/docs/*`: auth mTLS, webhooks, CNAB, sandbox) como enriquecimento | baixo-médio — ~30 páginas de docs estáticas renderizadas via JS (SPA, exige render ou parse do bundle) |
| fuzzing lexical | Desnecessário — há spec oficial | — |
| tráfego (HAR/mitm) | Desnecessário e inviável sem conta PJ + certificado mTLS | — |

## 6. O que este caso valida / invalida na metodologia

**Valida:**
- A etapa de descoberta vale o esforço: a URL das specs não era óbvia
  (`/redocusaurus/*.yaml` descoberta inspecionando o bundle JS), mas uma vez achada,
  o caso inteiro colapsa para "spec → parse", o caminho mais barato do pipeline.
- Portal moderno (Docusaurus/Redoc) tende a ter spec canônica por trás — a heurística
  "procure o asset YAML/JSON antes de scrapear HTML" se confirma.
- Fallback funciona: mesmo sem a URL direta, as specs estavam recuperáveis do bundle
  JS (`extrair_specs.py` as extraiu com 100% de sucesso antes de acharmos os YAMLs).

**Invalida / tensiona (ceticismo):**
- A taxonomia de 4 tipos é binária demais: este portal é híbrido (spec baixável +
  docs em SPA). Classificá-lo só como "spec baixável" esconderia que guias críticos
  (mTLS, webhooks, sandbox) NÃO estão nas specs e exigem scraping de SPA — mais caro
  que HTML solto, pois exige renderização ou engenharia reversa do bundle.
- Contagem de endpoints da spec ≠ superfície real: 112 ops na doc, mas sem credenciais
  PJ + mTLS não há como validar drift spec↔produção. Para APIs reguladas (open finance),
  "confiança alta" na spec não implica confiança na fidelidade.
- Metadados operacionais (rate limit, deprecação) em badges de imagem dentro de
  Markdown mostram que "tem spec" não elimina parsing de texto livre — o OASBuilder
  mental ainda é necessário, só que menor.

## Artefatos gravados

- `specs-yaml/` — 9 specs OpenAPI 3.0.3 (YAML, fonte primária)
- `specs/` — mesmas 9 specs em JSON (extraídas do bundle JS por `extrair_specs.py`)
- `inventario.csv` — 112 operações (colunas: id, method, path, domain, source, confidence)
- `extrair_specs.py` — extrator de specs do bundle JS do portal (pipeline reproduzível)
- `gerar_inventario.py` — gerador do inventário a partir de `specs/*.json`
- `etapa0-relatorio.md` — este relatório
