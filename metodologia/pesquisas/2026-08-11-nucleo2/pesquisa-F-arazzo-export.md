# Pesquisa F — Arazzo a fundo: a spec lida de verdade e a estratégia de export do N2

> **Frente F da Onda 2 do Núcleo 2 (2026-08-11).** Pergunta central: o ADR 0004 commitou Arazzo como formato de **export** dos workflows sem nunca ter lido a spec a fundo. Esta frente lê a spec Arazzo 1.1.0 completa, mede a expressividade contra os requisitos do N2 (FSM + HITL + retry + compensação + pivot), mapeia a adoção real e fundamenta a estratégia de export.
>
> Convenção: todo achado carrega fonte com URL. `[inferência do pesquisador]` marcada explicitamente. Status: **validado** (spec formal, doc oficial, prática documentada) vs **emergente**.

**TL;DR:** A spec Arazzo 1.1.0 é **mais expressiva do que a frente B inferiu**: branch condicional (`onSuccess`/`onFailure` + `criteria` + `goto`) e **retry nativo** (`Failure Action` `type: retry` com `retryAfter`/`retryLimit`) existem. Mas HITL, compensação, pivot, idempotência e backoff exponencial **não existem**. O mecanismo oficial de extensão `x-*` (§5.10) cobre praticamente todos os objetos. Recomendação: manter ADR 0004, exportando **Arazzo 1.1 + extensões `x-n2-*`** para o que não cabe — o CLI continua sendo o runtime, o Arazzo é o artefato declarativo consumível pelo ecossistema.

---

## 1. Estrutura completa da spec Arazzo (versão atual: 1.1.0, mai/2026)

Fonte primária: [Arazzo Specification v1.1.0 (spec.openapis.org)](https://spec.openapis.org/arazzo/latest.html) e [fonte canônica em Markdown no GitHub OAI/Arazzo-Specification](https://raw.githubusercontent.com/OAI/Arazzo-Specification/main/versions/1.1.0.md). Linha do tempo: 1.0.0 (mai/2024), 1.0.1 (jan/2025, só clarificações), 1.1.0 (mai/2026, AsyncAPI + composição + selectors) — [anúncio 1.1](https://www.openapis.org/arazzo-specification), [resumo Redocly](https://redocly.com/blog/arazzo-specification-1-1-release).

### 1.1 Arazzo Specification Object (raiz) — **validado**

| Campo | Obrigatório | Função |
|---|---|---|
| `arazzo` | SIM | Versão da spec (ex.: `1.1.0`). |
| `$self` | não | URI de identidade do documento (novo em 1.1); base URI para resolver referências relativas; referências cross-document MUST usar `$self` quando presente. |
| `info` | SIM | `title` + `version` (da descrição, não da spec) obrigatórios; `summary`, `description` (CommonMark). |
| `sourceDescriptions` | SIM (≥1) | Lista de `{name, url, type}` apontando os documentos de origem: `openapi`, `asyncapi` (novo em 1.1) ou `arazzo` (composição cross-document). |
| `workflows` | SIM (≥1) | Lista de Workflow Objects. |
| `components` | não | Objetos reutilizáveis: `inputs` (JSON Schema), `parameters`, `successActions`, `failureActions`. |

### 1.2 Workflow Object — **validado**

- `workflowId` (REQUIRED, único, regex `[A-Za-z0-9_\-]+`), `summary`, `description`.
- `inputs`: **JSON Schema 2020-12 completo** dos parâmetros de entrada do workflow (com `$ref`/JSON Pointer/`$anchor`).
- `dependsOn`: lista de `workflowId`s que MUST completar antes deste workflow (composição entre workflows; referência cross-document via `$sourceDescriptions.<name>.<workflowId>`).
- `steps` (REQUIRED): lista **ordenada** de Step Objects — cada step chama uma operação OpenAPI, um canal AsyncAPI ou outro workflow.
- `successActions` / `failureActions`: ações aplicáveis a **todos** os steps; podem ser sobrescritas no nível do step, nunca removidas.
- `outputs`: mapa `nome → Runtime Expression | Selector Object` — o que o workflow devolve ao chamador.
- `parameters`: parâmetros aplicáveis a todos os steps (ex.: `storeId` em header).

### 1.3 Step Object — **validado**

| Campo | Função |
|---|---|
| `stepId` (REQUIRED) | Identificador único dentro do workflow. |
| `operationId` / `operationPath` / `channelPath` / `workflowId` | Alvo do step (mutuamente exclusivos): operação por `operationId` (preferido) ou por `operationPath` = `{$sourceDescriptions.<name>.url}#/paths/~1x~1y/get` (JSON Pointer); canal AsyncAPI; ou outro workflow. |
| `parameters` | `[{name, in, value}]`; `in ∈ path|query|querystring(novo 1.1, alinhado a OpenAPI 3.2)|header|cookie`; `value` = literal, Runtime Expression ou Selector Object. |
| `requestBody` | `{contentType, payload, replacements[]}`; payload aceita template com expressões embutidas `{$inputs.x}`; `replacements` injeta valores por JSON Pointer/JSONPath/XPath (Payload Replacement Object). |
| `successCriteria` | Lista de Criterion Objects; **todos** MUST passar (AND implícito). |
| `onSuccess` / `onFailure` | Listas de Success/Failure Action Objects com `criteria` próprios; primeira ação cujos critérios passam é executada. Default sem `onSuccess`: próximo step sequencial; default sem `onFailure`: **break e retorna** (falha o workflow). |
| `outputs` | `nome → expressão` — data flow explícito: steps posteriores referenciam `$steps.<stepId>.outputs.<nome>`. |
| `timeout` | ms máximos antes de abortar e falhar o step. |
| `action`, `correlationId` | AsyncAPI: `send`/`receive` e correlação request/response (1.1). |
| `dependsOn` (1.1) | Pré-requisitos entre steps, pensado para coordenar steps assíncronos; a spec RECOMENDA não usar em workflows puramente síncronos (ordem do array basta). Ferramentas MUST tratar referências de output (`$steps.x.outputs.y`) como dependência implícita. |

### 1.4 Success/Failure Action Objects — **validado**

- **Success Action**: `type ∈ end|goto`. `goto` transfere controle para `stepId` (mesmo workflow) ou `workflowId`, com `parameters` passados ao workflow chamado (1.1) e `criteria` gatilho.
- **Failure Action**: `type ∈ end|retry|goto`.
  - `retry`: retenta o step atual, limitado por `retryAfter` (segundos fixos; header HTTP `Retry-After` da resposta **sobrepõe** o campo — a spec diz SHOULD) e `retryLimit` (default = 1 retentativa; o limite MUST esgotar antes das próximas failure actions). Se `stepId`/`workflowId` fornecidos, executa o referenciado (ex.: refresh de token) e **depois** retenta o step atual.
  - `goto`: desvia para step/workflow em falha — mecanismo pelo qual um step de "compensação" poderia ser referenciado, mas **sem semântica de saga** (ver §2.6).
- Ações reutilizáveis via `components` (exemplo canônico da spec: `refreshExpiredToken` com `retryLimit: 5` + `workflowId` de renovação, gatilho `$statusCode == 401`).

### 1.5 Criterion Object — **validado**

Quatro sabores: `simple` (literais + operadores `< <= > >= == != ! && || () [] .` sobre Runtime Expressions; comparação de strings case-insensitive; coerção de string numérica), `regex`, `jsonpath` (RFC 9535; passa se nodelist não-vazia), `xpath` (3.1 default; EBV semântica por versão via Expression Type Object). Erros de avaliação → condição falha. `criteria` múltiplos = AND.

### 1.6 Runtime Expressions — **validado**

ABNF formal na spec: `$url $method $statusCode $request.* $response.* $message.* $inputs.* $outputs.* $steps.<id>.outputs.* $workflows.<id>.inputs|outputs.* $sourceDescriptions.* $components.* $self`. Embutimento em strings com `{}` (escalares viram string; estruturas serializam como JSON RFC 8259). `$sourceDescriptions.<name>.<ref>` resolve com prioridade (1) operationId/workflowId, (2) campo do objeto (ex.: `.url`).

### 1.7 Parsing, identidade e referências — **validado**

- Parsing fragmentário (só o trecho referenciado) é **fortemente desencorajado** — comportamento indefinido; implementações MUST parsear documentos inteiros antes de resolver referências.
- `$self` como identidade portátil (1.1): referências por URI MUST usar o `$self` do alvo quando presente.
- Data types: JSON Schema Draft 2020-12 + formats OpenAPI (`int32/int64/float/double/password`).
- MIME types registrados: `application/vnd.oai.workflows[+json|+yaml]`.

---

## 2. Expressividade vs requisitos do N2

Requisitos do N2 (frente B): FSM com estados explícitos, HITL por classe de risco, retry com backoff, compensação (`compensations[]` em ordem reversa), classificação retriable/compensatable/pivot, confirmação única antes do pivot, bandas de ER, estado `incerto`.

| Capacidade | Arazzo 1.1 tem? | Como / o que falta |
|---|---|---|
| **Sequência + data flow** | SIM, nativo | `steps` ordenados + `outputs` + Runtime Expressions. É o núcleo da spec. |
| **Branch condicional** | SIM | `onSuccess`/`onFailure` com `criteria` (simple/regex/jsonpath/xpath) + `goto stepId`. O exemplo BNPL usa extensivamente (ver §7). |
| **Loop** | PARCIAL/arriscado | `goto` pode apontar para step anterior, mas não há contador nem estrutura de iteração declarativa; a issue [#328 do repo da spec](https://github.com/OAI/Arazzo-Specification/issues/328) documenta que `goto` para step já executado **pode criar loop infinito** (aberto em mar/2025). **Emergente** — não usar loop em export. |
| **Retry** | SIM, nativo | `Failure Action type: retry` + `retryAfter` + `retryLimit` + respeito a `Retry-After`; pode executar outro step/workflow antes de retentar (padrão refresh-token). **Falta**: backoff exponencial e jitter (só delay fixo); não há distinção de classe de erro nativa além de `criteria` (dá para condicionar por `$statusCode`, ex.: retry só em 503/429 — é assim que o exemplo da spec faz). |
| **Paralelismo** | Implícito | Não há bloco `parallel`. O `dependsOn` de step (1.1) define um grafo; ferramentas MUST respeitar dependências explícitas e implícitas e PODEM paralelizar — o executor [arazzo-cli](https://www.bryamvega.com/blog/from-isolated-contracts-to-orchestrated-flows-arazzo/) faz DAG scheduling paralelo. Semântica de fork/join declarada: **não**. |
| **Espera humana (HITL)** | **NÃO** | Nenhum tipo de step humano, nenhum mecanismo de suspender/retomar, nenhuma noção de aprovação. O mais próximo é `action: receive` + `correlationId` + `timeout` sobre AsyncAPI — mensagens de máquina, não pessoas. Busca por discussão de HITL na spec/issues não retornou nada (verificado 2026-08-11). `[inferência do pesquisador — ausência como evidência]` |
| **Compensação** | **NÃO** | Não existe compensating transaction, undo, rollback, nem ordem reversa. `onFailure: goto` permite desviar para um step de "limpeza", mas sem semântica de saga (nada registra o que já sucedeu nem executa compensações em ordem reversa). `[inferência do pesquisador — síntese da leitura integral]` |
| **Pivot / idempotência** | **NÃO** | Nenhuma anotação de step idempotente, chave de idempotência, ou classificação retriable/compensatable/pivot. |
| **Espera/timer (sleep)** | **NÃO** | `timeout` é só limite máximo de um step; não há task `wait`/`sleep`. |
| **Transformação de dados entre steps** | FRACA | Só projeção (`outputs`, selectors, payload replacements). A bump.sh construiu sua spec própria (**Flower**) explicitamente porque "Arazzo não suporta transformação de dados entre steps" — [bump.sh product update](https://docs.bump.sh/product-updates/2026/04/17/mcp-server-arazzo-support/). **Validado como limitação reconhecida por adotante.** |
| **Erro em 2 canais / hints acionáveis** | **NÃO** | `successCriteria` é booleano por condição; não há envelope de erro, `kind`, `hint` ou `retentar_com` (conceitos das frentes A/D). |

**Leitura correta da spec:** Arazzo modela **"sequência de chamadas de API com dependências e desvios condicionais"** — o subconjunto HTTP do nosso workflow. Tudo que é política de execução (HITL, retry com backoff, compensação, pivot, ER, confirmação única) **não é o domínio dela** — a spec nunca pretendeu ser uma linguagem de orquestração de negócio, e o próprio README lista casos de uso que param em "documentação viva, geração de código, testes, compliance, **invocação determinística por LLMs**" — [README OAI/Arazzo-Specification](https://github.com/OAI/Arazzo-Specification). A inferência da frente B ("Arazzo não modela HITL/retry/compensação") estava **parcialmente errada quanto a retry** (existe, sem backoff) e **correta quanto a HITL e compensação**. `[inferência do pesquisador]`

---

## 3. Adoção real (verificado em 2026-08-11)

### 3.1 Ecossistema oficial listado pela OAI — **validado**

A [listagem de tooling do repo oficial](https://github.com/OAI/Arazzo-Specification) (seção "Tooling") mostra ecossistema **real mas jovem**:

- **Parsers/validators:** [libopenapi (Go)](https://pb33f.io/libopenapi/arazzo/) — suporte completo: parsing + validação com 21 regras estruturais; [speakeasy-api/openapi (Go)](https://github.com/speakeasy-api/openapi) — pacote `arazzo` para ler/criar/mutar/validar ([pkg.go.dev](https://pkg.go.dev/github.com/speakeasy-api/openapi/arazzo)); Arazzo Parser/Resolver/Runtime Expression (TypeScript, Jentic); [Spectral](https://github.com/OAI/Arazzo-Specification) (linter); [Redocly CLI](https://redocly.com/blog/arazzo-linting) (lint desde jul/2024).
- **Executores:** [arazzo-cli (strefethen)](https://github.com/strefethen/arazzo-cli) — executor standalone com runtime, DAG paralelo, debugger, **MCP server para agentes** e replay determinístico; Arazzo Runner (Jentic); Itarazzo; [Respect CLI (Redocly)](https://redocly.com/blog/arazzo-specification-1-1-release); Specmatic (authoring/generate/mock/test).
- **Geradores a partir de OpenAPI:** [Jentic arazzo-engine generator](https://github.com/jentic/arazzo-engine/blob/main/generator/README.md); Specmatic generate (completa parameters/requestBodies/success/failure actions a partir de skeleton) — [specmatic-arazzo-sample](https://github.com/specmatic/specmatic-arazzo-sample); gerador de @JaredCE.
- **Editores/visualizadores:** Arazzo Editor e Arazzo UI (Jentic), API Flows Studio, ApiTapVia.
- **Plataformas que consomem:** [Bump.sh MCP servers rodam Arazzo como opção de workflow](https://docs.bump.sh/product-updates/2026/04/17/mcp-server-arazzo-support/); **Microsoft Kiota** recebeu grant (Interledger, mai/2026) para suporte a workflows Arazzo em TypeScript — [interledger.org](https://interledger.org/news/sdk-grant-funds-security-features-openapi-specification-and-arazzo-workflow-support-kiota).

### 3.2 Sinais de maturidade — **early adoption, validado por números**

- Estrelas GitHub (2026-08-11): [OAI/Arazzo-Specification](https://api.github.com/repos/OAI/Arazzo-Specification) **459**; [jentic/arazzo-engine](https://api.github.com/repos/jentic/arazzo-engine) **61**; [strefethen/arazzo-cli](https://api.github.com/repos/strefethen/arazzo-cli) **7**. Comparativo: [serverlessworkflow/specification](https://api.github.com/repos/serverlessworkflow/specification) **915**. Ferramentas de execução têm tração mínima — o uso dominante hoje é **documentação/lint/teste de contrato**, não orquestração em produção. `[inferência do pesquisador a partir dos números]`
- **Postman: não adota.** Nenhuma evidência de suporte a Arazzo; Postman Collections/Flows são formatos proprietários — [comparação APIScout](https://apiscout.dev/guides/openapi-arazzo-workflow-spec-2026). `[inferência do pesquisador — ausência de evidência após busca dirigida]`
- Arquivos Arazzo "no wild": os exemplos canônicos são os do próprio repo da spec (`examples/1.0.0/`: BNPL, FAPI-PAR, OAuth, pet-coupons, LoginAndRetrievePets) e demos de conferência ([apidays](https://github.com/frankkilcommins/apidays-describing-api-workflows-with-arazzo)). Não encontrei API pública grande publicando `.arazzo.yaml` como artefato de produção. `[inferência do pesquisador — ausência como evidência]`
- Convergência com agentes: SmartBear ("Arazzo + MCP definem workflows determinísticos para agentes") — [smartbear.com](https://smartbear.com/blog/from-endpoints-to-intent-rethinking-agent-api-workflows-with-arazzo/); Zuplo ("Using Arazzo to Document Agent Workflows", já citado na frente B); arazzo-cli expõe workflows como ferramentas MCP. **O casamento Arazzo↔agentes é o vetor de adoção emergente mais forte — diretamente alinhado ao N2.**

---

## 4. Mecanismo de extensão (`x-`) — **validado**

- A spec tem seção dedicada ([§5.10 Specification Extensions](https://spec.openapis.org/arazzo/latest.html#specification-extensions)): campos com padrão `^x-` permitidos como **patterned fields**, valor de qualquer tipo (`null`, primitivo, array, objeto). Reservados: `x-oai-`, `x-oas-`, `x-arazzo` (para uso da OpenAPI Initiative).
- **Cobertura quase total**: cada tabela de Fixed Fields termina com "This object MAY be extended with Specification Extensions" — incluindo **Arazzo Specification Object, Info, Source Description, Workflow, Step, Parameter, Success Action, Failure Action, Components, Criterion, Expression Type, Request Body e Payload Replacement**. Única exceção explícita: o **Reusable Object NÃO pode ser estendido** ("cannot be extended with additional properties and any properties added MUST be ignored").
- **Precedentes de uso em formatos irmãos**: o mecanismo é idêntico ao do OpenAPI ([§ Specification Extensions, OAS 3.1](https://spec.openapis.org/oas/v3.1.0.html#specification-extensions)), que tem adoção massiva — `x-speakeasy-*`, `x-internal`, `x-nullable` (pré-3.1), `x-amazon-apigateway-*`. Ferramentas que não conhecem uma extensão a ignoram — aditivo e seguro por construção.
- Implicação prática: um Step Object pode carregar `x-n2-passo: {classe: pivot, hitl: true, compensa: cancelarPedido}` sem invalidar o documento para libopenapi/Spectral/Redocly. `[inferência do pesquisador — aplicação direta do mecanismo]`

---

## 5. Alternativas comparadas

| Formato | Branch | Loop | Retry | Paralelismo | HITL | Compensação | Pivot/idempotência | Natureza |
|---|---|---|---|---|---|---|---|---|
| **Arazzo 1.1** | `criteria`+`goto` ✓ | fraco (goto, risco de loop ∞ — [issue #328](https://github.com/OAI/Arazzo-Specification/issues/328)) | nativo, **sem backoff/jitter** ✓~ | implícito via `dependsOn` ✓~ | ✗ | ✗ | ✗ | Declarativo YAML, API-centric, interop OpenAPI/AsyncAPI |
| **CNCF Serverless Workflow DSL 1.0** | `switch` ✓ | `for` ✓ | `try`/`catch` + retry com **backoff exponencial, jitter, limites** ✓ | `fork` (await all/any) ✓ | não nativo; `listen`/`wait` + eventos de suspender/resumir emulam ~ | não nativa; `catch.do` emula ~ | ✗ | Declarativo YAML, engine-agnostic ([dsl-reference](https://github.com/serverlessworkflow/specification/blob/main/dsl-reference.md)); runtimes SonataFlow, [Quarkus Flow](https://docs.quarkiverse.io/quarkus-flow/dev/quarkus-flow-cookbook.html), [EventMesh](https://eventmesh.apache.org/blog/cncf-serverlessworkflow-official-recommends-eventmesh-as-runtime-impl/) |
| **BPMN 2.0** | gateways ✓ | loops/multi-instance ✓ | retry via engine/config ✓~ | parallel gateway ✓ | **user task nativa** ✓ ([Camunda docs](https://docs.camunda.io/docs/components/modeler/bpmn/user-tasks/)) | **compensation events nativos** ✓ ([Camunda](https://camunda.com/blog/2025/06/how-a-bank-uses-compensation-events-camunda-8/)) | ✗ (convenção de modelagem) | XML pesado, exige engine enterprise; não API-centric |
| **Temporal (workflows-as-code)** | código ✓ | código ✓ | retry policies nativas com backoff ✓ ([retry policies](https://docs.temporal.io/encyclopedia/retry-policies)) | async/child workflows ✓ | **signals/queries nativos** ✓ ([Temporal HITL tutorial](https://learn.temporal.io/tutorials/ai/building-durable-ai-applications/human-in-the-loop/)) | saga como pattern de código ✓ | convenção em código | Código + servidor; não é formato declarativo exportável |
| **Step Functions ASL** | `Choice` ✓ | `Map`/Choice ✓ | `Retry`/`Catch` com `BackoffRate`, `MaxDelaySeconds` e `JitterStrategy` (set/2023) ✓ ([InfoQ](https://www.infoq.com/news/2023/09/step-functions-retry-control/)) | `Parallel` ✓ | `.waitForTaskCallback` task token ✓ ([OneUptime](https://oneuptime.com/blog/post/2026-01-30-aws-step-functions-best-practices/view)) | via `Catch` ~ | ✗ | Declarativo JSON, preso à AWS |

Leitura: **nenhum formato declarativo cobre HITL + compensação + pivot nativamente** — só BPMN (pesado, engine-bound) cobre HITL+compensação, e só código (Temporal) cobre tudo. Arazzo é o único **API-centric com interop OpenAPI nativa e adoção crescente no eixo de agentes** — que é exatamente o nosso eixo. Serverless Workflow DSL é a segunda mais expressiva e também YAML, mas sem a conexão `operationId`↔OpenAPI que o N1 já produz. `[inferência do pesquisador — síntese da tabela]`

---

## 6. Recomendação fundamentada

### 6.1 Opções analisadas

**(a) Arazzo puro.** Exportamos só o que cabe: sequência, data flow, branch, successCriteria, retry simples. HITL, compensação, pivot, bandas de ER e confirmação única ficam só no contrato interno. — Simples e 100% compatível, mas o export perde exatamente o **coração do N2** (a frente B mostrou que esses são os requisitos centrais, não opcionais).

**(b) Arazzo 1.1 + extensões `x-n2-*`.** Tudo de (a) + metadados do N2 embutidos como extensões nos objetos Step/Workflow: `x-n2-classe-passo: retriable|compensatable|pivot`, `x-n2-hitl`, `x-n2-compensacoes[]`, `x-n2-er-bandas`, `x-n2-estado-incerto`. Mecanismo oficial (§4), ferramentas existentes ignoram com segurança, e o documento exportado carrega a semântica completa para quem a entende (nosso CLI, nosso linter, nosso futuro 0.8B). **Recomendada.**

**(c) Formato próprio + export de subset Arazzo.** O formato interno rico já existe por necessidade (FSM persistida, tabelas de decisão, ER — frentes B/E): o export Arazzo é uma **projeção** dele. Na prática (c) e (b) se combinam: interno próprio e rico → export Arazzo 1.1 com `x-n2-*` para o que não cabe nativamente. Não há formato próprio **de export** separado a justificar — seria um segundo padrão para manter sem consumidor.

**(d) Trocar para Serverless Workflow DSL / outra.** Perde a conexão nativa `operationId`↔OpenAPI (o N1 já produz modelos por endpoint com essa identidade) e o vetor de adoção Arazzo↔agentes/MCP; ganha `try/catch/retry/fork` que o nosso runtime implementa de qualquer forma. **Rejeitada** — o ganho não paga a quebra do ADR 0004 nem a perda de interop.

### 6.2 Decisão recomendada

**Manter o ADR 0004 com refinamento: o export é Arazzo 1.1 + extensões `x-n2-*`, gerado por projeção do contrato interno do workflow; o CLI é o runtime, nunca o documento.** O que exporta nativo: `sourceDescriptions` (OpenAPI do N1), steps com `operationId`, `inputs` (JSON Schema — atenção ao teto de complexidade da frente C), `parameters`, `outputs`, `successCriteria`, `onSuccess/onFailure` com `criteria` para branches, `type: retry` para retry simples documentado. O que vai em `x-n2-*`: pivot/compensatable, HITL e a confirmação única, `compensations[]`, estado `incerto`, bandas de ER, política de backoff. Documentos exportados devem passar em validador existente (libopenapi/Redocly CLI/Spectral) como checagem de bancada. `[inferência do pesquisador — recomendação]`

Riscos a aceitar conscientemente: (1) Arazzo é early adoption — ferramentas de execução têm tração mínima; nosso consumidor primário é o próprio CLI, então o risco é baixo. (2) Loop e transformação de dados são limitações reconhecidas (issue #328, bump.sh/Flower) — nossos workflows N2 são sequências com branch, não loops; aceitável. (3) `x-n2-*` não será entendido por terceiros — aceitável: é a mesma posição de `x-speakeasy-*` e afins.

---

## 7. Exemplo real representativo (publicado no repo oficial da spec)

Fonte: [`examples/1.0.0/bnpl-arazzo.yaml` — OAI/Arazzo-Specification](https://github.com/OAI/Arazzo-Specification/blob/main/examples/1.0.0/bnpl-arazzo.yaml). É o exemplo canônico mais rico (branch condicional via `onSuccess` + `criteria` + `goto`, data flow via `outputs`, payload templating). Colado integralmente:

```yaml
arazzo: 1.0.0
info:
  title: BNPL Workflow description
  description: >-
    Describes the steps to secure a loan at checkout from a BNPL platform. It is a multi-step process that requires multiple API calls across several API providers to be completed successfully.
  version: 1.0.0
sourceDescriptions:
  - name: BnplApi
    url: https://raw.githubusercontent.com/OAI/Arazzo-Specification/main/examples/1.0.0/bnpl-openapi.yaml
    type: openapi
workflows:
- workflowId: ApplyForLoanAtCheckout
  summary: Apply for a loan at checkout using a BNPL platform
  description: Describes the steps to secure a loan at checkout from a BNPL platform. It is a multistep process that requires multiple API calls across several API providers to be completed successfully.
  inputs:
      type: object
      required:
      - customer
      - products
      properties:
        customer:
          description: |
            Customer can either be the customer details, which will be used for enrollment, or a link to an existing customer resource as the customer already uses the BNPL platform
          oneOf:
          - type: object
            required:
            - firstName
            - lastName
            - dateOfBirth
            - postalCode
            properties:
              firstName:
                description: First name of customer
                type: string
                minLength: 1
                maxLength: 70
              lastName:
                description: Last name of customer
                type: string
                minLength: 1
                maxLength: 70
              dateOfBirth:
                description: Customer date of birth
                type: string
                format: date-time
              postalCode:
                description: Zip code or postal code of customer
                type: string
                minLength: 1
                maxLength: 70
              additionalProperties: false
          - type: object
            required:
            - uri
            properties:
              uri:
                description: URI that points to an existing customer resource, as customer already enrolled on platform
                type: string
                format: uri
            additionalProperties: false
        products:
          type: array
          minItems: 1
          items:
            type: object
            required:
            - productCode
            - purchaseAmount
            properties:
              merchantCategoryCode:
                description: Merchant category code of merchant. Only required for marketplace ecommerce platforms
                type: string
                pattern: '^[0-9]{4}$'
              productCode:
                description: Product code for loan application. Required for eligibility check
                type: string
              purchaseAmount:
                description: Product purchase amount and currency code
                type: object
                required:
                  - currency
                  - amount
                properties:
                  currency:
                    description: Currency code
                    type: string
                    pattern: "^[A-Z]{3}$"
                  amount:
                    description: Amount
                    type: number
  steps:
  - stepId: checkLoanCanBeProvided
    description: |
      Call the BNPL API to filter the basket for products qualifying for checkout loans. Pass in the array of products from the workflow input as the payload for the API call.

      Act on the response payload:
      
      - If a list of qualifying products is returned then submit customer choices.
      - If the list of qualifying products is empty then end the workflow
    operationId: findEligibleProducts
    requestBody:
      contentType: application/json
      payload: | 
        {
          "customer": "{$inputs.customer}",
          "products": "{$inputs.products}"
        }
    successCriteria:
      - condition: $statusCode == 200
    onSuccess:
      - name: existingCustomerNotEligible
        type: end
        criteria:
          - condition: $statusCode == 200
          - condition: $response.body#/existingCustomerNotEligible == false
      - name: qualifyingProductsFound
        type: goto
        stepId: getCustomerTermsAndConditions
        criteria:
          - condition: $statusCode == 200
          - context: $response.body
            type: jsonpath
            condition: $[?count(@.products) > 0]
      - name: qualifyingProductsNotFound
        type: end
        criteria:
          - condition: $statusCode == 200
          - context: $response.body
            type: jsonpath
            condition: $[?count(@.products) == 0]
    outputs:
      eligibilityCheckRequired: $response.body#/eligibilityCheckRequired
      eligibleProducts: $response.body#/products
      totalLoanAmount: $response.body#/totalAmount
  - stepId: getCustomerTermsAndConditions
    description: |
      Get the terms and conditions for the BNPL loans. This is static data and therefore has no arguments.

      The data will be displayed to the customer and they'll accept the terms out-of-band.

      After this step the flow will need to do a customer eligibility check if required.
    operationId: getTermsAndConditions
    successCriteria:
      - condition: $statusCode == 200
    onSuccess:
      - name: eligibilityCheckRequired
        type: goto
        stepId: createCustomer
        criteria:
        - condition: $steps.checkLoanCanBeProvided.outputs.eligibilityCheckRequired == true
      - name: eligibilityCheckNotRequired
        type: goto
        stepId: initiateBnplTransaction
        criteria:
        - condition: $steps.checkLoanCanBeProvided.outputs.eligibilityCheckRequired == false
    outputs:
      termsAndConditions: $response.body
  - stepId: createCustomer
    description: |
      Call the BNPL platform and verify the customer is eligible for the loan, which creates a customer resource. This step is skipped if the customer is already enrolled in the BNPL platform.

      Accepting the terms and conditions is set to true as the assumption is they have been accepted when this step is invoked.

      If the customer is eligible for the BNPL loan then a customer resource is created 
    operationId: createCustomer
    requestBody:
      contentType: application/json
      payload: |
        {
          "firstName": "{$inputs.customer#/firstName}",
          "lastName": "{$inputs.customer#/lastName}",
          "dateOfBirth": "{$inputs.customer#/dateOfBirth}",
          "postalCode": "{$inputs.customer#/postalCode}",
          "termsAndConditionsAccepted": true
        }
    successCriteria:
      - condition: $statusCode == 200 || $statusCode == 201
    onSuccess:
      - name: customerIsEligible
        type: goto
        stepId: initiateBnplTransaction
        criteria:
          - condition: $statusCode == 201
      - name: customerIsNotEligible
        type: end
        criteria:
          - condition: $statusCode == 200
    outputs:
      customer: $response.body#/links/self
  - stepId: initiateBnplTransaction
    description: Initiate the BNPL transaction by sending the customer identifier, eligible products, and indicative loan amount to initiate the loan process
    operationId: createBnplTransaction
    requestBody:
      contentType: application/json
      payload: | 
        {
          "enrolledCustomer": "{$inputs.customer#/uri}",
          "newCustomer": "{$steps.createCustomer.outputs.customer}",
          "products": "{$steps.checkLoanCanBeProvided.outputs.eligibleProducts}"
        }
    successCriteria:
      - condition: $statusCode == 202
    onSuccess:
      - name: CustomerAuthorizationRequired
        type: goto
        stepId: authenticateCustomerAndAuthorizeLoan
        criteria:
          - condition: $response.body#/redirectAuthToken != null
      - name: CustomerAuthorizationNotRequired
        type: goto
        stepId: retrieveFinalizedPaymentPlan
        criteria:
          - condition: $response.body#/redirectAuthToken == null
    outputs:
      redirectAuthToken: $response.body#/redirectAuthToken
      loanTransactionResourceUrl: $response.body#/links/self
  - stepId: authenticateCustomerAndAuthorizeLoan
    description: |
      Authenticate the customer and seek authorization for the loan.

      Notes:
      
      - Authenticate in this case does not necessarily mean with a valid set of credentials. It could be to prove the identity of the end user, possibly doing an UMA style interaction (which is too complex to tie into this example).
      - A redirect is returned for to be sent to the customer. The customer should follow this, but the success of the authorisation is out-of-band.
      - This flow mimics OAuth style authorization but is not an exact match as it does not rely on an authorisation code/access token exchange (as this seems somewhat artificial in this context).

    operationId: getAuthorization
    parameters:
      - name: redirectAuthToken
        in: query
        value: $steps.authenticateCustomerAndAuthorizeLoan.outputs.redirectAuthToken
    successCriteria:
      - condition: $statusCode == 302
    outputs:
      redirectUrl: $response.header.Location
  - stepId: retrieveFinalizedPaymentPlan
    description: Retrieve finalized payment plan to show to customer once authorization is complete
    operationId: retrieveBnplLoanTransaction
    parameters:
      - name: loanTransactionId
        in: path
        value: $steps.initiateBnplTransaction.outputs.loanTransactionId
    successCriteria:
      - condition: $statusCode == 200
    outputs:
      finalizedPaymentPlan: $response.body
  - stepId: updateOrderStatus
    description: Send update from eCommerce platform to indicate order fulfilled and loan is therefore active
    operationId: updateBnplLoanTransactionStatus
    parameters:
      - name: loanTransactionId
        in: path
        value: $steps.initiateBnplTransaction.outputs.loanTransactionId
    requestBody:
      contentType: application/json
      payload: { "loanStatus": "Completed" }
    successCriteria:
      - condition: $statusCode == 204
  outputs:
    finalizedPaymentPlan: $steps.retrieveFinalizedPaymentPlan.finalizedPaymentPlan
```

**Observações didáticas para o N2:** (1) o próprio exemplo canônico trata interação humana como **out-of-band** ("they'll accept the terms out-of-band", "success of the authorisation is out-of-band") — confirma na prática que HITL não é modelável; (2) `goto` + `criteria` implementa branch de negócio de forma legível; (3) note que os branches dependem de condições sobre o **corpo da resposta**, não só status — nosso export deve fazer o mesmo com as tabelas de decisão do N2. `[inferência do pesquisador]`

---

## Implicações para o N2 (candidatas a instrução normativa)

1. **[N] Manter ADR 0004 com refinamento formal: export = Arazzo 1.1 + extensões `x-n2-*`, por projeção do contrato interno; o CLI é o runtime, nunca o documento.** A spec 1.1 tem mecanismo oficial de extensão cobrindo todos os objetos relevantes (§5.10; [spec](https://spec.openapis.org/arazzo/latest.html)). A inferência da frente B de que "Arazzo não modela retry" estava errada — retry nativo existe; corrigir a spec do N2 onde isso estiver escrito.

2. **[N] Exportar nativamente o que a spec cobre bem:** `sourceDescriptions` → OpenAPI do N1; `operationId` (preferido sobre `operationPath`, recomendação da própria spec); `inputs` como JSON Schema 2020-12; `parameters`/`requestBody` com Runtime Expressions; `outputs` com `$steps.<id>.outputs.<nome>` (data flow); `successCriteria` com `simple`/`jsonpath`; branches de negócio como `onSuccess`/`onFailure` + `criteria` + `goto stepId` (modelo BNPL); retry simples como `Failure Action type: retry` com `retryLimit` e `criteria` por `$statusCode` (só 5xx/429, nunca 4xx — alinhado com a tabela de erro da frente B). ([spec §1.3–1.5](https://spec.openapis.org/arazzo/latest.html))

3. **[N] Codificar como `x-n2-*` o que a spec não cobre:** por step — `x-n2-classe: retriable|compensatable|pivot`, `x-n2-hitl: {gate: confirmacao_unica, evidencia: [...]}`, `x-n2-compensa: <stepId|workflowId>`, `x-n2-backoff: {estrategia: exponencial, jitter: true}`, `x-n2-estado-incerto: <política>`; por workflow — `x-n2-fsm: [estados]`, `x-n2-er-bandas`. Prefixo próprio (não usar os reservados `x-oai-`/`x-oas-`/`x-arazzo`). Nomes exatos a definir na spec do N2. `[inferência do pesquisador — o mecanismo é validado; o vocabulário `x-n2-*` é proposta]`

4. **[N] Nunca exportar loops em Arazzo** (`goto` para step anterior): risco documentado de loop infinito sem guarda na spec ([issue #328, aberta](https://github.com/OAI/Arazzo-Specification/issues/328)). Se um workflow N2 precisar de iteração, resolve no runtime; o export representa uma iteração desenrolada ou omite o ciclo.

5. **[N] Validar todo documento exportado contra ferramenta existente** (Redocly CLI lint, libopenapi ou Spectral) como gate de qualidade do export — as ferramentas existem e são gratuitas ([Redocly arazzo linting](https://redocly.com/blog/arazzo-linting), [libopenapi/arazzo](https://pb33f.io/libopenapi/arazzo/)).

6. **[E] Round-trip test em bancada: gerar o Arazzo de `pedido.criar` e executá-lo com um executor existente** (arazzo-cli via MCP ou Respect CLI) para medir quanto do workflow roda fora do nosso runtime — hipótese: roda o caminho feliz sem HITL, para no gate. Isso testa também a tese de que o export é consumível por agentes de terceiros. `[inferência do pesquisador]`

7. **[E] Versão do export: mirar 1.0.x vs 1.1.** 1.1 adiciona `dependsOn`, AsyncAPI, selectors, `$self` — úteis, mas o tooling de execução ainda é majoritariamente 1.0 (arazzo-cli é "Arazzo 1.0.1 executor"). Decidir por bancada qual versão os executores-alvo aceitam; a spec diz que patch é transparente, minor não é. `[inferência do pesquisador a partir das páginas dos executores]`

8. **[N] Tratar `inputs` do workflow como superfície crítica para o 0.8B:** o `inputs` Arazzo é JSON Schema completo (o exemplo BNPL usa `oneOf` aninhado — exatamente o que a frente C proíbe na superfície do modelo). O export deve respeitar o teto C2 (≤10–30 campos, ≤2 níveis, sem `anyOf`/`oneOf`) mesmo que a spec Arazzo permita mais — o documento exportado também será lido por agentes. (Cruza com frente C.)

9. **[E] Acompanhar o vetor Arazzo↔agentes (MCP) como canal de distribuição futuro:** arazzo-cli já serve workflows como ferramentas MCP e Bump.sh roda Arazzo em MCP servers; se consolidar, o export Arazzo do N2 ganha consumidores sem trabalho extra. Não é pré-requisito — é upside. ([arazzo-cli](https://github.com/strefethen/arazzo-cli), [bump.sh](https://docs.bump.sh/product-updates/2026/04/17/mcp-server-arazzo-support/))

---

## Apêndice — fontes por tema

- **Spec Arazzo:** [v1.1.0 HTML](https://spec.openapis.org/arazzo/latest.html) · [fonte Markdown canônica](https://raw.githubusercontent.com/OAI/Arazzo-Specification/main/versions/1.1.0.md) · [repo OAI/Arazzo-Specification](https://github.com/OAI/Arazzo-Specification) · [anúncio 1.1 (OAI)](https://www.openapis.org/arazzo-specification) · [resumo 1.1 (Redocly)](https://redocly.com/blog/arazzo-specification-1-1-release) · [anúncio 1.0.1](https://www.openapis.org/arazzo)
- **Issues/limitações:** [issue #328 — loop infinito com goto](https://github.com/OAI/Arazzo-Specification/issues/328) · [bump.sh — Flower vs Arazzo (transformação de dados)](https://docs.bump.sh/product-updates/2026/04/17/mcp-server-arazzo-support/)
- **Tooling/adoção:** [listagem oficial de tooling](https://github.com/OAI/Arazzo-Specification) · [libopenapi/arazzo](https://pb33f.io/libopenapi/arazzo/) · [speakeasy-api/openapi](https://github.com/speakeasy-api/openapi) · [strefethen/arazzo-cli](https://github.com/strefethen/arazzo-cli) · [jentic/arazzo-engine](https://github.com/jentic/arazzo-engine/blob/main/generator/README.md) · [Redocly lint](https://redocly.com/blog/arazzo-linting) · [Specmatic sample](https://github.com/specmatic/specmatic-arazzo-sample) · [Kiota grant (Interledger)](https://interledger.org/news/sdk-grant-funds-security-features-openapi-specification-and-arazzo-workflow-support-kiota) · [SmartBear — Arazzo+MCP](https://smartbear.com/blog/from-endpoints-to-intent-rethinking-agent-api-workflows-with-arazzo/) · [bryamvega — ferramentas](https://www.bryamvega.com/blog/from-isolated-contracts-to-orchestrated-flows-arazzo/) · métricas GitHub via [api.github.com](https://api.github.com/repos/OAI/Arazzo-Specification) (consulta em 2026-08-11)
- **Extensões:** [Arazzo §5.10](https://spec.openapis.org/arazzo/latest.html) · [OAS 3.1 Specification Extensions](https://spec.openapis.org/oas/v3.1.0.html#specification-extensions)
- **Exemplos:** [bnpl-arazzo.yaml](https://github.com/OAI/Arazzo-Specification/blob/main/examples/1.0.0/bnpl-arazzo.yaml) · [diretório examples/1.0.0](https://github.com/OAI/Arazzo-Specification/tree/main/examples/1.0.0)
- **Alternativas:** [Serverless Workflow DSL reference](https://github.com/serverlessworkflow/specification/blob/main/dsl-reference.md) · [release 1.0.0](https://serverlessworkflow.io/blog/releases/release-100/) · [SonataFlow](https://sonataflow.org/serverlessworkflow/latest/core/cncf-serverless-workflow-specification-support.html) · [Quarkus Flow cookbook](https://docs.quarkiverse.io/quarkus-flow/dev/quarkus-flow-cookbook.html) · [EventMesh runtime](https://eventmesh.apache.org/blog/cncf-serverlessworkflow-official-recommends-eventmesh-as-runtime-impl/) · [Camunda user tasks](https://docs.camunda.io/docs/components/modeler/bpmn/user-tasks/) · [Camunda compensation](https://camunda.com/blog/2025/06/how-a-bank-uses-compensation-events-camunda-8/) · [Temporal retry policies](https://docs.temporal.io/encyclopedia/retry-policies) · [Temporal HITL tutorial](https://learn.temporal.io/tutorials/ai/building-durable-ai-applications/human-in-the-loop/) · [Step Functions jitter (InfoQ)](https://www.infoq.com/news/2023/09/step-functions-retry-control/) · [Step Functions human approval callback (OneUptime)](https://oneuptime.com/blog/post/2026-01-30-aws-step-functions-best-practices/view)
