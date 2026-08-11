# Pesquisa B — Formato de persistência de grafo de API e pipeline de render

> Swarm 2026-08-11 (frente B). Fontes citadas inline.

## (a) Formatos/padrões existentes

**Arazzo (OpenAPI Initiative)** — o mais relevante. É a spec oficial para "sequências de chamadas de API e suas dependências para alcançar um outcome", em YAML/JSON máquina-legível. v1.0.1 (2024) e v1.1.0 (mai/2026, com suporte a AsyncAPI). Estrutura-chave ([spec.openapis.org/arazzo/latest.html](https://spec.openapis.org/arazzo/latest.html)):

- `sourceDescriptions[]`: documentos OpenAPI/AsyncAPI/Arazzo referenciados (typed sources).
- `workflows[]`: cada um com `workflowId` (identificador estável), `inputs`, `steps[]`, `outputs`.
- `steps[]`: `stepId`, `operationId` **ou** `operationPath` (referência à operação na source description), `parameters`, `requestBody`, `successCriteria` (expressões), `onSuccess`/`onFailure` (goto/retry/end).
- **Passagem de dados entre passos** via runtime expressions (`$steps.foo.outputs.bar`, `$response.body#/id`) — exatamente o modelo producer→consumer das nossas arestas `consumes/produces`.

Adoção: [Bump.sh suporta](https://docs.bump.sh/help/mcp-servers/specification-support/arazzo-support/), [Speakeasy gera SDKs/guias](https://apiscout.dev/guides/openapi-arazzo-workflow-spec-2026), [Jentic usa como formato de orquestração de agentes](https://jentic.com/blog/building-reliable-api-workflows-with-arazzo), [Marmelab para codegen assistido por IA](https://marmelab.com/blog/2026/02/02/arazzo-a-documentation-helper-for-generating-client-code-using-ai.html). Ecossistema de tooling ainda jovem (2026) — é a recomendação universal: adotar para valor imediato (docs), não esperar maturidade total.

**OpenAPI Overlays v1.0/v1.1** ([spec](https://learn.openapis.org/overlay/), [guia pb33f](https://pb33f.io/libopenapi/overlays/)) — documento YAML de ações (`target` em JSONPath RFC 9535 + `update`/`remove`) sobre um OpenAPI base. Padrão consagrado de "fonte única + camadas derivadas sem editar o original" — diretamente análogo ao nosso modelo grafo-canônico → Markdown derivado. Tooling: `redocly join --overlay`, `npx zuplo openapi overlay`, libopenapi.

**CycloneDX / SPDX** — analogia perfeita para grafo com provenance: SBOM é um grafo dirigido de componentes com `evidence` (identity evidence: como a ferramenta sabe que o componente existe), `pedigree`, confidence implícita e `dependsOn` refs ([guia OWASP](https://cyclonedx.org/guides/sbom/use_cases/), [cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Dependency_Graph_SBOM_Cheat_Sheet.html)). O modelo `evidence.identity` do CycloneDX valida nosso campo `evidence`.

## (b) Grafos acadêmicos com evidência/confiança

- **ODG do RestTestGen** ([Viglianisi et al.](https://arxiv.org/pdf/2108.08196.pdf), [tese TU Wien](https://repositum.tuwien.at/bitstream/20.500.12708/188203/1/Haider Daniel - 2023 - Improving REST API Robustness Through Continuous Fuzzing...pdf)): G=(N,V), nó=operação OpenAPI, aresta n2→n1 sse campo comum entre resposta de n1 e input de n2 (match por nome+tipo). **ODG é atualizado em runtime com feedback de execução** — validação empírica das arestas inferidas.
- **RESTler**: compiler infere producer–consumer da spec e confirma dinamicamente com feedback das respostas ([artigo](https://arxiv.org/html/2407.10227v1)).
- **Morest (RPG)**: estende ODG adicionando **schemas como nós** e atualização dinâmica em runtime ([arXiv](https://arxiv.org/pdf/2204.12148.pdf)).
- **OpenAPI `links`** — mecanismo nativo e subutilizado da própria spec para declarar dependência explícita operação→operação (domínio-experto, usado no EvoMaster, [artigo](https://arxiv.org/html/2604.01759v1)).

Lição consolidada: toda a literatura trata dependência inferida como **hipótese que precisa de confirmação dinâmica** — exatamente nosso trio `confidence`/`evidence`/`validated`.

## (c) Render e lint

- Lint OpenAPI: **vacuum** (pb33f, mais rápido) vs **Spectral** (Stoplight, mais flexível/custom rulesets) vs **Redocly** — comparativo: [cloudappi.net](https://cloudappi.net/en/vacuum-spectral-redocly-linter-apis-en/), [Speakeasy](https://www.speakeasy.com/blog/why-we-built-our-own-openapi-linter). Para o grafo custom: JSON Schema + validador (ajv / `check-jsonschema`) e regras de integridade via Spectral com documento custom ou script próprio.
- Render docs-from-spec: **widdershins** (OpenAPI→Markdown), **Redocly** (docs + `join`/overlays), **Scalar** (docs modernas), **Speakeasy** (SDKs + docs). Para Arazzo: Bump.sh renderiza workflows. Para grafo→Markdown por domínio: gerador simples (template Nunjucks/Handlebars) sobre o YAML — é o padrão docs-as-code (como widdershins faz com templates).

## (d) Identificadores estáveis

- `operationId`: único, case-sensitive, RECOMMENDED seguir convenções de programação ([spec](https://swagger.io/specification/), [Speakeasy](https://www.speakeasy.com/blog/how-to-set-operationid/), [Redocly](https://redocly.com/blog/operationid-is-api-design)); limite ~30 chars, alfanumérico+hífen/underscore ([APIMatic](https://docs.apimatic.io/rulesets/openapi-v3-syntax-linting/valid-operation-id-naming-conventions/)).
- Fallback canônico quando não há operationId: `METHOD /path` (ex: `GET /pets/{petId}`) — é o identificador usado por todo o tooling acadêmico. Arazzo aceita ambos (`operationId` ou `operationPath` JSONPath).

---

## Recomendação concreta

**Formato**: YAML (diff-friendly), um arquivo por domínio ou arquivo único com `domains:`. Estrutura inspirada em Arazzo (`sourceDescriptions` + referências a operações) + CycloneDX (`evidence`/`confidence`) + ODG (producer→consumer com feedback).

**Nó (endpoint) — campos obrigatórios:**

```yaml
id: "petstore.getPetById"        # operationId ou "GET /pets/{petId}" — estável
method: GET                       # derivado/verificável
path: /pets/{petId}
domain: pets
source:                           # provenance do nó
  kind: openapi                   # openapi | arazzo | manual | observed
  ref: ./openapi/petstore.yaml    # sourceDescription estilo Arazzo
summary: "Fetch a pet"
produces: ["petId", "pet"]        # campos de resposta (saida)
consumes: ["petId"]               # campos de entrada
```

**Aresta — campos obrigatórios:**

```yaml
from: petstore.listPets           # producer
to: petstore.getPetById           # consumer
type: consumes                    # consumes | produces | writes | auth | sequence
field: petId                      # o dado que flui (como links/ODG)
confidence: 0.9                   # 0..1; inferida < 1
evidence:                         # estilo CycloneDX evidence.identity
  - kind: openapi-schema-match    # schema-match | runtime-trace | manual | arazzo-step
    ref: "listPets.responses.200.petId → getPetById.parameters.petId"
validated: false                  # confirmada por execução (feedback dinâmico ODG)
validatedAt: null
```

**Pipeline**: (1) fonte única `graph/*.yaml` → (2) validação JSON Schema (ajv/check-jsonschema) + regras de integridade (IDs resolvíveis, operationId único, arestas `validated` exigem `validatedAt`) — Spectral funciona com ruleset custom, ou script único; (3) render por domínio via templates (Nunjucks) → `docs/domains/<domain>.md`; (4) opcionalmente exportar workflows-chave como documentos **Arazzo** para interop com Bump.sh/Speakeasy/agentes. Alinhar IDs com `operationId`/`METHOD path` garante compatibilidade com qualquer tooling OpenAPI futuro.
