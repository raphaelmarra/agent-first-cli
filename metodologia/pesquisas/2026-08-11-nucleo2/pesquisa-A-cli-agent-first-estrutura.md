# Pesquisa A — O que é um CLI agent-first (a estrutura que ele deve entregar)

> **Frente A do Núcleo 2.** Data: 2026-08-11. Método: busca web (EN/PT) + leitura de fontes primárias (specs, docs oficiais, posts de engenharia de players). Todo achado tem URL inline. Classificação: **[validada]** = spec formal, doc oficial de player grande ou prática documentada de múltiplos players; **[emergente]** = proposta individual ou prática recente ainda não consolidada; **`[inferência do pesquisador]`** = síntese minha, marcada explicitamente.

**TL;DR:** Não existe padrão de consórcio, mas há convergência fortíssima em 2025–2026 em torno de um núcleo: saída JSON estruturada com envelope, introspecção de schema em runtime, não-interatividade por padrão, idempotência, input hardening e conhecimento empacotado em skill files. A referência mais operacional é a **clispec v0.2** ([clispec.dev](https://clispec.dev/)) — única spec com checklist de conformidade e ferramenta de score. O caso mais completo é o **gws (Google Workspace CLI)** de Justin Poehnelt, que a Algolia usou como blueprint para reescrever seu próprio CLI.

---

## 1. Existe definição/guideline consolidada de "agent-first CLI"?

**Resposta curta:** não há padrão formal (IETF/W3C/consórcio), mas há um corpus coerente e recente (2026) com convergência clara. As fontes centrais:

### 1.1 The CLI Spec (clispec.dev) — a única spec com conformidade verificável **[emergente, mas a mais normativa disponível]**

[The CLI Spec v0.2 (jun/2026)](https://clispec.dev/) define 6 princípios: (1) saída estruturada, (2) introspecção de schema, (3) separação stdout/stderr, (4) não-interativo por padrão, (5) operações idempotentes, (6) saída limitada (bounded output). Diferencial: tem **JSON Schema publicado** (`clispec.dev/schema/v0.2.json`), **checklist de conformidade** e ferramenta `clispec score <tool>` que pontua qualquer binário. Autoria individual (Ruben Jongejan), com ~10 implementações de referência pequenas. É proposta, não padrão — mas é o artefato mais próximo de uma "definição consolidada".

### 1.2 "You Need to Rewrite Your CLI for AI Agents" — Justin Poehnelt (Google DevRel) **[emergente, alta influência]**

[Post de mar/2026](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/) que cristalizou o termo. Tese central: **"Human DX otimiza para descobribilidade e perdão. Agent DX otimiza para previsibilidade e defesa em profundidade."** Retrofit de CLI humano-first é "aposta perdedora". O [gws (Google Workspace CLI)](https://github.com/googleworkspace/cli) é a implementação de referência: construído do zero a partir do Google Discovery Document, com agentes como consumidores primários desde o dia 1. Gerou seguidores documentados: [Algolia reescreveu seu CLI (v1.8.1) mapeando item a item às recomendações do post](https://www.algolia.com/blog/engineering/we-rewrote-the-algolia-cli-for-ai-agents).

### 1.3 Arcjet — CLI como contrato de API **[validada — prática documentada de empresa]**

[Designing a CLI for AI agents (jun/2026)](https://blog.arcjet.com/designing-a-cli-for-ai-agents/). Achado-chave: **"comandos, flags e campos de saída viram contrato uma vez que agentes começam a usá-los"** — agentes cacheiam padrões, repetem exemplos, e podem ter a estrutura embutida em training data. Consequência: superfície congelada no 1.0, **mudanças só aditivas** (nunca renomear flag/campo, nunca remover comando). Também desabilitaram fuzzy suggestions de comandos (agente pode aceitar sugestão errada e seguir com falsa premissa). Modelo: CLI e MCP server como **clientes pares** da mesma plataforma, não substitutos.

### 1.4 Speakeasy — o retrofit documentado **[validada — prática documentada]**

[Engineering an agent-friendly CLI (fev/2026)](https://www.speakeasy.com/blog/engineering-agent-friendly-cli/): "as features de que mais nos orgulhávamos viraram os maiores obstáculos" (prompts interativos bloqueiam, spinners queimam tokens, workflows guiados travam). Solução em 3 peças: `--non-interactive`, `--output json`/`--quiet`, e **skills que ensinam o agente a usar o CLI** (spec de skills da Vercel, `npx skills add`). Medem eficácia com **evals** (task completion com/sem skill).

### 1.5 Outras implementações agent-first declaradas

- [slackcli](https://github.com/jackchuka/slackcli): "JSON-first output, structured error codes, automatic pagination, rate limit retries", modo `--read-only` como guardrail.
- [wordpress-cli (wpx)](https://github.com/osodevops/wordpress-cli): "structured JSON output, schema introspection (`wpx schema <command>` emite JSON Schema de input/output), **11 exit codes semânticos (0–10) para o agente decidir retry/abort/fix**".
- [CLI-Anything (HKUDS)](https://github.com/HKUDS/CLI-Anything): framework para tornar software agent-native; "Agent-First Design — structured JSON output eliminates parsing complexity".

**`[inferência do pesquisador]`:** a convergência entre clispec, Poehnelt/gws, Arcjet, Algolia, Speakeasy e wpx — fontes independentes, mesma época, mesmas 6–8 práticas — indica que o conjunto já é de facto a definição de "agent-first CLI", mesmo sem órgão padronizador. Para o projeto, tratar clispec v0.2 como baseline normativo e gws/Algolia como referência de implementação é posição segura.

---

## 2. Estrutura de saída: envelope máquina-legível

### 2.1 O que os CLIs maduros fazem **[validada]**

- **gh (GitHub CLI):** flags `--json <fields>` (seleção explícita de campos — o consumidor precisa declarar o que quer), `--jq <expr>` (filtro jq embutido), `--template` (Go template). Exit codes documentados: `0` sucesso, `1` erro, `2` cancelado, `4` auth requerida ([gh help formatting](https://cli.github.com/manual/gh_help_formatting), [man gh-issue-view](https://man.archlinux.org/man/extra/github-cli/gh-issue-view.1.en)).
- **kubectl:** `-o json|yaml|wide|custom-columns|jsonpath` — full object JSON + linguagem de projeção própria ([ex. documentação de output formats](https://www.runxbuild.com/blog/kubectl-list-pods)).
- **aws:** `--output json|text|table` + `--query` (JMESPath server-side-like filtering) ([técnicas de filtering do AWS CLI](http://www.developdeploydeliver.com/blog/articles/2023-02-aws-cli-advanced-filtering/)).
- **stripe CLI:** saída JSON por padrão nas chamadas de API, flags `--idempotency-key` e `--live` ([Stripe CLI reference](https://docs.stripe.com/cli)).

**Observação:** gh/kubectl/aws convergem em "JSON via flag + linguagem de projeção (jq/jsonpath/JMESPath)", mas **nenhum padroniza envelope** — a saída é o recurso cru da API. Não há convergência de schema de envelope entre os incumbentes.

### 2.2 O envelope proposto para agentes (clispec) **[emergente, mas único padronizado]**

[clispec Principle 1 + 6](https://clispec.dev/):

- Listas sempre embrulhadas: `{"items": [...], "total": 1847, "limit": 10, "offset": 0}` — o envelope dá lugar para metadados de paginação/truncamento **in-band**. "Truncamento silencioso é o pior modo de falha: um agente que recebe 100 linhas truncadas vai reportar confiantemente que 100 é tudo que existe."
- Erro estruturado como **última linha do stderr** + exit não-zero: `{"error": {"kind": "auth", "message": "...", "hint": "Run 'mytool login' to refresh.", "details": {...}}}`.
- Flag de formato **tri-valor**: `--output auto|text|json` (auto detecta TTY; explícito sempre vence). JSON automático quando piped. Sem ANSI quando stdout não é TTY; respeitar `NO_COLOR`.
- **NDJSON** para saída grande/streaming: "um JSON por linha degrada graciosamente — `head -n 20` de NDJSON são 20 registros válidos; um array JSON truncado é imparseável".
- Nota sobre tokens: "Markdown e YAML usam significativamente menos tokens para consumo de LLM" — formato selecionável via `--output`.

### 2.3 MCP: structuredContent + outputSchema **[validada — spec formal]**

A [spec MCP de tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) define: resultado estruturado em `structuredContent` (JSON), com `outputSchema` opcional — se declarado, o servidor **MUST** retornar dados conformes e o cliente **SHOULD** validar. Por compatibilidade, o servidor SHOULD também retornar o JSON serializado num bloco de texto. Lição transferível: **schema de saída declarado + validação** é prática de protocolo formal, não só convenção.

### 2.4 Entrada: payload JSON cru > flags bespoke **[emergente — Poehnelt/gws, seguido pela Algolia]**

[Poehnelt](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/): "humanos odeiam escrever JSON aninhado no terminal; agentes preferem". Flags flat são **lossy** — não expressam estrutura aninhada. O gws usa `--json`/`--params` aceitando o payload da API **as-is**: "zero translation loss", trivialmente gerado por LLM. Recomendação prática: suportar os dois caminhos no mesmo binário (flags de conveniência para humanos + raw payload first-class).

---

## 3. Tratamento de erro

### 3.1 MCP: dois canais de erro **[validada — spec formal, a taxonomia mais útil para o N2]**

[Spec MCP, seção Error Handling](https://modelcontextprotocol.io/specification/2025-06-18/server/tools):

1. **Protocol errors** — JSON-RPC 2.0 (`-32700` parse, `-32600` invalid request, `-32601` method not found, `-32602` invalid params, `-32603` internal). Significam **"a chamada não aconteceu"** — sem efeito colateral, retry seguro em transporte ([análise detalhada](https://aicassindra.com/blogs/mcp/mcp_error_handling.html): "errado entregar ao modelo um -32603 — não há nada que o modelo possa fazer com isso; convida alucinação de workaround").
2. **Tool execution errors** — `isError: true` **no resultado** (não como erro de protocolo): falhas de API, input inválido de negócio, erros de lógica. Exemplo da spec: `{"content": [{"type": "text", "text": "Failed to fetch weather data: API rate limit exceeded"}], "isError": true}`.

Efeito colateral documentado: o [Codex classifica falhas exatamente por essa distinção](https://github.com/browser-use/browser-use/issues/5252) (sem `CallToolResult` = falha de transporte; `isError: true` = falha de tool-result). E um anti-padrão relevante: [pydantic-ai converte todo `isError: true` em ModelRetry indiscriminado](https://github.com/pydantic/pydantic-ai/issues/5217) — "erros não-retryable deveriam chegar ao LLM como resultados informacionais"; transformar tudo em "tente de novo" incentiva retry do mesmo erro.

### 3.2 Taxonomia clispec: kind estável + hint + retryable + outcomes **[emergente, operacional]**

[clispec](https://clispec.dev/): `kind` (obrigatório, identificador estável de **conjunto finito declarado no schema** — consumidor faz branch sem parsear mensagem), `message`, `hint` (remediação acionável), `details`. O schema declara por kind: `exit_code`, `retryable`, `description` — o agente decide por exit code antes de parsear nada. Distinção crucial: **outcomes ≠ errors** — `diff`/`grep` saem 1 para reportar estado de dado, não falha; declarados em array `outcomes` separado, sem sobreposição com exit codes de erro.

### 3.3 O que OpenAI/Anthropic recomendam para tool errors **[validada — docs oficiais]**

- **Anthropic** (skills oficiais do claude-api): "Handle errors gracefully: **Return informative error messages so Claude can adapt**" ([anthropics/skills, tool-use-concepts.md](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/tool-use-concepts.md)). Na Anthropic API, `tool_result` com `is_error: true` "ajuda Claude a entender por que a tool falhou e potencialmente tentar de novo ou informar o usuário" ([guia Composio sobre function calling no Claude](https://composio.dev/content/claude-function-calling-tools)).
- **OpenAI** ([function calling guide](https://developers.openai.com/api/docs/guides/function-calling)): o formato do resultado é livre ("JSON, error codes, plain text — the model will interpret that string as needed"); prevenção > tratamento: **enums** ("invalid states unrepresentable"), `strict: true` no schema, e "don't make the model fill arguments you already know".

### 3.4 Exit codes semânticos **[emergente → validada]**

gh usa 4 códigos semânticos (0/1/2/4, [man pages](https://man.archlinux.org/man/extra/github-cli/gh-issue-view.1.en)); [wpx usa 11 códigos (0–10) explicitamente "para agentes decidirem retry/abort/fix programaticamente"](https://github.com/osodevops/wordpress-cli); clispec generaliza: todo kind tem exit_code declarado no schema.

**`[inferência do pesquisador]`:** a distinção MCP (protocolo vs. execução) mapeia direto para CLI: (a) CLI mal invocado / flag inválida / auth quebrada = "a chamada não aconteceu" → exit code de uso, erro no stderr, seguro para retry cego; (b) regra de negócio falhou (cliente duplicado, estoque insuficiente) = "a execução aconteceu e falhou" → deve chegar ao agente como **resultado estruturado informativo** com kind/hint, não como stack trace. Confundir os dois canais é o erro de desenho mais caro para um agente fraco (0.8B), porque cada um exige comportamento oposto (retry cego vs. mudar estratégia).

---

## 4. Descobribilidade / auto-descrição

### 4.1 Schema introspection em runtime — o padrão dominante **[emergente → validada]**

Consenso entre as fontes: **"o próprio CLI é a documentação, consultável em runtime"** ([Poehnelt](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/): "agentes não podem googlear a doc sem explodir o token budget; doc estática no system prompt é cara em tokens e envelhece na hora que a API versiona").

- **clispec Principle 2:** comando `schema` que emite descrição máquina-legível completa (comandos, args com tipos/defaults/required, `global_args`, `output_fields`, `errors` com exit codes, `outcomes`, **marcadores de mutação**). Requisitos duros: funciona **sem auth, sem config, sem rede** ("um agente busca o schema exatamente quando não sabe nada sobre a tool"); o `--help` raiz **deve mencionar** o comando schema; `schema <subcomando>` filtra subárvore (bounded output); **`mutating` ausente significa desconhecido, não read-only**.
- **gws:** `gws schema drive.files.list` despeja assinatura completa (params, body, response, scopes OAuth) resolvida do Discovery Document — "fonte canônica do que a API aceita agora, não o que a doc dizia 6 meses atrás".
- **Algolia:** `algolia describe [comando]` — JSON versionado (`schemaVersion: "v1"`) com args, flags, subcomandos, usage ([post Algolia](https://www.algolia.com/blog/engineering/we-rewrote-the-algolia-cli-for-ai-agents)).
- **wpx:** `wpx schema <command>` emite JSON Schema de input/output ([repo](https://github.com/osodevops/wordpress-cli)).
- **MCP:** `tools/list` retorna `name`, `title`, `description`, `inputSchema` (JSON Schema), `outputSchema` opcional, `annotations` — com paginação via cursor e notificação `list_changed` ([spec](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)).

### 4.2 Boas práticas de descrição de tools **[validada — Anthropic + OpenAI]**

[Anthropic, "Writing effective tools for agents" (set/2025)](https://www.anthropic.com/engineering/writing-tools-for-agents):

- **"Prompt-engineer suas tool descriptions"** — é a alavanca mais eficaz; a descrição entra no contexto do agente e deve ser tratada como onboarding doc (caso real: Claude apendando "2025" a queries de busca foi corrigido melhorando a descrição, não o código).
- **Poucas tools consolidadas** > wrappers de endpoint: `schedule_event` em vez de `list_users`+`list_events`+`create_event`; `search_contacts` em vez de `list_contacts` (contexto do agente é o recurso escasso, não a memória).
- **Namespacing** (`asana_projects_search`) delimita fronteiras; prefixo vs. sufixo tem efeito não-trivial em evals.
- **Retornar contexto de alto sinal**: preferir `name`/`file_type` a `uuid`/`mime_type`; **resolver IDs criptográficos para linguagem natural melhora mensuravelmente a precisão de retrieval** (UUIDs → nomes ou IDs 0-indexed reduzem alucinação); enum `response_format: concise|detailed` para o agente controlar verbosidade.

[OpenAI, function calling guide](https://developers.openai.com/api/docs/guides/function-calling):

- **Intern test:** "um estagiário consegue usar a função corretamente dado apenas o que você deu ao modelo?"
- **< 20 funções disponíveis no início do turno** (soft cap); tool search / defer loading para superfícies grandes.
- Descrever **quando usar e quando não usar** cada função; exemplos e edge cases nas descrições.
- Combinar funções sempre chamadas em sequência numa só.

### 4.3 Conhecimento empacotado: skill files, CONTEXT.md, llms.txt **[emergente, adoção rápida]**

- **gws:** 100+ `SKILL.md` (Markdown + YAML frontmatter, um por superfície de API + workflows de alto nível) + `CONTEXT.md` com invariantes que `--help` não carrega ("ALWAYS use field masks…", "Always use `--dry-run` for mutating operations") — "um skill file é mais barato que uma alucinação" ([Poehnelt](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/)).
- **Speakeasy:** skills focadas > skills abrangentes (gatilho específico por skill; skill de 50 linhas aplicada corretamente > guia de 500 linhas); `speakeasy agent` = subcomando de docs com **progressive disclosure** offline; eficácia medida com evals ([post](https://www.speakeasy.com/blog/engineering-agent-friendly-cli/)).
- **Algolia:** `AGENTS.md` + `CLAUDE.md` na raiz do repo como contexto injetado pré-ação.
- **clispec:** "para contexto que schema não captura — workflows, fronteiras de segurança, guidance operacional — ship companion files (`CONTEXT.md`, `SKILL.md`, `AGENTS.md`)".
- **llms.txt:** proposta de Jeremy Howard (set/2024) — Markdown na raiz do domínio com overview + links curados; `llms-full.txt` com conteúdo completo; 600+ sites até meados de 2025 (Anthropic, Stripe, Cloudflare, Perplexity, Cursor, Hugging Face) ([llmstxt.org](https://llmstxt.org/), [resumo awesome-ai-conventions](https://github.com/GuilhermeAlbert/awesome-ai-conventions)). Emergente, sem RFC; útil para doc web, menos para CLI (onde o análogo é o schema command + skill files).

---

## 5. Flags de segurança: o que é padrão de mercado

### 5.1 Idempotency **[validada]**

- **Stripe API:** header `Idempotency-Key` em todo `POST`; resultado (inclusive erros 500) salvo por ≥24h e replayado para a mesma chave; **camada compara parâmetros e erra se divergem da requisição original**; retry seguro após erro de conexão ([docs oficiais](https://docs.stripe.com/api/idempotent_requests)).
- **Stripe CLI:** `--idempotency-key` e `--live` (test mode é o default; live exige flag explícita) ([CLI reference](https://docs.stripe.com/cli)).
- **clispec Principle 5:** reexecutar comando cujo estado final já está em vigor → exit 0 + `{"changed": false}` (convenção Terraform/Ansible); mesma operação com config divergente → erro `conflict` (nunca sobrescrever nem ignorar silenciosamente). "Agentes retentam. Perdem estado. Rodam o mesmo comando duas vezes porque um passo deu timeout."

### 5.2 Dry-run e confirmação **[emergente → validada]**

- **gws:** `--dry-run` valida localmente sem tocar a API — "agentes podem 'pensar em voz alta' antes de agir; para mutações, o custo de um parâmetro alucinado não é uma má mensagem de erro, é perda de dados" ([Poehnelt](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/)).
- **Algolia:** `--dry-run` em toda a superfície de mutação (crawlers, objects, rules, synonyms); valida, imprime sumário estruturado do que aconteceria, sai limpo; padrão recomendado: "rodar --dry-run primeiro, confirmar que o sumário bate com a intenção, executar" ([post](https://www.algolia.com/blog/engineering/we-rewrote-the-algolia-cli-for-ai-agents)).
- **clispec Principle 4:** comando que pediria confirmação em TTY **deve recusar sem TTY** com erro `confirmation_required` cujo `hint` nomeia a flag de bypass (`--yes`) — "um agente que alucina e retenta deve bater num muro, não num gatilho"; `--dry-run` com saída estruturada recomendado para operações destrutivas.
- **gh:** exit code 2 = "command canceled" — confirmação interativa existe e tem semântica de saída ([man](https://man.archlinux.org/man/extra/github-cli/gh-issue-view.1.en)).

### 5.3 Annotations de comportamento (MCP) **[validada — spec formal]**

A spec MCP define `ToolAnnotations`: `readOnlyHint`, `destructiveHint`, `idempotentHint`, `openWorldHint` (+`title`). Semântica operacional documentada: **defaults cautelosos** — tool não anotada é tratada como escrita destrutiva open-world; `destructiveHint` só se aplica quando `readOnlyHint` é false ([MCPOrbit](https://mcporbit.com/blog/mcp-tool-annotations-read-only-destructive)). Hosts já consomem: Claude Code usa `readOnlyHint` como hint de concorrência (true = paralelizável); Goose classifica risco por annotation ([issue antigravity-sdk](https://github.com/google-antigravity/antigravity-sdk-python/issues/62)). A spec adverte: annotations são **não-confiáveis** salvo de servidores confiáveis. Análogo CLI: `mutating` do clispec.

### 5.4 Verbose/quiet, observabilidade, misc **[validada]**

- Speakeasy: `--quiet` suprime spinners/progresso; combinado com `--output json` = modo agente ([post](https://www.speakeasy.com/blog/engineering-agent-friendly-cli/)).
- clispec General Guidance: operações longas devem reportar progresso **no stderr** e preferir padrão async (start retorna job ID + comando de status para poll); `--timeout`; seguro sob concorrência (agentes paralelizam agressivamente — atomic writes, lock files); **nunca segredos via argv** (visível em `ps`, shell history, transcripts) — stdin/env/keychain; validação estrita com allowlists.

### 5.5 Input hardening — a dimensão "mais subestimada" **[emergente — Poehnelt, adotado pela Algolia]**

[gws](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/): "Humanos erram digitação. Agentes alucinam. Os modos de falha são completamente diferentes." Casos reais implementados: rejeitar path traversal (`../../.ssh`), caracteres de controle (< ASCII 0x20), query params embutidos em IDs (`fileId?fields=name`), strings pré-URL-encodadas (`%2e%2e`). `AGENTS.md` do gws: "This CLI is frequently invoked by AI/LLM agents. Always assume inputs can be adversarial." Algolia implementou `ValidateNoControlChars` como primeira camada. Extra: `--sanitize` no gws pipa respostas por Model Armor contra **prompt injection embutido nos dados que o agente lê**.

---

## 6. Como integrar "notas de rodapé" da documentação (caveats, armadilhas) na saída/erros

**Achado principal: ninguém encontrado embute caveats da doc da API diretamente no payload de sucesso. `[inferência do pesquisador]` — é um gap do mercado e potencial diferencial do N2.** O que existe, por canal:

1. **Na descrição do comando/tool (pré-execução).** Anthropic: a descrição é o lugar dos invariantes ("prompt-engineer tool descriptions"); OpenAI: descrever edge cases e "quando não usar". Prática emergente documentada: descrições com seções **WORKFLOW / RELATED TOOLS / COMMON MISTAKES** ([rebel-app MCP_CONNECTOR_WORKFLOW.md](https://github.com/mindstone/rebel-app/blob/main/docs/project/MCP_CONNECTOR_WORKFLOW.md)).
2. **Em skill files / CONTEXT.md (conhecimento operacional).** gws: invariantes tipo "always use --dry-run" vivem em SKILL.md/CONTEXT.md porque "agentes não têm intuição — precisam dos invariantes explícitos". Speakeasy: skill focada "Diagnose generation failure" ativada quando a geração falha.
3. **No erro (pós-falha).** clispec `hint` = remediação acionável no envelope de erro; `details` = contexto estruturado por kind.
4. **Diagnósticos estruturados na saída (caso Speakeasy validate):** saída com severidades máquina-legíveis (`INFO/WARN` + código de regra + linha) — modelo de "warnings estruturados" que não são erro nem sucesso puro ([post](https://www.speakeasy.com/blog/engineering-agent-friendly-cli/)).
5. **Outcomes declarados (clispec):** estados de dado não-erro declarados no schema com nome e descrição — canal normativo para "isso não é falha, é um estado que exige atenção".

**`[inferência do pesquisador]`:** a lacuna sugere um campo normativo novo para o envelope do N2 — `warnings[]`/`notas[]` estruturado (código estável + texto + referência ao campo/constraint da doc que originou a nota), emitido no sucesso quando um caveat da documentação é relevante ao input recebido (ex.: "campo `desconto` ignorado porque cliente tem tabela de preço própria — doc pedido.incluir nota 3"). Os canais 1–3 acima são insuficientes para caveats condicionais ao input: descrição é estática e genérica; hint só existe no erro.

---

## 7. Referências a outros endpoints/comandos na saída (next steps, related commands)

- **MCP `resource_link`:** tool results PODEM retornar links para Resources (URI + nome + descrição) "para prover contexto ou dados adicionais" — mecanismo formal de referência cruzada no resultado ([spec](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)).
- **Seções RELATED TOOLS nas descrições:** prática emergente de MCP servers maduros — a descrição da tool declara explicitamente tools relacionadas e erros comuns ([rebel-app](https://github.com/mindstone/rebel-app/blob/main/docs/project/MCP_CONNECTOR_WORKFLOW.md)).
- **Consolidação de cadeias (Anthropic):** em vez de referenciar o próximo passo, embuti-lo: "tools podem consolidar funcionalidade, lidando com múltiplas operações (ou chamadas de API) embaixo do capô… handle frequently chained, multi-step tasks in a single tool call" ([Anthropic](https://www.anthropic.com/engineering/writing-tools-for-agents)). OpenAI idem: "combine functions that are always called in sequence" ([guide](https://developers.openai.com/api/docs/guides/function-calling)).
- **Hint como next-step de erro (clispec):** o `hint` do envelope de erro é, na prática, o "próximo comando sugerido" no caminho de falha ("Re-run with --yes to confirm", "Run 'mytool login' to refresh").
- **Sugestão contextual de próximos passos:** a skill `cli-design` (registry tessl) declara "a failed command suggests different next steps than a successful one" ([tessl.io/registry](https://tessl.io/registry/skills/github/joelhooks/joelclaw/cli-design)) — fonte fraca (snippet de registry), mas alinhada com a direção. **[emergente, evidência fraca]**

**`[inferência do pesquisador]`:** o mercado trata "next steps" por quatro vias — linkar recurso (MCP), declarar na descrição (RELATED TOOLS), eliminar a necessidade (consolidação), ou embutir no erro (hint). Para workflows de negócio multi-passo com estados (o caso do N2), nenhuma dessas cobre "o workflow está no estado X, os próximos comandos válidos são Y e Z" — um campo `next_steps[]` (ou `pendencias[]` como já proposto no `metodologia/parecer.md`) no envelope, com comandos **invocáveis literalmente**, é síntese natural e não encontrei precedente implementado. O grafo de dependências do N1 (arestas consumes/produces) é exatamente o insumo para gerar esse campo automaticamente.

---

## Implicações para o N2 — candidatas a instrução normativa

Classificação de maturidade: **[N]** = normativa já (validada ou convergência forte); **[E]** = adotar como experimento do projeto (emergente/inferência), validar em bancada.

### Envelope de saída (o JSON é o produto — parecer.md item 4)

1. **[N] Envelope único e estável para todo comando:** sucesso → `{"data": … | "items": […], "meta": {"total", "truncated", "cursor"}, "warnings": [], "changed": bool, "next_steps": []}`; falha → `{"error": {"kind", "message", "hint", "details", "retryable"}}` como **última linha do stderr** + exit não-zero. Lista nunca é array cru (base: [clispec P1+P6](https://clispec.dev/)).
2. **[N] Truncamento sempre declarado in-band** (`total`/`truncated`/`cursor`) — truncamento silencioso é o pior modo de falha para agente.
3. **[N] `changed: bool` em todo comando mutante** (convenção Terraform/Ansible via clispec P5) — distingue "executou" de "já estava em vigor"; essencial para idempotência e read-after-write do workflow.
4. **[E] Campo `warnings[]` estruturado no sucesso** para caveats condicionais da doc (código estável + texto + referência à constraint do modelo N1) — ver seção 6.
5. **[E] Campo `next_steps[]` com comandos invocáveis** derivado do grafo N1 — ver seção 7. No workflow, convive com `pendencias[]` (HITL) já proposto no parecer.

### Erros

6. **[N] Dois canais de erro, espelhando MCP:** (a) erro de uso/transporte (flag inválida, auth, rede) = "nada aconteceu", exit code de uso, retry cego seguro; (b) erro de execução/negócio = resultado estruturado informativo com kind/hint. Nunca misturar; cada um exige comportamento oposto do agente (base: [spec MCP](https://modelcontextprotocol.io/specification/2025-06-18/server/tools), [análise](https://aicassindra.com/blogs/mcp/mcp_error_handling.html), [anti-padrão pydantic-ai](https://github.com/pydantic/pydantic-ai/issues/5217)).
7. **[N] Taxonomia de `kind` finita, estável e declarada no schema**, cada kind com `exit_code` + `retryable` + descrição; `hint` sempre acionável (nomeia o comando/flag de remediação). Outcomes (exit não-zero que é estado de dado, não falha) declarados separadamente (base: clispec P1/P2).
8. **[N] Mensagens de erro escritas para o modelo se recuperar**, não para humano debugar ("informative error messages so the agent can adapt" — Anthropic).

### Descobribilidade

9. **[N] Comando `schema` obrigatório** no CLI do N2: emite comandos, args (tipo/default/required/enum), `global_args`, `output_fields`, `errors`, `outcomes`, `mutating` por comando; **funciona sem auth/config/rede**; `--help` raiz menciona o schema; `schema <cmd>` filtra subárvore. Validar contra [clispec v0.2](https://clispec.dev/) (permite extensões — `clispec score` como checagem de bancada).
10. **[N] Contrato congelado, mudança só aditiva** após primeira versão estável; saída carrega versão de schema (precedente: `schemaVersion` da Algolia; congelamento 1.0 da Arcjet).
11. **[N] Conhecimento empacotado em arquivos companion** (`SKILL.md` por tarefa de negócio + `CONTEXT.md` com invariantes: "sempre --dry-run antes de mutar", "sempre confirme com o usuário writes"), não só `--help` — o N2 já produz workflows; o skill file da tarefa é o render operacional deles.
12. **[N] Descrições de comando como onboarding doc** (quando usar, quando não usar, edge cases, intern test) — destilar constraints da doc N1 nas descrições, não deixar o agente raciocinar sobre a doc crua (converge com "Knowledge Compilation" do parecer).

### Segurança e execução

13. **[N] Flags globais normativas:** `--output auto|text|json|ndjson` (auto = TTY detect; piped → JSON; explícito sempre vence), `--quiet`, `--limit/--offset` (ou cursor) + `--fields` em listas, `--dry-run` com prévia estruturada em mutações, `--yes` como bypass de confirmação, `--idempotency-key` em writes.
14. **[N] Não-interativo por padrão; recusa segura sem TTY:** comando que pediria confirmação, sem TTY → erro `confirmation_required` com hint nomeando `--yes`; nunca prosseguir silenciosamente. O HITL do workflow mapeia para este mecanismo: `pendencias[]` + estado `aguardando_hitl` = o "confirmation_required" de negócio.
15. **[N] Idempotência:** reexecução do mesmo comando com mesmos parâmetros = no-op com `changed: false`; mesmos parâmetros com config divergente = erro `conflict`; chave de idempotência comparando parâmetros (modelo Stripe).
16. **[N] Input hardening:** rejeitar caracteres de controle, path traversal, query params embutidos em IDs, pré-URL-encoding; allowlist > denylist; segredos nunca via argv (stdin/env).
17. **[N] `mutating`/risk por comando no schema**, alinhado às classes de `risk` do N1 — metadado de confiança consumível por permission systems (precedente: `mutating` clispec, `readOnlyHint`/`destructiveHint` MCP; ausente = desconhecido, não read-only).

### Calibração para LLM ~0.8B (meta do projeto)

18. **[N] Superfície mínima e task-shaped:** 1 comando por tarefa de negócio (não por endpoint — já no parecer); < ~20 comandos visíveis por contexto (soft cap OpenAI); consolidar cadeias sempre sequenciais (Anthropic/OpenAI).
19. **[N] Enums e tipos em vez de strings livres** em todo parâmetro enumerável ("invalid states unrepresentable"); schema strict.
20. **[N] Identificadores semânticos na saída** (nomes, não UUIDs crus; Anthropic mediu melhora de precisão); quando IDs técnicos forem necessários para comandos seguintes, retornar ambos rotulados; enum `response_format: concise|detailed` para controle de verbosidade.
21. **[E] Formato de saída alternativo econômico em tokens (YAML/Markdown) via `--output`** — clispec afirma que YAML/MD gastam menos tokens que JSON; para 0.8B com contexto pequeno isso pode ser material, mas não encontrei benchmark público — **candidato a bancada** (medir taxa de parse correto JSON vs YAML vs MD na 0.8B, não só tokens).
22. **[E] Evals como ferramenta de design do CLI** (Anthropic e Speakeasy medem tool/skill efficacy com evals com/sem o artefato) — conecta com o N3 (τ-bench) já planejado: a bancada deve comparar o CLI contra variantes (com/sem `next_steps`, com/sem `warnings`), não só passar/ falhar.

---

## Apêndice — Índice de fontes

| # | Fonte | Tipo | Maturidade |
|---|---|---|---|
| 1 | [clispec.dev — The CLI Spec v0.2](https://clispec.dev/) | spec individual + tooling | emergente (baseline adotável) |
| 2 | [Poehnelt — You Need to Rewrite Your CLI for AI Agents](https://justin.poehnelt.com/posts/rewrite-your-cli-for-ai-agents/) | post seminal (Google DevRel) | emergente, alta influência |
| 3 | [googleworkspace/cli (gws)](https://github.com/googleworkspace/cli) | implementação referência | prática documentada |
| 4 | [Algolia — We rewrote the Algolia CLI for AI agents](https://www.algolia.com/blog/engineering/we-rewrote-the-algolia-cli-for-ai-agents) | engenharia (empresa) | validada |
| 5 | [Arcjet — Designing a CLI for AI agents](https://blog.arcjet.com/designing-a-cli-for-ai-agents/) | engenharia (empresa) | validada |
| 6 | [Speakeasy — Engineering an agent-friendly CLI](https://www.speakeasy.com/blog/engineering-agent-friendly-cli/) | engenharia (empresa) | validada |
| 7 | [MCP spec — Tools](https://modelcontextprotocol.io/specification/2025-06-18/server/tools) | spec formal | validada |
| 8 | [Anthropic — Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) | guia oficial | validada |
| 9 | [OpenAI — Function calling guide](https://developers.openai.com/api/docs/guides/function-calling) | doc oficial | validada |
| 10 | [anthropics/skills — tool-use-concepts.md](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/tool-use-concepts.md) | skill oficial | validada |
| 11 | [Stripe — Idempotent requests](https://docs.stripe.com/api/idempotent_requests) / [Stripe CLI](https://docs.stripe.com/cli) | doc oficial | validada |
| 12 | [gh help formatting](https://cli.github.com/manual/gh_help_formatting) / [man gh (exit codes)](https://man.archlinux.org/man/extra/github-cli/gh-issue-view.1.en) | doc oficial | validada |
| 13 | [MCPOrbit — MCP tool annotations](https://mcporbit.com/blog/mcp-tool-annotations-read-only-destructive) / [antigravity-sdk issue #62](https://github.com/google-antigravity/antigravity-sdk-python/issues/62) | análise + issue | validada (spec) / emergente (uso por hosts) |
| 14 | [pydantic-ai issue #5217 — isError→ModelRetry anti-padrão](https://github.com/pydantic/pydantic-ai/issues/5217) | issue | validada como evidência de anti-padrão |
| 15 | [browser-use issue #5252 — classificação de falhas do Codex](https://github.com/browser-use/browser-use/issues/5252) | issue | validada como evidência |
| 16 | [wordpress-cli (wpx)](https://github.com/osodevops/wordpress-cli) | implementação | emergente |
| 17 | [slackcli](https://github.com/jackchuka/slackcli) | implementação | emergente |
| 18 | [CLI-Anything (HKUDS)](https://github.com/HKUDS/CLI-Anything) | framework acadêmico | emergente |
| 19 | [llmstxt.org](https://llmstxt.org/) / [awesome-ai-conventions](https://github.com/GuilhermeAlbert/awesome-ai-conventions) | proposta + survey | emergente |
| 20 | [rebel-app MCP_CONNECTOR_WORKFLOW.md](https://github.com/mindstone/rebel-app/blob/main/docs/project/MCP_CONNECTOR_WORKFLOW.md) | prática (RELATED TOOLS/COMMON MISTAKES) | emergente |
| 21 | [tessl registry — cli-design skill](https://tessl.io/registry/skills/github/joelhooks/joelclaw/cli-design) | registry (evidência fraca) | emergente |
