# Pesquisa A — Anatomia dos CLIs de referência (mercado)

- **Data:** 2026-08-12
- **Frente:** A — o que os CLIs modernos reconhecidos como bem desenhados (para humanos E agentes) fazem de fato, com evidência.
- **Método:** WebSearch + FetchURL sobre docs oficiais, repositórios e issues; nada sem URL acessada. O que não foi encontrado está marcado como **LACUNA** — não é suposição, é ausência verificada.
- **Objetos:** Stripe CLI, GitHub CLI (`gh`), Turso CLI, Vercel CLI, Railway CLI, Supabase CLI, PlanetScale CLI (`pscale`), RAVI (`filipexyz/ravi`).
- **Eixos (mesmos 7 para todos):** 1. superfície machine-readable · 2. exit codes semânticos · 3. dry-run e confirmações · 4. idempotência · 5. erros estruturados · 6. descobribilidade · 7. suporte explícito a agentes.

---

## 1. Stripe CLI

**1. Superfície machine-readable.** Comandos de recurso e HTTP (`stripe get/post/delete`) imprimem o JSON cru da resposta da API, sem envelope próprio; a referência oficial incentiva pipe para `jq` externo (https://docs.stripe.com/cli, https://docs.stripe.com/cli/get). **Não há** flag global `--json`/`--jq`/`--template` nem seleção de campos — os flags globais são só `--api-key`, `--color`, `--config`, `--device-name`, `--help`, `--log-level`, `--project-name`, `--version` (https://docs.stripe.com/cli/flags). `stripe listen` tem `--print-json` e `--print-secret` (modo scriptável); `stripe logs tail` tem `--format` (https://docs.stripe.com/cli/listen). `stripe fixtures` roda séries de requests a partir de arquivo JSON com interpolação `${nome:caminho}` — formato declarativo máquina-gerável (https://docs.stripe.com/cli).

**2. Exit codes.** **LACUNA** — nem a referência (https://docs.stripe.com/cli) nem o README (https://github.com/stripe/stripe-cli) documentam exit codes.

**3. Dry-run e confirmações.** Dry-run: **LACUNA** (nenhuma flag na referência completa). Delete pede confirmação interativa (`Enter 'yes' to confirm`), com bypass via `-c/--confirm` em `get/post/delete/events resend` (https://docs.stripe.com/cli/get). Modo não-interativo explícito: `stripe sandbox create --non-interactive` — "useful for scripting and **agent-assisted workflows**" (https://docs.stripe.com/cli). Login sem browser: `--api-key` ou `STRIPE_API_KEY` (https://docs.stripe.com/cli/api_keys).

**4. Idempotência.** Flag nativa `-i/--idempotency <key>` em `get/post/delete/events resend` (https://docs.stripe.com/cli/post). A API cacheia resultados (inclusive erros 500) por chave por ~24h; reuso com parâmetros diferentes gera erro; GET/DELETE são idempotentes por definição (https://docs.stripe.com/api/idempotent_requests). `Stripe::IdempotencyError` é um tipo de erro próprio (https://docs.stripe.com/error-handling).

**5. Erros estruturados.** Erros da API vêm em JSON com `code`, `doc_url`, `message`, `param`, `request_log_url`, Request ID e `type`; taxonomia de tipos com tabela "Problem/Solutions" por tipo — **ação sugerida embutida na doc do erro** (https://docs.stripe.com/error-handling). Lacuna parcial: não há documentação de como o CLI separa erros próprios (stderr) de erros da API (JSON).

**6. Descobribilidade.** `stripe resources` lista recursos; `stripe docs <path|recurso|evento>` e `stripe docs search` navegam a doc pelo terminal, com `--non-interactive` (https://docs.stripe.com/cli). Completion só bash/zsh, "not currently supported on Windows" (https://docs.stripe.com/cli). **LACUNA:** sem man pages nem schema introspectável exposto pelo CLI.

**7. Suporte a agentes.** `https://docs.stripe.com/llms.txt` oficial com seção normativa "Instructions for Large Language Model Agents" e toda página de doc em `.md` (fetch feito). MCP server hospedado `https://mcp.stripe.com` com tools `stripe_api_search/details/read/write` e recomendação explícita de confirmação humana (https://docs.stripe.com/mcp). Agent Toolkit oficial (https://github.com/stripe/ai). `stripe projects init` gera `AGENTS.md` automaticamente (https://docs.stripe.com/cli).

---

## 2. GitHub CLI (`gh`)

**1. Superfície machine-readable.** Trio documentado em `gh help formatting`: `--json <campos>` (omitir o argumento **lista os campos disponíveis** — introspecção embutida), `--jq <expr>` (jq embutido no binário), `--template` (Go templates com helpers) (https://cli.github.com/manual/gh_help_formatting). `gh api` é o escape hatch: JSON cru REST/GraphQL com `--paginate`, `--slurp`, `-i`, `--cache` (https://cli.github.com/manual/gh_api). Controle de TTY: `GH_FORCE_TTY`, `NO_COLOR`, `GH_PAGER` (https://cli.github.com/manual/gh_help_environment).

**2. Exit codes.** Documentados em `gh help exit-codes`: 0 sucesso, 1 falha genérica, 2 cancelado, 4 autenticação requerida (https://cli.github.com/manual/gh_help_exit-codes). Evidência de fragilidade: bugs históricos — `gh attestation verify` retornava 0 sem atestados (CVE-2025-25204, https://github.com/cli/cli/issues/10418) e `gh auth login --with-token` saía 1 em sucesso (https://github.com/cli/cli/issues/7008).

**3. Dry-run e confirmações.** Dry-run: **LACUNA ampla** — issues abertas pedem (#1145, #8375, #8887); exceção pontual `gh skill publish --dry-run` (https://cli.github.com/manual/gh_skill). `gh repo delete --yes` pula confirmação, **com guarda**: sem argumento de repo, o prompt aparece mesmo com `--yes` (https://cli.github.com/manual/gh_repo_delete). Não-interatividade: `GH_PROMPT_DISABLED`, TTY detection automática (https://cli.github.com/manual/gh_help_environment).

**4. Idempotência.** **LACUNA** — nem CLI nem API suportam idempotency keys; a mitigação comunitária é check-then-create (https://github.com/orgs/community/discussions/192764).

**5. Erros estruturados.** `gh api` devolve o JSON de erro da API no corpo; erros do próprio CLI são texto em stderr; `GH_DEBUG=1` aumenta verbosidade (https://cli.github.com/manual/gh_help_environment). **Lacuna parcial:** sem envelope JSON de erro unificado nem campo "ação sugerida".

**6. Descobribilidade.** Help com exemplos executáveis em toda página; help topics transversais (`formatting`, `environment`, `exit-codes`); man pages publicadas; completion para bash/zsh/fish/PowerShell (https://cli.github.com/manual/gh_completion). `--json` sem argumento = introspecção de campos (ver eixo 1).

**7. Suporte a agentes.** Skill oficial no próprio repo: seção "Agent skills" do README — `gh skill install cli/cli gh` (https://github.com/cli/cli). Comando `gh skill` (preview) vira gerenciador de skills de agente (https://cli.github.com/manual/gh_skill). GitHub MCP Server oficial (https://github.com/github/github-mcp-server). `https://cli.github.com/llms.txt` retorna **404** (fetch feito) — a superfície para agentes é skill + MCP, não llms.txt.

---

## 3. Turso CLI

**1. Superfície machine-readable.** **LACUNA relevante: nenhuma flag `--json`** na referência oficial (https://docs.turso.tech/cli/db/list.md, .../create.md, .../show.md, .../destroy.md). Em vez disso, flags de extração pontual: `turso db show --url` / `--http-url` (https://docs.turso.tech/cli/db/show.md). A saída machine-readable é deslocada para a Platform API (REST + OpenAPI publicado em https://docs.turso.tech/api-reference/openapi.json) (https://docs.turso.tech/cli.md).

**2. Exit codes.** Não documentados. Evidência de código-fonte: todo erro sai com `os.Exit(1)`, sem diferenciação — e "not logged in" sai com **`os.Exit(0)`**, erro reportado como sucesso (https://raw.githubusercontent.com/tursodatabase/turso-cli/main/internal/cmd/root.go).

**3. Dry-run e confirmações.** Dry-run: **LACUNA**. `turso db destroy` exige confirmação, bypass `-y/--yes` (https://docs.turso.tech/cli/db/destroy.md). `--headless` em `auth login` para CI; `TURSO_API_TOKEN` por env (https://docs.turso.tech/cli/headless-mode.md).

**4. Idempotência.** **LACUNA** na CLI. Evidência indireta de não-idempotência: a Platform API responde `409 Conflict — Resource already exists` (https://docs.turso.tech/api-reference/response-codes.md).

**5. Erros estruturados.** Erros em texto humano, mas com **ação sugerida embutida** ("database not found. List known databases using turso db list") (https://raw.githubusercontent.com/tursodatabase/turso-cli/main/internal/cmd/db.go). API: HTTP status + mensagem, sem código de domínio (https://docs.turso.tech/api-reference/response-codes.md).

**6. Descobribilidade.** Help Cobra por comando; completion gerada pelo Cobra (https://github.com/tursodatabase/turso-cli). Schema introspectável só via OpenAPI da Platform API.

**7. Suporte a agentes.** `llms.txt` oficial + convenção `.md` por página (https://docs.turso.tech/llms.txt). MCP hospedado `https://mcp.turso.ai/mcp` com OAuth 2.1, tokens escopados, audit log e **operações destrutivas rotuladas para o agente confirmar antes** (https://docs.turso.tech/integrations/mcp.md). Repo oficial de skills: `tursodatabase/agent-skills` (https://github.com/tursodatabase/agent-skills/blob/main/skills/turso-db/SKILL.md).

---

## 4. Vercel CLI

**1. Superfície machine-readable.** Sem flag global `--json`; JSON **por comando** (`vercel skills --json` — "machine-readable output for scripts and agents"; `vercel flags list --json`; `vercel contract --format json`) (https://vercel.com/docs/cli/skills, https://vercel.com/docs/cli/flags, https://vercel.com/docs/cli). Escape hatch: `vercel api [endpoint]` (beta) com JSON cru da REST API (https://vercel.com/docs/cli). **LACUNA:** sem envelope documentado nem garantia de estabilidade de formato.

**2. Exit codes.** Convenção oficial **só na wiki antiga do repo**: 0 sucesso, 1 erro interno, 2 help, 3 deprecated, 4 erro do usuário, 5 dependência — com o disclaimer "this may not always be true" (https://github.com/vercel/vercel/wiki/Home/b800435421779873e63cdce8ee2f645add904fb4). Vigência incerta.

**3. Dry-run e confirmações.** Dry-run só em `vercel upgrade --dry-run` (https://vercel.com/docs/cli) — **LACUNA** nos demais. **Flag global `--non-interactive`**: "Use it for CI/CD pipelines, scripts, and agent environments. **When the CLI detects that it is running under an agent, non-interactive mode is the default**" — detecção de agente documentada (https://vercel.com/docs/cli/global-options). `--yes` por comando; `VERCEL_TOKEN` recomendado sobre `--token` para não vazar em process list (https://vercel.com/docs/cli).

**4. Idempotência.** **LACUNA** (sem idempotency keys). Evidência pontual de operação idempotente: `vercel agent init` usa marcadores e reexecução não-destrutiva (https://vercel.com/docs/cli/agent).

**5. Erros estruturados.** Erros em stderr com prefixo `Error:` e ação sugerida em prosa; alguns comandos têm códigos estruturados (`missing_clients` em `vercel mcp`) (https://vercel.com/docs/cli/mcp). **LACUNA:** sem formato de erro JSON documentado.

**6. Descobribilidade.** `vercel help`, uma página de doc por comando com exemplos (índice em https://vercel.com/llms.txt). `vercel metrics schema` para introspecção de métricas. **LACUNA:** sem shell completions documentadas.

**7. Suporte a agentes.** `vercel agent init` escreve best practices em `AGENTS.md`/`CLAUDE.md` de forma não-destrutiva (https://vercel.com/docs/cli/agent); `vercel mcp` configura clientes para `https://mcp.vercel.com` com escopo por projeto (https://vercel.com/docs/cli/mcp); `vercel skills` descobre skills com `--json` "for scripts and agents" (https://vercel.com/docs/cli/skills); seção oficial "Agent Resources" (https://vercel.com/llms.txt); `vercel agent-runs` para inspecionar runs de agentes (https://vercel.com/changelog/agent-runs-vercel-mcp-cli).

---

## 5. Railway CLI

**1. Superfície machine-readable.** **Flag global `--json`** documentada: "outputs results in JSON format, useful for scripting and automation" (https://docs.railway.com/cli/global-options). `railway api` é JSON-first (GraphQL; `--compact`) (https://docs.railway.com/cli/api.md). **Ressalva comprovada:** issue #722 — `--json` não honrado em todos os caminhos (`railway domain --json` retorna texto se o domínio já existe) (https://github.com/railwayapp/cli/issues/722).

**2. Exit codes.** Por comando, sem tabela global: `railway api` sai com erro em HTTP não-2xx ou `errors` GraphQL, com `--allow-errors` para inspeção; `railway config plan --detailed-exit-code` sai **2 quando há mudanças pendentes** (padrão Terraform) (https://docs.railway.com/cli/api.md, https://docs.railway.com/cli/config.md). **LACUNA:** tabela geral.

**3. Dry-run e confirmações.** Dry-run de verdade via IaC: `railway config plan` ("Preview changes without applying them"); `apply` roda plan fresco antes de aplicar (https://docs.railway.com/cli/config.md). `-y/--yes` global; **confirmação em dois níveis**: `--yes` pula prompts, `--confirm-destructive` exigido para mudanças destrutivas "in non-interactive, JSON, or **agent sessions**" (https://docs.railway.com/cli/config.md). `RAILWAY_TOKEN`/`RAILWAY_API_TOKEN` por env; `login --browserless` (https://docs.railway.com/cli).

**4. Idempotência.** Sem idempotency keys (**LACUNA**), mas IaC declarativo/convergente por design: plan mostra diff, apply aplica só o que mudou (https://docs.railway.com/cli/config.md).

**5. Erros estruturados.** `railway api`: erros GraphQL no array `errors` do corpo, controlando exit status (https://docs.railway.com/cli/api.md). **LACUNA:** sem envelope de erro JSON para os demais comandos; issue #722 sugere inconsistência.

**6. Descobribilidade.** Uma página de doc por comando; completion para 5 shells (https://docs.railway.com/cli/completion). **Introspecção viva**: `railway api search <termo>`, `railway api describe <Tipo>`, `railway api schema` — "Schema results always come from live introspection, so they never drift from what the API supports" (https://docs.railway.com/cli/api.md). `llms.txt` + `llms-full.txt` + `.md` por página (https://docs.railway.com/llms.txt).

**7. Suporte a agentes (o mais explícito do mercado junto com pscale).** Página oficial "Railway for Agents" com matriz quando-usar CLI/MCP/skills (https://docs.railway.com/agents.md); instalador `curl -fsSL agents.railway.com | sh` que configura MCP e skills para ferramentas detectadas (https://docs.railway.com/cli); comandos `railway agent`, `railway setup agent`, `railway mcp install`, `railway skills install`; MCP local (~50 tools) com **hints de destrutividade em nível de protocolo e preview antes de exigir `confirm: true`** (https://docs.railway.com/ai/mcp-server.md); skill oficial `use-railway` (https://docs.railway.com/ai/agent-skills.md).

---

## 6. Supabase CLI

**1. Superfície machine-readable.** Flag global `--agent <auto|yes|no>`: "Override agent detection" — em modo agente o CLI força saída JSON (https://supabase.com/docs/reference/cli/introduction); v2.106.0: "JSON output unless the user explicitly requested another output mode" (mirror do release: https://sourceforge.net/projects/supabase-cli.mirror/files/v2.106.0/). Flag global `--output [pretty|json|toml|yaml]` (https://github.com/orgs/supabase/discussions/31261). `supabase status -o env` exporta `KEY=value` para scripts (https://supabase.com/docs/reference/cli). **LACUNA:** sem envelope versionado/contratual — a própria skill oficial manda o agente descobrir via `--help` porque "the CLI structure changes between versions" (https://github.com/supabase/agent-skills/blob/main/skills/supabase/SKILL.md).

**2. Exit codes.** **LACUNA** de tabela global. Semântica por comando: `db lint --fail-on <none|warning|error>` controla quando sair não-zero (https://supabase.com/docs/reference/cli); `start --ignore-health-check` sai 0 mesmo com serviços doentes.

**3. Dry-run e confirmações.** `supabase db push --dry-run` ("Print the migrations that would be applied") e `db dump --dry-run` (https://supabase.com/docs/reference/cli). Confirmações interativas em `db pull`/`logout`; bypass documentado é por **env vars** (`SUPABASE_ACCESS_TOKEN`, `SUPABASE_DB_PASSWORD`), não `--yes` (**LACUNA** de flag global de auto-confirmação). Em modo JSON, prompt é proibido: erro `NonInteractiveError` (https://github.com/supabase/agent-skills/issues/188).

**4. Idempotência.** Sem idempotency keys; idempotência por estado: `db push` pula migrations já aplicadas via `supabase_migrations.schema_migrations` ("Linked project is up to date.") (https://supabase.com/docs/reference/cli).

**5. Erros estruturados.** Em modo JSON/agente, envelope com `code` + `message` + `detail` + `suggestion` — exemplo real: `{"error":{"code":"NonInteractiveError","message":"Cannot prompt for input in JSON output mode","suggestion":"Provide all required values via flags"}}` (https://github.com/supabase/agent-skills/issues/188). `--debug` para logs em stderr; `--create-ticket` abre ticket de suporte em qualquer erro (https://github.com/orgs/supabase/discussions/31261). **LACUNA:** sem catálogo público de códigos de erro.

**6. Descobribilidade.** Help hierárquico (a skill oficial manda sempre descobrir via `--help`, nunca adivinhar); referência web com "Usage" + "Response" por comando; completion bash/zsh/fish/powershell (https://supabase.com/docs/reference/cli/introduction). **LACUNA:** sem introspecção machine-readable do próprio CLI.

**7. Suporte a agentes.** `https://supabase.com/llms.txt` com referência dedicada do CLI em `/llms/cli.txt` (fetch feito). MCP hospedado com feature groups, `read_only=true`, scoping por projeto e seção explícita de riscos de LLM (https://supabase.com/docs/guides/getting-started/mcp). Skills oficiais `supabase/agent-skills` com descoberta via `.well-known` (https://github.com/supabase/agent-skills).

---

## 7. PlanetScale CLI (`pscale`) — o exemplar mais maduro

**1. Superfície machine-readable.** Flag global `-f/--format human|json|csv` em todos os comandos — para automação é **obrigatória** ("Required for automation — JSON on stdout") (https://planetscale.com/docs/cli/deploy-request, https://planetscale.com/docs/cli/agent-guide). Sucesso em `pscale sql` retorna campos fixos (`status`, `database`, `branch`, `row_count`, `columns`, `rows`...). Contrato de estabilidade explícito: `issues[].code` "is stable and machine-readable; **branch on it, not on message text**" (https://raw.githubusercontent.com/planetscale/cli/main/AGENTS.md). `pscale agent-guide --format json` = bootstrap machine-readable com `first_command`, `hosted_mcp_url`, `skills_repo_url`, `conventions`, `next_steps` (https://planetscale.com/docs/cli/agent-guide). `pscale api` = passthrough autenticado da API (https://planetscale.com/docs/cli/api).

**2. Exit codes.** Documentados no AGENTS.md do repo: exit **1** = `action_required` (recuperável seguindo `next_steps`); exit **2** = `error` (https://raw.githubusercontent.com/planetscale/cli/main/AGENTS.md). Semântica fina no campo `issues[].code`, não no exit code.

**3. Dry-run e confirmações.** SQL destrutivo (`DELETE`/`DROP`/`TRUNCATE`) **bloqueado por default**: retorna `status: "action_required"`, `query_kind: "destructive"`; fluxo mandatório = pedir aprovação humana → re-rodar com `--force` ("Never use --force without explicit user approval"). Código dedicado `CONFIRMATION_REQUIRED`. Erro `TTY_REQUIRED`: "Command needs an interactive terminal; use the JSON alternative in next_steps" — o CLI detecta ausência de TTY e orienta a alternativa. `pscale import d1 start --dry-run` gera plano sem escrever (todas: https://raw.githubusercontent.com/planetscale/cli/main/AGENTS.md).

**4. Idempotência.** Sem idempotency keys, mas comportamento idempotente explícito: `branch resize` sem mudança retorna `{"result": "no_change"}`; change requests têm máquina de estados com `--wait`/`status` para polling (https://raw.githubusercontent.com/planetscale/cli/main/AGENTS.md).

**5. Erros estruturados (ponto mais forte).** Envelope de erro JSON único em **stdout**: `{"status": "error"|"action_required", "error": "...", "issues": [{"code", "message"}], "next_steps": ["comandos concretos..."]}` — código + mensagem + **ação sugerida sempre presentes**. Catálogo estável: `NO_AUTH`, `AUTH_INVALID`, `NO_ORG`, `INVALID_FLAG_PLACEMENT`, `TTY_REQUIRED`, `CONFIRMATION_REQUIRED`, `DESTRUCTIVE_SQL`, `NOT_FOUND`, `NETWORK_ERROR`, `COMMAND_FAILED`... Progresso vai para stderr, stdout tem um único JSON final (https://raw.githubusercontent.com/planetscale/cli/main/AGENTS.md).

**6. Descobribilidade.** `pscale agent-guide --format json` = auto-descoberta embutida no binário; referência completa por comando; completion para 4 shells; `pscale api` para o que o CLI não cobre (https://planetscale.com/docs/cli). **LACUNA:** sem JSON Schema formal publicado dos envelopes (contrato em prosa/tabelas).

**7. Suporte a agentes.** Página "Agent setup prompt" pronta para colar numa sessão de agente, publicada também em `.md` "so you can re-verify their authenticity" (https://planetscale.com/docs/agent-setup/prompt); AGENTS.md no repo do CLI como guia canônico; skills oficiais `planetscale/skills` (https://github.com/planetscale/skills); MCP hospedado com safeguards de escrita (UPDATE/DELETE sem WHERE bloqueados, DDL pede confirmação humana) (https://planetscale.com/docs/connect/mcp); `https://planetscale.com/llms.txt` com entradas dedicadas a agentes (fetch feito).

**Nota de produto:** o Hobby plan foi descontinuado em 2024 (https://planetscale.com/blog/planetscale-forever), mas **o CLI não está arquivado** — releases ativos (v0.288+ em jun/2026, https://github.com/planetscale/cli/releases) e o investimento recente é justamente agent-first.

---

## 8. RAVI (`filipexyz/ravi`) — o referencial agent-first normativo

Correção de escopo: o RAVI é um **runtime local-first para agentes de longa vida** cujo CLI é a superfície de operação para humanos e agentes; as declarações "agent-first" são normativas (specs com MUST/SHOULD em `.ravi/specs/`), não marketing. Fontes: README e specs lidos via raw.githubusercontent.com e tarball `main` (árvore de 2294 arquivos via API do GitHub).

**1. Superfície machine-readable.** Mandato normativo: "Machine-consumed commands **MUST** support `--json`" (https://raw.githubusercontent.com/filipexyz/ravi/main/.ravi/specs/cli/SPEC.md) — **enforced em CI** por meta-testes (`json-coverage.test.ts`, `pagination-coverage.test.ts`): se um comando não conforma, a build quebra (https://raw.githubusercontent.com/filipexyz/ravi/main/src/plugins/internal/ravi-dev/skills/cli-creator/SKILL.md). Contrato de canais: "stdout is reserved for the command payload only"; logs em stderr (https://raw.githubusercontent.com/filipexyz/ravi/main/docs/cli/overview.mdx). Envelope de listagem padronizado `{total, items, page:{limit, hasMore, nextCursor, ...}, filters}` — incluindo **`nextCommand` literal pronto para o agente executar** (spec cli/listing: https://raw.githubusercontent.com/filipexyz/ravi/main/.ravi/specs/cli/SPEC.md). Retornos tipados obrigatórios (`@Returns(schema Zod)`; schemas fracos `z.any()` são regressão que falha teste).

**2. Exit codes.** Convenção deliberadamente minimalista 0/1 ("Não invente '2 = uso'"), com exceções documentadas por comando (`ravi doctor`: 0/1/2/3 em modo strict) (cli-creator SKILL.md; https://raw.githubusercontent.com/filipexyz/ravi/main/.ravi/specs/doctor/output/SPEC.md). **LACUNA parcial:** sem tabela global de códigos semânticos.

**3. Dry-run e confirmações.** **Dry-run por padrão + `--execute`** para mutações (Slack Block Kit, Canvas, `sessions reset`, `artifacts publish`) (https://raw.githubusercontent.com/filipexyz/ravi/main/.ravi/specs/channels/slack/block-kit/SPEC.md; README). "Dry-run MUST write no files. Dry-run MUST execute no domain commands." (https://raw.githubusercontent.com/filipexyz/ravi/main/.ravi/specs/apps/import-cli/SPEC.md). **Risco declarado por comando** via decorator `@CommandAccess({kind, resource, action, risk: low|medium|high|destructive})` — metadado, não convenção (cli-creator SKILL.md). HITL estrutural: evento canônico `approval.requested`; `full-access` é break-glass com aprovação explícita do operador (README; permissions SKILL.md).

**4. Idempotência.** Por domínio, não transversal (**LACUNA** de política única): mutações idempotentes retornam `changed=false` **mas reportam o estado atual**; `--ensure` = create-idempotente que retorna o existente; outbox de calendário com `idempotency_key` e dedupe; "MUST NOT blindly retry non-idempotent sends unless an idempotency key makes the retry safe" (specs agents, slack/canvas, calendar/local-calendar, a2a/client — raw.githubusercontent.com/filipexyz/ravi/main/.ravi/specs/...).

**5. Erros estruturados.** Filosofia declarada: "Erros acionáveis — RUIM: `Error: EACCES`. BOM: `Invalid priority: X. Use low|normal|high|urgent` — sempre com o COMO corrigir. **Retorne o contexto que o agente gastaria uma chamada pra buscar**" (cli-creator SKILL.md §4). Códigos estáveis por domínio (cloud-auth: `AUTH_REQUIRED`, `AUTH_EXPIRED`, `RATE_LIMITED`...; "JSON output MUST include the safe error code") (https://raw.githubusercontent.com/filipexyz/ravi/main/.ravi/specs/cli/cloud-auth/SPEC.md). Envelope de guidance para permission-denial com `inspectCommands`, `preferredPath`, `breakGlass` — "Não parseie frase de erro para decidir o que pedir" (permissions SKILL.md). **LACUNA:** sem envelope de erro JSON universal para todo comando.

**6. Descobribilidade.** **`--help` como contrato comportamental completo** ("padrão-ouro"): "Um agente sem contexto tem que dirigir a CLI só lendo o help ('teste do agente cego'). Bloqueia entrega se falhar" — 14-16 seções canônicas (USE, NÃO USE, REGRAS HARD, HITL OBRIGATÓRIO, EXAMPLES, ON ERROR código→causa→fix, SEE ALSO...); cada flag carrega tipo | significado | origem | constraint | default (cli-creator SKILL.md). Introspecção de tools: `ravi tools list/show/manifest/schema/test` (https://raw.githubusercontent.com/filipexyz/ravi/main/docs/cli/overview.mdx). OpenAPI emitido do registry de comandos (fonte única). Saída humana aponta o próximo comando ("Next page: ravi tasks list --cursor ey...").

**7. Suporte a agentes.** README: "Local-first runtime infrastructure for long-lived AI agents"; specs sob `.ravi/specs` como "durable rules before agents touch governed areas" (https://github.com/filipexyz/ravi). AGENTS.md extenso na raiz; dezenas de SKILL.md internas; todo comando CLI vira tool de agente automaticamente; contexto de agente como credencial (`RAVI_CONTEXT_KEY` com capability mínima + TTL curto + audit). **LACUNA:** `llms.txt` ausente (404 confirmado).

**8. Filosofia declarada (a definição mais explícita encontrada de "agent-first").** "Agent-first — o consumidor é um agente autônomo com **contexto escasso**: alto sinal, IDs semânticos, `--json`, erros que se autocorrigem." Anti-patterns nomeados: wrap 1:1 de endpoint de API ("baixo sinal, queima contexto — consolide fluxos"), dump de dataset inteiro, ID críptico como output primário, output instável entre versões, `--help` fino sem exemplo ("falha o teste do agente cego"), segredo em flag/env (cli-creator SKILL.md, URL acima).

---

## 9. Síntese — o que separa um CLI agent-first excelente de um medíocre

Consolidando os 8 objetos, os marcadores de excelência (com pelo menos um exemplar comprovado cada):

1. **Contrato, não convenção.** O excelente *documenta e estabiliza* o contrato machine-readable: pscale — "branch on `issues[].code`, not on message text" (AGENTS.md do repo); RAVI — mandato `--json` enforced em CI. O medíocre tem `--json` "best effort": Railway issue #722 (JSON inconsistente entre caminhos do mesmo comando), Supabase — a skill oficial manda re-descobrir via `--help` a cada versão porque o formato muda.
2. **Envelope com próximo passo, não dado cru.** O excelente retorna o que o agente precisaria buscar numa chamada extra: pscale `next_steps` com comandos concretos; RAVI `nextCommand` literal na paginação. O medíocre devolve o JSON cru da API e delega ao consumidor (Stripe CLI sem `--json`, confiando em `jq` externo).
3. **Erro = código estável + ação sugerida, em canal previsível.** Excelente: pscale (envelope único em stdout, catálogo de códigos), Supabase modo `--agent` (`code/message/detail/suggestion`), RAVI ("erros que se autocorrigem"). Medíocre: erro só em texto humano em stderr (gh, Vercel) — ou pior: Turso saindo **0** em "not logged in" (evidência de código-fonte).
4. **Perigo é metadado, não convenção de nomenclatura.** Excelente: Railway `--confirm-destructive` separado de `--yes`; pscale `CONFIRMATION_REQUIRED` + `--force` gated; Turso MCP rotulando operações destrutivas; RAVI `risk: destructive` declarativo + dry-run por padrão. Medíocre: prompt genérico de yes/no com bypass indiscriminado (Stripe `-c`).
5. **Não-interatividade como modo de primeira classe.** Excelente: Vercel (detecção de agente → `--non-interactive` default), Supabase (`--agent` força JSON e proíbe prompt), pscale (`TTY_REQUIRED` orienta a alternativa). Medíocre: depender só de TTY detection implícita.
6. **Descobribilidade executável, não só legível.** Excelente: gh `--json` sem argumento lista campos; Railway `api search/describe/schema` com introspecção viva ("never drift"); pscale `agent-guide --format json`; RAVI `tools schema` + help como SSoT testado pelo "agente cego". Medíocre: help fino sem exemplos, sem schema.
7. **Ecossistema agente ao redor do CLI.** Os 8 convergem para o mesmo stack: llms.txt (Stripe, Turso, Vercel, Railway, Supabase, PlanetScale — só gh e RAVI não têm), MCP hospedado (Stripe, Turso, Vercel, Railway, Supabase, PlanetScale), skills oficiais (gh, Railway, Supabase, PlanetScale, Turso), AGENTS.md gerado pelo próprio CLI (Stripe, Vercel).
8. **Idempotência tratada explicitamente.** Nenhum CLI tem idempotency-key transversal (só Stripe, por herança da API). Os bons compensam por design: convergência declarativa (Railway `config`, Supabase migrations), `no_change`/`--ensure` (pscale, RAVI), `changed=false` reportando estado atual (RAVI).
9. **Exit codes: mínimo honesto > tabela fantasiosa.** Só gh (0/1/2/4), Vercel (wiki antiga com disclaimer) e pscale (1=action_required, 2=error) documentam; gh já quebrou o contrato na prática (CVE-2025-25204). RAVI escolheu 0/1 deliberadamente. Lição: poucos códigos, honrados, valem mais que taxonomia rica não enforced.
10. **Contexto escasso como premissa de design.** A formulação do RAVI resume o divisor: o consumidor é um agente com contexto escasso — alto sinal, IDs semânticos, nada de dump token-a-token, nada de wrap 1:1 de endpoint.

**Síntese em uma frase:** um CLI agent-first excelente trata o agente como consumidor de contrato (saída estável, erro acionável, risco declarado, descoberta executável, próximo passo embutido); o medíocre trata o agente como um humano rápido (texto bonito, prompts, JSON opcional e instável).

---

## 10. Implicações para o N3

### 10.1 Critérios acionáveis de excelência (checklist de aceitação do CLI gerado)

Derivados diretamente da seção 9; cada um é testável:

1. Todo comando finito expõe `--json`; o contrato JSON é estável entre versões e versionado/documentado. Idealmente enforced por meta-teste (padrão RAVI).
2. `stdout` = só payload; logs/progresso = `stderr`; separação vale também em modo erro.
3. Erros em JSON com `code` (estável, catalogado) + `message` + `suggestion`/`next_steps` (comandos concretos); saída humana sempre aponta o próximo comando.
4. Exit codes mínimos e honrados: 0 sucesso, 1 erro, e no máximo 1-2 códigos semânticos extras documentados (ex.: `action_required` estilo pscale, `changes present` estilo Railway/Terraform).
5. Ações destrutivas: bloqueadas ou gated por default; confirmação em dois níveis (`--yes` ≠ `--confirm-destructive`); dry-run por padrão ou `--dry-run` disponível em toda mutação ampla.
6. Modo não-interativo de primeira classe: flag global (`--non-interactive`/`--agent`), detecção de TTY/CI, e erro explícito (`TTY_REQUIRED`/`NonInteractiveError`) com a alternativa quando faltar input.
7. Idempotência explícita por operação: `--idempotency-key` quando a API suporta; senão create-idempotente (`--ensure`/`no_change`), convergência declarativa, ou erro `409`-like estruturado que o agente possa tratar — sempre documentado no contrato da operação.
8. Descobribilidade executável: `--help` completo o bastante para o "teste do agente cego" (exemplos, constraints, ON ERROR código→causa→fix); introspecção machine-readable (`--json` sem args lista campos, ou `describe`/`schema`).
9. Paginação bounded com envelope (`hasMore`, cursor) e idealmente `nextCommand` pronto; janelas default disclosed no JSON.
10. Contexto escasso: respostas de alto sinal (campos que informam a próxima ação), IDs semânticos, sem dump de dataset; workflows consolidados em vez de wrap 1:1 de endpoint.
11. Artefatos para o ecossistema do agente: AGENTS.md/skill gerados junto com o CLI; doc da referência em markdown.

### 10.2 Insumos que a implementação (N3) precisa receber

Para o CLI gerado satisfazer 10.1, o gerador precisa destes insumos — é esta lista que o gap-check N1+N2 deve confrontar:

**Do N1 (modelo da API / ODG):**

- **I1.** Catálogo completo de operações com verbo HTTP + path + risco (`read`/`mutate`; e classificação `low|medium|high|destructive`) — alimenta critérios 5 e 7.
- **I2.** Constraints IDL por campo (tipo, enum, formato, obrigatoriedade, default inferível) — para validação local antes da chamada e mensagens de erro acionáveis ("Use low|normal|high").
- **I3.** Catálogo de erros da API por operação (status + código de domínio + significado) — base do envelope de erro e do `retentar_com` (critério 3).
- **I4.** Suporte a idempotency key da API (header, escopo, TTL) por operação — decide entre `--idempotency-key` nativo e fallback `--ensure` (critério 7).
- **I5.** Arestas `consumes`/`produces` — para encadeamento (o output de um comando alimenta o próximo) e para IDs semânticos (qual campo é o identificador de cada recurso).
- **I6.** Paginação por endpoint (estilo cursor/offset, nome dos parâmetros, limite máximo) — para o envelope bounded (critério 9).
- **I7.** Comportamento de unicidade/conflito por operação de criação (ex.: 409 on duplicate) — para emular create-idempotente quando não há key (critério 7).
- **I8.** Autenticação: mecanismo, env var canônica, escopos — para modo não-interativo e mensagens de `NO_AUTH` acionáveis.

**Do N2 (contratos de tarefa / workflows):**

- **I9.** Comandos de negócio consolidados (workflow > endpoint) com seus parâmetros de alto nível — o que vira subcomando do CLI (critério 10).
- **I10.** Pivot/entity resolution por tarefa (como resolver nome→ID) — para IDs semânticos na superfície.
- **I11.** FSM com estado incerto por tarefa (o que fazer quando a chamada falha após efeito possível) — dirige o erro em 2 canais e o `retentar_com` (critério 3).
- **I12.** Política HITL por risco (o que exige confirmação humana, com qual payload de confirmação) — implementa o gating destrutivo (critério 5).
- **I13.** Estratégia de idempotência emulada por tarefa (dedupe por chave de negócio, check-then-create) — quando a API não oferece key (critério 7).
- **I14.** Confirmação única: payload compacto de pré-visualização (o que será feito, com defaults resolvidos) — alimenta o dry-run e o prompt de confirmação.

**Do runtime / da implementação (N3 provê, não vem de N1/N2):**

- **I15.** Envelope de saída padrão (sucesso/erro/paginação) e sua versão de contrato.
- **I16.** Catálogo de códigos de erro do próprio CLI (análogo ao pscale: `NO_AUTH`, `TTY_REQUIRED`, `CONFIRMATION_REQUIRED`, `NOT_FOUND`, `NETWORK_ERROR`...).
- **I17.** Convenção de exit codes + meta-testes de conformidade (`--json` coverage, paginação coverage).
- **I18.** Detecção de ambiente (TTY, CI, variáveis de agente) e flag global `--non-interactive`/`--agent`.
- **I19.** Geração do `--help` rico (seções canônicas: uso, regras, exemplos, ON ERROR) e das completions.
- **I20.** Geração dos artefatos de ecossistema: AGENTS.md/skill do CLI gerado.
- **I21.** Credenciais via env (nunca flag/segredo em argv) e redaction de valores sensíveis em saídas (padrão Railway `plan`).

### 10.3 Lacunas desta pesquisa

- Não verificado em nenhum CLI: envelope de erro JSON **universal** (todos têm por comando ou por modo, nenhum global formal com JSON Schema publicado — pscale descreve em prosa).
- Comportamento real de exit codes Railway/Supabase fora dos comandos documentados.
- Vigência atual da convenção de exit codes da Vercel (só em revisão antiga da wiki).
- RAVI: specs normativas de CLI ainda `status: draft` (embora `normative: true`).
