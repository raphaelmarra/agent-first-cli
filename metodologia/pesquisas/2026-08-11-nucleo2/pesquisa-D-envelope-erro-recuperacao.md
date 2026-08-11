# Pesquisa D — Envelope de erro e recuperação (o formato concreto)

> **Frente D do Núcleo 2, Onda 2.** Data: 2026-08-11. Aprofunda: a frente A (Onda 1) estabeleceu o modelo MCP de 2 canais de erro; a frente C estabeleceu que LLM ~0.8B não se autocorrige e o erro precisa carregar a correção embutida. Esta frente responde: **qual é o formato concreto**. Método: fontes primárias (RFC, specs oficiais, docs de players) + busca web EN/PT. Classificação: **[validado]** (RFC/spec formal, doc oficial, prática documentada de player grande) / **[emergente]** (paper recente sem benchmark, proposta individual, prática recente) / `[inferência do pesquisador]` (síntese minha, marcada).

**TL;DR:** O modelo de 2 canais do MCP está totalmente detalhado na spec e nos SDKs oficiais, e existe **um precedente direto do campo `retentar_com`**: o framework SERF (arXiv 2603.13417) com `retryable` + `suggested_action` — mas é proposta de autor único sem benchmark, e o próprio paper alerta que `suggested_action` é "sinal sobre o qual o LLM raciocina", não despacho programático. O precedente mais maduro de **correção máquina-aplicável** não vem de APIs, vem de compiladores: os diagnósticos JSON do rustc com `suggested_replacement` + enum `Applicability` (MachineApplicable/MaybeIncorrect/...). Para erro de validação campo a campo, a convergência é: **código estável + ponteiro ao campo (Stripe `param`, RFC 9457 `pointer`, AIP-193 `field_violations`) + metadados duplicando tudo que está na mensagem (AIP-193: "machine actors must not parse error messages")**. Ninguém mediu formato estruturado vs prosa para recuperação de SLM — é candidato a bancada.

---

## 1. Modelo de erro do MCP em detalhe

### 1.1 Canal 1 — erros de protocolo (JSON-RPC 2.0) **[validado]**

O objeto de erro JSON-RPC tem 3 campos: `code` (int), `message` (string), `data` (opcional, payload arbitrário de debug) — [DevShelfHub, JSONRPCError no MCP](https://www.devshelfhub.com/tutorials/mcp/reference/interfaces/json-rpc-error/). Códigos usados pelo MCP:

| Código | Significado | Quando |
|---|---|---|
| `-32700` | Parse error | body não é JSON válido |
| `-32600` | Invalid request | envelope JSON-RPC inválido; também usado para token inválido/expirado no broker pattern e requests antes do handshake |
| `-32601` | Method not found | método inexistente (SDK trata automaticamente) |
| `-32602` | Invalid params | **validação de schema dos argumentos da tool falhou** |
| `-32603` | Internal error | catch-all de exceções inesperadas |
| `-32002` | Resource not found | reservado MCP — `resources/read` de URI desconhecida |

Fontes: [guia MCP na AWS Lambda, tabela de códigos](https://hidekazu-konishi.com/entry/mcp_server_aws_lambda_complete_guide.html), [SupplyGraphAI MCP doc](https://github.com/SupplyGraphAI/supplygraph-ai/blob/main/docs/a2a_mcp/mcp.md), [paper arXiv 2603.13417 §4.5 e §5.3](https://arxiv.org/html/2603.13417v1). Faixa `-32000..-32099` é livre para erros server-defined (JSON-RPC 2.0).

### 1.2 Canal 2 — erro de execução de tool (`isError: true`) **[validado — spec + SDKs oficiais]**

A regra oficial de decisão, do [C# SDK oficial do MCP](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/concepts/tools/tools.md): *"Tool errors in MCP are distinct from protocol errors. When a tool encounters an error during execution, the error is reported inside the `CallToolResult` with `IsError` set to true, rather than as a protocol-level exception. **This allows the LLM to see the error and potentially recover**."* Detalhes operacionais do SDK:

- Exceção genérica dentro da tool → capturada pelo servidor e devolvida como `CallToolResult{IsError=true}`.
- `McpProtocolException` → re-lançada como erro JSON-RPC (canal 1).
- Se a exceção **não** deriva de `McpException`, o servidor devolve **mensagem genérica** no isError — para não vazar detalhes internos ao modelo.
- O conteúdo do erro vai no campo `Content` (blocos de texto) — o LLM lê como texto.

O [issue #69 do mcp-adapter do WordPress](https://github.com/WordPress/mcp-adapter/issues/69) mostra a linha de corte aplicada num projeto real: tool não encontrada, parâmetro faltando, request malformado, falha interna de retrieval → JSON-RPC (canal 1); permissão negada, falha de execução, erro de domínio (`WP_Error`) → `isError: true` (canal 2).

**Síntese da linha de corte** (convergência das fontes + `[inferência do pesquisador]`): canal 1 = "a chamada não foi aceita" (sem efeito colateral possível, retry cego seguro, o modelo não deveria nem ver o código); canal 2 = "a execução aconteceu e falhou por motivo de domínio" (deve chegar ao modelo como resultado informativo, porque só ele pode mudar de estratégia).

### 1.3 Como OpenAI e Anthropic devolvem erro de tool ao modelo

**Anthropic (doc oficial)** — [Handle tool calls](https://docs.claude.com/en/docs/agents-and-tools/tool-use/handle-tool-calls) **[validado]**:

- Erro de execução: devolver o erro no `content` do `tool_result` com `"is_error": true`. Claude incorpora o erro na resposta ou tenta de novo.
- **Tip oficial crítica para o N2:** *"Write instructive error messages. Instead of generic errors like `"failed"`, include what went wrong and **what Claude should try next**, e.g., `"Rate limit exceeded. Retry after 60 seconds."` This gives Claude the context it needs to recover or adapt without guessing."*
- Input inválido (parâmetro faltando): devolver `tool_result` com erro e *"Claude will try to use the tool again with the missing information filled in… **Claude will retry 2-3 times with corrections before apologizing to the user**."* — número oficial de retries: **2–3 tentativas**, depois devolve ao humano.
- Eliminação pela raiz: [strict tool use](https://docs.claude.com/en/docs/agents-and-tools/tool-use/strict-tool-use) (`strict: true`) garante conformidade de schema, prevenindo parâmetro faltando/type mismatch — prevenção > erro.
- Erros de server tools têm códigos enumerados (`too_many_requests`, `invalid_input`, `max_uses_exceeded`, `query_too_long`, `unavailable`).

**OpenAI (function calling)** **[validado como direção oficial; detalhe via fontes secundárias]**:

- O resultado da função volta como mensagem `role: "tool"`; o formato do conteúdo é **livre** — "JSON, error codes, plain text — the model will interpret that string as needed" ([guia oficial](https://developers.openai.com/api/docs/guides/function-calling), já citado na frente A).
- Prática recomendada consolidada: **devolver o erro como resultado da tool, não como exceção que aborta o loop** — "When a function call fails, return the error as a structured result to the model. This lets the model self-correct, retry with different arguments" ([Digital Applied, guia comparativo](https://www.digitalapplied.com/blog/ai-function-calling-guide-openai-anthropic-google)); "Return errors as tool results, not exceptions" ([Stackademic](https://blog.stackademic.com/openai-function-calling-full-guide-75d9e14db3de)).
- Prevenção: `strict: true` no schema, enums ("invalid states unrepresentable"), não fazer o modelo preencher o que você já sabe (guia oficial, frente A).

**O que efetivamente volta pro modelo, nos dois ecossistemas:** texto (ou JSON serializado como texto) dentro do tool result. Não há canal tipado de erro separado — o modelo lê o erro como conteúdo. Consequência direta para o N2: **o payload de erro será lido como texto por um LLM; ser JSON ajuda o modelo a localizar campos, mas não há parser do lado do provedor**.

---

## 2. Taxonomia de erro do clispec v0.2 **[emergente, operacional]**

Leitura integral da spec ([clispec.dev](https://clispec.dev/)):

### 2.1 O envelope

```json
{"error": {"kind": "auth", "message": "Token expired for profile 'staging'",
           "hint": "Run 'mytool login --profile staging' to refresh."}}
```

- `kind` (obrigatório) — identificador estável de **conjunto finito declarado no schema**; consumidor faz branch sem parsear mensagem.
- `message` (obrigatório) — descrição legível.
- `hint` (opcional) — remediação acionável. Frase-chave da spec: *"`retryable` in the schema tells a consumer whether to retry; `hint` tells it **what to do instead**."*
- `details` (opcional) — objeto com contexto estruturado específico do kind.
- Forma física: **uma única linha JSON, última linha do stderr** (stderr pode ter progresso; a posição fixa é o que torna o erro mecanicamente extraível) + exit não-zero.

### 2.2 Os kinds e metadados declarados no schema

O exemplo canônico do schema declara por kind: `exit_code`, `retryable`, `description`:

```json
"errors": [
  {"kind": "auth", "exit_code": 3, "retryable": false, "description": "Authentication failed"},
  {"kind": "not_found", "exit_code": 4, "retryable": false, "description": "Resource does not exist"},
  {"kind": "timeout", "exit_code": 5, "retryable": true, "description": "Request timed out"},
  {"kind": "rate_limit", "exit_code": 6, "retryable": true, "description": "Too many requests"}
]
```

Kinds com semântica normativa definida pela própria spec: **`confirmation_required`** (P4: comando que pediria confirmação sem TTY deve recusar com esse kind e `hint` nomeando `--yes`; "um agente que alucina e retenta deve bater num muro, não num gatilho") e **`conflict`** (P5: mesmo recurso com config divergente — nunca sobrescrever nem ignorar silenciosamente).

### 2.3 `outcomes[]` — não-erro com exit não-zero

Estados de dado (`diff` sai 1 = "há diferença") são declarados em array `outcomes` separado, com `code`/`name`/`description`, **sem sobreposição com os exit codes de erro**, e **não emitem envelope de erro** — o resultado vai no stdout. "Outcome codes must not overlap with the exit codes declared in `errors`."

### 2.4 Evolução

v0.2 é **só-aditiva** sobre v0.1 ("add, don't move"; novos flags, **error kinds** e campos de envelope são aditivos; renomear/remover = decisão de versionamento separada). O schema JSON publicado (`clispec.dev/schema/v0.2.json`) permite propriedades adicionais em todos os níveis.

**Observação `[inferência do pesquisador]`:** o clispec é minimalista de propósito — não define kind de validação campo a campo nem sugestão de correção. A lacuna de "erro de validação rico" fica por conta dos formatos da seção 3.

---

## 3. Erro de validação campo a campo — os formatos consolidados

### 3.1 RFC 9457 Problem Details (obsoleta RFC 7807) **[validado — IETF Standards Track, jul/2023]**

[RFC 9457](https://www.rfc-editor.org/rfc/rfc9457). Membros: `type` (URI que identifica o tipo do problema — **identificador primário, deve ser estável e idealmente dereferenceável para doc**), `title` (resumo curto, estável por tipo), `status` (HTTP status, consultivo), `detail` (explicação da ocorrência — "ought to focus on **helping the client correct the problem**, rather than giving debugging information"; **"consumers SHOULD NOT parse the detail member"**), `instance` (URI da ocorrência).

Relevante demais para nós: o exemplo normativo de extensão `errors` para validação campo a campo:

```json
{
 "type": "https://example.net/validation-error",
 "title": "Your request is not valid.",
 "errors": [
   {"detail": "must be a positive integer", "pointer": "#/age"},
   {"detail": "must be 'green', 'red' or 'blue'", "pointer": "#/profile/color"}
 ]
}
```

- `pointer` usa **JSON Pointer (RFC 6901)** para localizar o campo no request — exatamente o `campo` do nosso formato.
- Extensões desconhecidas **MUST** ser ignoradas pelo cliente → evolução só-aditiva por construção.
- Múltiplos problemas de tipos diferentes: recomendado representar só o mais relevante/urgente (anti "batch error bag" genérico).
- Registry IANA de problem types (`about:blank` registrado); type URI deve ser "under your control and **stable over time**".

**Limitação para agente:** `detail` é proibido de parsear e não há campo estruturado de "valor esperado/recebido" — só a extensão livre. O RFC dá a espinha (tipo estável + pointer), não a correção.

### 3.2 Google AIP-193 **[validado — padrão Google, obrigatório nas APIs Google Cloud]**

[google.aip.dev/193](https://google.aip.dev/193). Estrutura: `google.rpc.Status{code (enum ~20 valores), message, details[]}`. Achados centrais:

- **`ErrorInfo` obrigatório em todo erro**: `reason` (UPPER_SNAKE_CASE ≤63 chars, ex. `NO_STOCK`, `CPU_AVAILABILITY`), `domain` (globalmente único, tipicamente o serviço), `metadata` (mapa chave/valor). O par `(reason, domain)` é o identificador máquina-legível.
- **Regra de ouro para consumidor máquina:** "Any request-specific information which contributes to the `Status.message` **must be represented within `metadata`**. This practice is critical so that **machine actors do not need to parse error messages** to extract information." — tudo que aparece interpolado na mensagem (zona, tipo de VM, alternativas com capacidade) é duplicado como metadado estruturado.
- **`BadRequest` com `field_violations`** (payload padrão para erro de validação: campo + descrição por violação — citado em [jaan.to, resumo comparativo](https://docs.jaan.to/docs/research/backend-api-contract/)).
- **`LocalizedMessage`** deve "conter a **resolução completa** do erro"; se não couber, **`Help`** com links de troubleshooting.
- **Estabilidade:** `(reason, domain)` deve ser o mesmo para o mesmo erro, sempre; chaves de metadata só-aditivas ("once a user has observed a given key, the service must allow them to rely on it continuing to be present"); se o RPC **sempre** teve ErrorInfo, `message` pode mudar; senão `message` fica congelada (clientes podem estar parseando — vira contrato implícito).
- Erros parciais **desencorajados** (complexidade); permissão checada antes de existência (`PERMISSION_DENIED` antes de `NOT_FOUND` — não vazar existência).

### 3.3 Stripe **[validado — prática documentada, referência de mercado]**

- Envelope: `error{type, code, param, decline_code, message, doc_url}`. `type` é enum grosso (`api_error`, `card_error`, `idempotency_error`, `invalid_request_error`); **`code` é o identificador máquina-legível fino** (catálogo público de ~150 códigos snake_case estáveis, cada um com orientação de remediação — [docs.stripe.com/error-codes](https://docs.stripe.com/error-codes)); **`param` nomeia o campo** que causou o erro (ex. `parameter_missing` + `param: "amount"`); `decline_code` sub-refina `card_declined`. Fontes: [error-codes](https://docs.stripe.com/error-codes), [jaan.to](https://docs.jaan.to/docs/research/backend-api-contract/).
- Taxonomia interessante no catálogo: erros de validação têm família `parameter_*` (`parameter_missing`, `parameter_unknown`, `parameter_invalid_empty`, `parameter_invalid_integer`, `parameter_invalid_string_empty`, `parameters_exclusive`, `payment_method_currency_mismatch`...) — **o código já carrega o tipo da violação**, e `param` o campo.
- O próprio catálogo embute retry semantics no texto: `rate_limit` → "sugerimos estratégia de **backoff exponencial**"; `lock_timeout` → "se ocasional, retente; se frequente, serialize".

### 3.4 JSON:API 1.1 **[validado — spec]**

[jsonapi.org/format/#errors](https://jsonapi.org/format/#errors): top-level `errors[]` com `id` (identificador da ocorrência), `status`, `code` (código específico da aplicação), `title`, `detail`, **`source{pointer, parameter, header}`** (pointer = JSON Pointer no documento; parameter = query param), `meta`. `data` e `errors` nunca coexistem. Evolução: "never remove, only add".

### 3.5 Qual maximiza correção por máquina

Comparando os quatro mais GitHub (`errors[]{resource, field, code}`, 422 para validação — [jaan.to](https://docs.jaan.to/docs/research/backend-api-contract/)):

| Capacidade | RFC 9457 | AIP-193 | Stripe | JSON:API |
|---|---|---|---|---|
| Código estável | `type` URI | `reason`+`domain` | `code` | `code` |
| Ponteiro ao campo | `pointer` (JSON Pointer) | `field_violations[].field` | `param` | `source.pointer/parameter` |
| Esperado/recebido | — | `metadata` (livre) | — | — |
| Remediação estruturada | type URI dereferenceável | `Help`/`LocalizedMessage` (resolução completa) | texto do catálogo + `doc_url` | `links` |
| Retry semantics | Retry-After header | `RetryInfo` payload / AIP-194 | texto no código | — |

`[inferência do pesquisador]`: **nenhum formato consolidado tem `esperado`/`recebido`/`sugestao` como campos tipados** — todos têm código + ponteiro + remediação textual. A quíntupla `codigo/campo/esperado/recebido/sugestao` proposta na frente C é extensão natural (RFC 9457 permite extensões por tipo de problema; clispec permite propriedades adicionais), mas **não tem precedente tipado em formato mainstream** — o mais próximo são os `field_violations` do Google e os diagnósticos de compilador (seção 7). Isso a torna candidata `[E]` (bancada), não `[N]`.

---

## 4. Recuperação por LLM pequena — formato de feedback que maximiza correção

### 4.1 O que está medido

- **Feedback externo > reflexão interna**: CRITIC — autocorreção funciona quando o ambiente valida e devolve crítica interativa via ferramenta ([arXiv 2305.11738](https://arxiv.org/abs/2305.11738)) **[validado]**. Sem feedback externo, autocorreção intrínseca não funciona e pode piorar ([arXiv 2310.01798](https://arxiv.org/abs/2310.01798), frente C).
- **Survey TACL 2024** ([Pan et al., "Automatically Correcting LLMs"](https://aclanthology.org/anthology-files/pdf/tacl/2024.tacl-1.27.pdf)): feedback automatizado é escalar ou linguagem natural; NL é mais rica ("highlight specific errors and provide nuanced suggestions") mas depende de um crítico capaz. Não compara "JSON estruturado vs prosa" como formato de erro de ferramenta. **[validado como taxonomia; gap para nossa pergunta]**
- **Survey de self-correction** ([arXiv 2406.01297](https://arxiv.org/html/2406.01297v3)): self-correction só funciona com sinal externo confiável; com sinal fraco o modelo "revisa" respostas corretas para erradas (fenômeno confirmado em [OpenReview FTR](https://openreview.net/pdf?id=TmvfpghHHr) — feedback binário "regenere se errado" supera instruções prolixas em alguns setups).
- **Pior em SLM** (frente C): mesmo com a resposta correta injetada, ganho de 4.4pp; hints longos correlacionam com respostas **piores** ([arXiv 2606.08471](https://arxiv.org/abs/2606.08471)).

### 4.2 O que a prática de engenharia usa

- **Aider reflection loop** (padrão consagrado): falha → retry automático até **3×** com contexto rico e estruturado: o que falhou, onde, conteúdo real do arquivo perto do match falho, "did you mean?", diagnósticos de lint com linha, saída de testes. Cada retry é round-trip completo com o erro como nova mensagem user ([hermes-agent issue #536](https://github.com/NousResearch/hermes-agent/issues/536)) **[emergente/prática]**.
- **Anthropic oficial**: mensagem instrutiva com "o que deu errado + o que tentar a seguir"; o próprio modelo retenta 2–3× com correções antes de desistir ([handle-tool-calls](https://docs.claude.com/en/docs/agents-and-tools/tool-use/handle-tool-calls)) **[validado]**.
- **SERF (arXiv 2603.13417)** — o estudo mais on-topic: `retryable` evita retries desperdiçados; `suggested_action` dá o caminho; **sem os dois, o agente "retenta cegamente ou fabrica resposta"**. E a ressalva crucial: o CallToolResult inteiro é injetado como texto no contexto — "This is **not a programmatic dispatch mechanism; it is a signal the LLM reasons over**. …the quality of the `suggested_action` text **directly determines the quality of agent recovery**" ([§7.2](https://arxiv.org/html/2603.13417v1)) **[emergente — autor único, hipóteses formalizadas, sem benchmark executado]**.
- **AACL pattern** ([synpulse8-opensource](https://github.com/synpulse8-opensource/pulse8-ai-aacl-pattern)): camada de normalização que converte saída caótica de LLM em input tipado e devolve "structured correction signals" para autocorreção em runtime **[emergente, evidência fraca]**.
- **outputguard** ([ndcorder/outputguard](https://github.com/ndcorder/outputguard)): validate → auto-repair (13 estratégias de reparo de JSON) → retry-with-feedback só se o reparo falhar **[emergente, evidência fraca]** — a lição interessante: **consertar sem envolver o modelo** é a primeira opção.

### 4.3 Estruturado vs prosa — existe medição?

**Não encontrei benchmark que compare formato de mensagem de erro de ferramenta (JSON estruturado vs prosa instrutiva vs híbrido) na taxa de correção na próxima tentativa** — nem para LLM grande, nem para SLM. O que existe: (a) SERF propõe estruturado mas como hipótese testável não executada; (b) a doc da Anthropic prescreve prosa instrutiva para Claude (modelo grande); (c) a frente C mostrou que SLM quase não se recupera nem com hint ideal. **Gap explícito → candidato a bancada `[E]`**: medir na 0.8B taxa de correção pós-erro com (i) só código, (ii) código+prosa, (iii) quíntupla estruturada, (iv) quíntupla+`retentar_com` literal. `[inferência do pesquisador]`

---

## 5. Retry — quantas, quem decide, backoff, quando vira HITL

### 5.1 Quantas tentativas

Convergência forte em **2–3**:

- Anthropic oficial: "Claude will retry **2-3 times** with corrections before apologizing to the user" ([handle-tool-calls](https://docs.claude.com/en/docs/agents-and-tools/tool-use/handle-tool-calls)) **[validado]**.
- Aider: retry automático até **3×** ([hermes-agent#536](https://github.com/NousResearch/hermes-agent/issues/536)) **[emergente/prática]**.
- Exemplos de referência OpenAI: `stop_after_attempt(3)` com backoff exponencial ([cnblogs, cookbook-style](https://www.cnblogs.com/crazymagic/articles/17749597.html)) **[prática]**.
- Anti-exemplo: a vinheta "Retry Storm" do SERF — 3 retries imediatos de erro genérico criaram 3 pedidos duplicados ao upstream recuperar ([arXiv 2603.13417 §10.1](https://arxiv.org/html/2603.13417v1)) — retry sem `retryable`+idempotência é pior que não retentar.

### 5.2 Quem decide: CLI/servidor ou modelo

- **AIP-194** ([google.aip.dev/194](https://google.aip.dev/194)) **[validado]**: o cliente só retenta automaticamente (a) requests sem mudança de estado, não transacionais, unários; (b) e só códigos específicos — `UNAVAILABLE` (transiente por definição). Códigos não-retryable enumerados não devem ser retentados automaticamente. A **decisão é mecânica, tabelada por código** — não delegada a julgamento.
- **gRPC retry** ([grpc.io/docs/guides/retry](https://grpc.io/docs/guides/retry/)) **[validado]**: backoff exponencial + **retry throttling** (budget) + **server pushback** (servidor pode instruir o cliente a não retentar). Pushback = o servidor decide, o cliente obedece.
- **429 + Retry-After**: SERF recomenda o servidor devolver 429 com `Retry-After` e afirma "the agent will respect it" ([arXiv 2603.13417](https://arxiv.org/html/2603.13417v1)); Stripe `rate_limit` idem.
- **Anti-padrão documentado**: pydantic-ai convertendo todo `isError:true` em ModelRetry indiscriminado — "erros não-retryable deveriam chegar ao LLM como resultados informacionais" ([issue #5217](https://github.com/pydantic/pydantic-ai/issues/5217), via frente A).

`[inferência do pesquisador]`: a prática madura é **o produtor da ferramenta declarar a política (`retryable`, código, Retry-After) e o consumidor executá-la mecanicamente**; o modelo decide no máximo *como* corrigir, nunca *se* retentar. Para 0.8B isso é ainda mais forte: o CLI do N2 deve decidir retry por tabela (kind → retryable, exit code), não perguntar ao modelo.

### 5.3 Backoff

- Exponencial com jitter é o padrão: [gRPC retry guide](https://grpc.io/docs/guides/retry/) (backoff exponencial entre tentativas + throttling), [oneuptime gRPC retry](https://oneuptime.com/blog/post/2026-01-08-grpc-retry-exponential-backoff/view), [google-api-core Retry](https://googleapis.dev/python/google-api-core/2.1.0/retry.html) (exponential backoff com decorator; AIP-4221 cobre o comportamento client-side).
- SERF (MCP Tasks): poll com backoff exponencial "1s start, 30s cap" ([arXiv 2603.13417 §6.2](https://arxiv.org/html/2603.13417v1)).
- `Retry-After` do servidor **vence** qualquer política local (429/rate_limit).

### 5.4 Quando o erro vira HITL

- **Fluxo oficial Anthropic**: após 2–3 retries com correção → o modelo pede desculpas e devolve ao usuário — ou seja, **exaustão de retries = escalação ao humano** ([handle-tool-calls](https://docs.claude.com/en/docs/agents-and-tools/tool-use/handle-tool-calls)).
- **Fluxo SERF**: `retryable: false` → **escalate to user** (decisão imediata, sem tentar) ([Figura 4, arXiv 2603.13417](https://arxiv.org/html/2603.13417v1)).
- **clispec P4**: `confirmation_required` sem TTY = muro — a operação para até o humano (ou uma flag `--yes` previamente autorizada) destravar ([clispec.dev](https://clispec.dev/)).
- AIP-193: erros de pré-condição de negócio (`NO_STOCK`, `RESOURCE_EXHAUSTED` permanente) exigem ação diferente do cliente — a resolução completa via `LocalizedMessage`/`Help`, frequentemente humana.

`[inferência do pesquisador]`: há **três gatilhos de HITL convergentes nas fontes**: (1) erro não-retryable por natureza (recurso esgotado, permissão, estado incompatível); (2) exaustão do budget de retries (2–3); (3) operação que exige consentimento (destrutiva/irreversível). O workflow do N2 deve mapear esses três para `pendencias[]`/estado `aguardando_hitl`.

---

## 6. Estabilidade de códigos de erro — namespacing, versionamento, só-aditiva

- **Stripe** **[validado]**: versionamento por data (`Stripe-Version` header); versões mensais **só retrocompatíveis**; lista oficial do que é backward-compatible: adicionar recursos, parâmetros opcionais, propriedades em respostas, **tipos de evento** — e explicitamente: **mensagens de erro são strings opacas que podem mudar de formato/comprimento** ([docs.stripe.com/upgrades](https://docs.stripe.com/upgrades)). Corolário: o contrato estável é o **`code`** (catálogo documentado), nunca a mensagem. Catálogo de códigos público e crescente ([error-codes](https://docs.stripe.com/error-codes)).
- **Anthropic** **[validado]**: por versão da API, preserva inputs e outputs existentes; **pode** adicionar inputs opcionais, valores de saída, **"change conditions for specific error types"** e **adicionar variantes a enums de saída** ([docs.claude.com/en/api/versioning](https://docs.claude.com/en/api/versioning)). Lição: nem a Anthropic congela condições de erro — congela a **estrutura**; consumidor deve tolerar tipos/variantes novos (enum aberto na leitura).
- **Google AIP-193** **[validado]**: `(reason, domain)` imutável para o mesmo erro; `reason` UPPER_SNAKE ≤63; metadata só-aditiva com garantia de persistência de chaves; `domain` = namespacing globalmente único (tipicamente o serviço).
- **RFC 9457** **[validado]**: `type` URI "under your control and stable over time"; extensões desconhecidas ignoradas (só-aditiva por construção); registry IANA para tipos comuns.
- **JSON:API** **[validado]**: "never remove, only add" como política explícita da spec.
- **clispec** **[emergente]**: "Add, don't move" — novos error kinds são aditivos; kinds existentes não mudam de exit code.
- **SERF (tool versioning)** **[emergente]**: sufixo `_v2` em nome de tool é anti-padrão (o agente não sabe qual escolher); evoluir adicionando campos opcionais de input e **campos novos de output (nunca remover)**; breaking change inevitável = nova versão de servidor, não nome novo.

**Síntese para namespacing `[inferência do pesquisador, com base direta em AIP-193 e Stripe]`:** o par `(domínio, código)` é o padrão maduro — ex. `pedido.CAMPO_INVALIDO`, `pagamento.PARAMETRO_AUSENTE`. Garantias: códigos nunca mudam de significado nem são reutilizados; novos códigos/kinds/campos de erro são sempre aditivos; mensagens são livres para mudar (opacas); consumidor tolera código desconhecido (fallback para o kind mais próximo ou genérico).

---

## 7. O campo `retentar_com` — precedentes de "correção pronta"

Pergunta: alguém emite, junto com o erro, **a correção já pronta para a próxima chamada**?

1. **SERF `suggested_action`** — o mais próximo no ecossistema de agentes: `{"code": "RESOURCE_EXHAUSTED", "retryable": false, "suggested_action": "Ask user to select a different project or request limit increase", "context": {...}}`. Mas: (a) é **texto instrutivo**, não payload invocável; (b) o próprio paper avisa que é "sinal sobre o qual o LLM raciocina", não despacho programático; (c) **[emergente]** — hipótese formalizada, sem benchmark ([arXiv 2603.13417 §7.2](https://arxiv.org/html/2603.13417v1)).
2. **Diagnósticos de compilador — o precedente mais maduro de correção máquina-aplicável** **[validado]**: o rustc emite diagnósticos em JSON (`--error-format json`) com `spans`, `suggested_replacement` e um enum **`Applicability`**: `MachineApplicable` (pode aplicar automaticamente com segurança), `HasPlaceholders`, `MaybeIncorrect` (precisa revisão humana), `Unspecified` ([rustc-dev-guide, diagnostics](https://rustc-dev-guide.rust-lang.org/diagnostics.html), [cargo_metadata diagnostic.rs](https://cel.cs.brown.edu/rustc_plugin/v0.10.0-nightly-2024-05-20/src/cargo_metadata/diagnostic.rs.html)). `cargo fix` aplica automaticamente só as `MachineApplicable`. **É exatamente o padrão `retentar_com` + grau de confiança** — e com a lição-chave: a correção pronta precisa vir rotulada com sua aplicabilidade, porque sugestão errada aplicada cegamente é pior que erro sem sugestão.
3. **Aider "did you mean?"** — mostra o conteúdo real próximo do match falho para o LLM corrigir ([hermes-agent#536](https://github.com/NousResearch/hermes-agent/issues/536)) **[emergente/prática]**.
4. **Anthropic oficial** — prescreve embutir "what Claude should try next" na mensagem de erro ([handle-tool-calls](https://docs.claude.com/en/docs/agents-and-tools/tool-use/handle-tool-calls)) **[validado como recomendação, formato livre]**.
5. **clispec `hint`** — remediação acionável nomeando comando/flag, mas em texto ([clispec.dev](https://clispec.dev/)).
6. **Stripe `param` + `doc_url`, AIP-193 `Help`/`LocalizedMessage` (resolução completa), RFC 9457 type URI dereferenceável** — todos "apontam" para a correção; nenhum a entrega pronta como payload.
7. **Outputguard/AACL** — auto-reparo determinístico antes de envolver o modelo ([outputguard](https://github.com/ndcorder/outputguard)) **[emergente]**.

`[inferência do pesquisador]`: **ninguém no ecossistema de APIs/agentes emite um payload de retry completo e invocável** (comando + args corrigidos). O espaço de design é: texto instrutivo (Anthropic/SERF/clispec — consenso, `[N]`) < campo estruturado de correção parcial (nosso `sugestao` por campo — extensão defensável) < payload invocável completo (`retentar_com.comando`+args — sem precedente, mas ancorável no padrão MachineApplicable do rustc). Dado que a meta é 0.8B e SLM não raciocina bem sobre erro (frente C), a correção deve ser **aplicável sem raciocínio** sempre que o CLI tiver certeza — e rotulada com aplicabilidade quando não tiver. A divisão rustc é o modelo: `MachineApplicable` = CLI tem certeza (ex.: "quinhentas"→500 parseável); `MaybeIncorrect` = sugestão que precisa de confirmação (humana ou de estado); sem sugestão = erro de negócio que exige outra estratégia.

---

## Implicações para o N2 — candidatas a instrução normativa

`[N]` = normativa já (validada ou convergência forte); `[E]` = validar em bancada.

### Dois canais (confirma e fecha a frente A)

1. **[N] Canal 1 (uso/transporte) — "a chamada não aconteceu":** parse de argumentos, comando inexistente, flag inválida, auth, sem TTY onde exige TTY. Exit code de uso declarado, envelope de erro na última linha do stderr, **retry cego seguro**, e o workflow NÃO entrega esse erro ao modelo como "resultado" — o runtime do agente conserta a invocação mecanicamente. Mapeamento direto dos códigos JSON-RPC do MCP (§1.1) para exit codes clispec.
2. **[N] Canal 2 (negócio) — "executou e falhou":** chega ao modelo como resultado estruturado informativo (equivalente CLI do `isError: true`), nunca como stack trace nem como erro de uso. Linha de corte = "houve efeito colateral possível?" + "só o modelo/humano pode mudar a estratégia?" (§1.2, [C# SDK MCP](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/concepts/tools/tools.md), [mcp-adapter#69](https://github.com/WordPress/mcp-adapter/issues/69)).

### Envelope de erro (formato concreto)

3. **[N] Envelope de erro do N2:** `{"error": {"codigo": "DOMINIO.MOTIVO", "kind": "<clispec>", "message", "hint", "campo"?, "esperado"?, "recebido"?, "sugestao"?, "details"?, "retryable", "retentar_com"?}}` — uma linha JSON, última linha do stderr, exit code do kind. Base: envelope clispec (§2) + `pointer`/`param`/`field_violations` (§3) + regra AIP-193 de duplicar em metadados tudo que está na mensagem.
4. **[N] `message` instrutiva com "o que tentar a seguir"** (prescrição oficial Anthropic) — e **`message` é opaca e livre para mudar; o contrato é o código** (regra Stripe/AIP-193). Proibido qualquer consumidor parsear `message`.
5. **[N] Tudo que aparece interpolado na mensagem DEVE estar em campo estruturado** (`details`/`metadata`) — regra AIP-193 literal, a mais citável das fontes para "máquina não parseia prosa".
6. **[E] Quíntupla de validação `codigo/campo/esperado/recebido/sugestao`:** sem precedente tipado mainstream nos campos `esperado`/`recebido`/`sugestao` (§3.5) — adotar como extensão (RFC 9457 e clispec permitem) e medir em bancada contra código+prosa.
7. **[E] `retentar_com` com aplicabilidade rotulada (modelo rustc):** `{"comando": "...", "corrigir": {"itens[0].qtd": 500}, "aplicabilidade": "machine_applicable|needs_confirmation"}`. Só emitir `machine_applicable` quando o CLI tem certeza determinística; sugestão incerta vira `needs_confirmation` (HITL leve) ou ausenta. Medir em bancada se a 0.8B usa o campo literalmente. Base: [rustc Applicability](https://rustc-dev-guide.rust-lang.org/diagnostics.html) `[validado como padrão de compilador]`; SERF `suggested_action` `[emergente]`.

### Taxonomia e estabilidade

8. **[N] Códigos namespaced `(dominio.MOTIVO)`, UPPER_SNAKE ≤63 chars** (AIP-193 `reason`+`domain`; catálogo Stripe como referência de estilo); kind clispec (`auth`, `not_found`, `timeout`, `rate_limit`, `conflict`, `confirmation_required`, `validation`...) com `exit_code`+`retryable` declarados no schema; `outcomes[]` separados sem sobreposição.
9. **[N] Contrato só-aditivo pós-1.0:** códigos nunca mudam de significado nem são reutilizados; novos códigos/kinds/campos de erro sempre aditivos; mensagens podem mudar; o consumidor (e a 0.8B) deve tolerar código/variante desconhecida (regra Anthropic: novas variantes de enum podem aparecer sem nova versão). Fontes: §6 inteiro.
10. **[N] Erros parciais evitados** (AIP-193): workflow falha atômico por passo; exceção só em bulk, com estado declarado.

### Retry e HITL

11. **[N] Quem decide retry é o CLI, por tabela — nunca o modelo:** kind→`retryable` declarado no schema; runtime do agente executa mecanicamente; servidor/CLI pode impor pushback (`Retry-After`/429 equivalente). Base: AIP-194, gRPC pushback, anti-padrão pydantic-ai (§5.2).
12. **[N] Budget de retry: 2–3 tentativas com correção, depois HITL** — convergência Anthropic oficial (2–3) + Aider (3). Backoff exponencial com jitter para transientes (`timeout`, `rate_limit`); `Retry-After` do servidor vence política local (§5.1–5.3).
13. **[N] Três gatilhos de HITL normativos:** (a) `retryable: false` → escala imediato (SERF); (b) exaustão de 2–3 retries (Anthropic); (c) `confirmation_required`/operação destrutiva sem consentimento (clispec P4). Todos mapeiam para `pendencias[]` + estado `aguardando_hitl` do workflow.
14. **[N] Retry de escrita sempre com idempotência** (chave + comparação de parâmetros, modelo Stripe) — o retry storm do SERF é o anti-exemplo canônico (§5.1). Conecta com a frente B (idempotência emulada no CLI).

### Prevenção antes do erro

15. **[N] Hierarquia de defesa:** (1) gramática/strict schema torna o erro ingerável (frente C + strict tool use Anthropic/OpenAI); (2) **auto-reparo determinístico pelo CLI sem envolver o modelo** quando a correção é certa (padrão outputguard/AACL — `[E]` para decidir quais reparos são seguros); (3) erro estruturado com correção embutida; (4) HITL. Erro é o terceiro nível, não o primeiro.
16. **[E] Bancada de formato de erro:** medir na 0.8B a taxa de correção pós-erro com variantes (só código / código+prosa / quíntupla / quíntupla+`retentar_com` literal) — não existe benchmark público dessa comparação (§4.3). Este é o experimento que fecha a pergunta central da frente.

---

## Lacunas desta pesquisa

- **Sem benchmark de formato de erro para recuperação de LLM** (grande ou pequeno) — estruturado vs prosa é prescrição (Anthropic) ou hipótese (SERF), não medida. → bancada (item 16).
- SERF (arXiv 2603.13417) é **autor único, pesquisa independente, hipóteses sem execução** — tratar `retryable`+`suggested_action` como direção, não como validação empírica.
- Não aprofundei AIP-4221 (parâmetros exatos de backoff das client libraries Google: initial/multiplier/cap) — citado via google-api-core; se a spec do N2 precisar de números de backoff, ler [google.aip.dev/4221](https://google.aip.dev/4221) antes.
- Prática de "correção pronta invocável" pode existir em agentes de coding comerciais (Cursor, Claude Code internals) sem documentação pública — só encontrei rustc/cargo fix como precedente documentado de aplicabilidade rotulada.

## Apêndice — Índice de fontes

| # | Fonte | Tipo | Maturidade |
|---|---|---|---|
| 1 | [arXiv 2603.13417 — Design Patterns for Deploying AI Agents with MCP (SERF)](https://arxiv.org/html/2603.13417v1) | paper (autor único, hipóteses) | emergente |
| 2 | [MCP C# SDK — tools.md (error handling)](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/concepts/tools/tools.md) | doc oficial MCP | validado |
| 3 | [MCP spec — Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) (via frente A) | spec formal | validado |
| 4 | [hidekazu-konishi — MCP na AWS Lambda (tabela de códigos JSON-RPC)](https://hidekazu-konishi.com/entry/mcp_server_aws_lambda_complete_guide.html) | guia | emergente |
| 5 | [DevShelfHub — JSONRPCError](https://www.devshelfhub.com/tutorials/mcp/reference/interfaces/json-rpc-error/) | tutorial | emergente |
| 6 | [WordPress/mcp-adapter issue #69](https://github.com/WordPress/mcp-adapter/issues/69) | issue (linha de corte aplicada) | validado como evidência |
| 7 | [Anthropic — Handle tool calls](https://docs.claude.com/en/docs/agents-and-tools/tool-use/handle-tool-calls) | doc oficial | validado |
| 8 | [OpenAI — Function calling guide](https://developers.openai.com/api/docs/guides/function-calling) | doc oficial | validado |
| 9 | [Digital Applied — guia comparativo function calling](https://www.digitalapplied.com/blog/ai-function-calling-guide-openai-anthropic-google) / [Stackademic](https://blog.stackademic.com/openai-function-calling-full-guide-75d9e14db3de) | secundárias | emergente |
| 10 | [clispec.dev v0.2](https://clispec.dev/) | spec individual + tooling | emergente (baseline) |
| 11 | [RFC 9457 — Problem Details](https://www.rfc-editor.org/rfc/rfc9457) | RFC Standards Track | validado |
| 12 | [Google AIP-193 — Errors](https://google.aip.dev/193) / [AIP-194 — Automatic retry](https://google.aip.dev/194) | padrão Google | validado |
| 13 | [Stripe — Error codes](https://docs.stripe.com/error-codes) / [Upgrades](https://docs.stripe.com/upgrades) | doc oficial | validado |
| 14 | [JSON:API 1.1 — errors](https://jsonapi.org/format/#errors) | spec | validado |
| 15 | [jaan.to — comparativo de formatos de erro (Stripe/GitHub/Google/Twilio)](https://docs.jaan.to/docs/research/backend-api-contract/) | pesquisa de engenharia | emergente |
| 16 | [Anthropic — API versioning](https://docs.claude.com/en/api/versioning) | doc oficial | validado |
| 17 | [gRPC — Retry guide](https://grpc.io/docs/guides/retry/) / [oneuptime retry/backoff](https://oneuptime.com/blog/post/2026-01-08-grpc-retry-exponential-backoff/view) / [google-api-core Retry](https://googleapis.dev/python/google-api-core/2.1.0/retry.html) | docs oficiais | validado |
| 18 | [hermes-agent #536 — Aider reflection loop](https://github.com/NousResearch/hermes-agent/issues/536) | issue técnica | emergente/prática |
| 19 | [Pan et al., TACL 2024 — survey automated correction](https://aclanthology.org/anthology-files/pdf/tacl/2024.tacl-1.27.pdf) / [arXiv 2406.01297 — critical survey self-correction](https://arxiv.org/html/2406.01297v3) | surveys | validado |
| 20 | [CRITIC, arXiv 2305.11738](https://arxiv.org/abs/2305.11738) | paper | validado |
| 21 | [rustc-dev-guide — diagnostics (JSON, Applicability)](https://rustc-dev-guide.rust-lang.org/diagnostics.html) / [cargo_metadata diagnostic.rs](https://cel.cs.brown.edu/rustc_plugin/v0.10.0-nightly-2024-05-20/src/cargo_metadata/diagnostic.rs.html) | doc oficial Rust | validado |
| 22 | [pydantic-ai #5217 — anti-padrão isError→ModelRetry](https://github.com/pydantic/pydantic-ai/issues/5217) | issue | validado como evidência de anti-padrão |
| 23 | [outputguard](https://github.com/ndcorder/outputguard) / [AACL pattern](https://github.com/synpulse8-opensource/pulse8-ai-aacl-pattern) | OSS / pattern | emergente, evidência fraca |
| 24 | [cnblogs — exemplo OpenAI com stop_after_attempt(3)](https://www.cnblogs.com/crazymagic/articles/17749597.html) | prática | emergente |
