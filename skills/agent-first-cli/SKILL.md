---
name: agent-first-cli
description: Method for building a CLI (or API wrapper / tool layer) that an LLM agent operates alone and without mistakes. Covers full native API coverage with `*.raw` commands, semantic domain grouping in at most 2 levels, per-domain facades that compose the raw commands, resolvers with none/one/many states, typed input and output schemas, a single response envelope, actionable errors with fixed exit codes, safe writes (plan → confirm → read back) with idempotency keys, bounded pagination, flags and filters, LLM-oriented help and catalog, and tests with real data plus a blind-agent critic. Use when creating, refactoring or auditing a CLI, API integration, MCP-style tool set or agent tool layer ("build a CLI for API X", "wrap this API for agents", "the agent keeps misusing this tool", "standardize this CLI", "missing raw commands", "bad help text", "build the create-order facade").
---

# Agent-first CLI

Build a CLI that an LLM uses correctly on the first try. It must cover 100% of the native API and speak the language of business requests.

The reader of this CLI is an LLM, not a person. Every name, every help text and every error exists so that a model picks the right command, builds the right input and knows the next step without guessing.

## PRIORITIES (in this order, when they conflict)

1. **No wrong effect.** A wrong write costs more than a slow answer.
2. **The LLM never guesses.** The command, the input and the next step all come from the CLI itself.
3. **Full native API coverage.** No endpoint is left out (`*.raw`).
4. **Few calls per request.** A real request is solved by 1 facade, in at most 3 calls.
5. **Small output.** Bounded, paginated, no noise.

## CONSTRAINTS (non-negotiable)

- **C1. At most 2 levels:** `<domain>.<action>`. The `.raw` suffix is a marker, not a level: `<domain>.<action>.raw`. Never `a.b.c.d`.
- **C2. Domain first.** `sales.order-create`, never `create.sales`. The LLM starts from the subject, then picks the action.
- **C3. Every native operation exists as `.raw`.** It is faithful to the API: same field names, same semantics, typed schema. Coverage is proven against the live official source.
- **C4. Facades only compose.** A facade calls `.raw` commands and resolvers. It never talks to the API around them.
- **C5. Every write has 3 steps:** plan → confirm (`--execute`) → read back. Without `--execute`, nothing is sent and the exit code is 3.
- **C6. Every write carries an idempotency key.** Repeating the same key never duplicates the effect. An ambiguous response becomes `unknown`, and the CLI does not resend.
- **C7. A resolver never picks alone among several candidates.** It returns the candidates with their signals and a recommendation.
- **C8. One envelope** for every output, success or error (see `references/envelope.md`).
- **C9. Fixed exit codes:** `0` ok · `1` execution failure · `2` usage error (caller fixes it) · `3` plan only, nothing sent.
- **C10. Normalized data, ALWAYS:** money as integer cents plus currency, ISO 8601 dates with time zone, IDs named by type (`order_id`, not `id`).
- **C11. Credentials:** the CLI resolves them by itself and never prints, logs or returns the value.
- **C12. Bounded output:** a default limit (e.g. 50), a declared maximum, and `next` with the ready-to-run command for the next page.
- **C13. Versioned contract.** Changing a schema does not break existing callers. A breaking change gets a new version and a deprecation notice.

## TARGET (measurable)

| Metric | Target |
|---|---|
| `.raw` coverage vs official source | missing 0 · extra 0 |
| Command depth | 100% at ≤ 2 levels |
| Real requests solved by 1 facade | ≥ 90%, in ≤ 3 calls |
| Help per command | ≤ 2 KB, answering the 5 help points |
| Errors with `retryable` and `next` | 100% |
| Writes with plan, idempotency key and read-back | 100% |
| Blind agent (help only) picks the right command on the 1st try | ≥ 90% of real requests |
| Tracebacks or internal errors under input fuzzing | 0 |

## SPEC

### 1. Real requests first

Before any code, collect 15 to 30 real requests in the operator's words. Examples: "how much does customer X owe me?" or "create an order of 10 boxes of product Z for customer Y". Sources: chats, tickets, emails, usage history.

Record them in `facades.json`, each with the facade that solves it, the number of calls and the expected result. Domains and facades are born from these requests, not from the endpoint list.

### 2. Domains (semantic grouping)

1. Group by the business subject the operator talks about: `customers`, `sales`, `inventory`, `finance`. Do not group by API path (`merchant-accounts-v1alpha`).
2. A domain name is one short readable word. Avoid glued names (`findreread`) and API versions.
3. Use 5 to 15 domains. More, and the catalog becomes noise. Fewer, and each domain becomes a junk drawer.
4. The action is a verb or object-verb with hyphens: `list`, `get`, `order-create`, `price-update`. Use the same verb for the same thing across all domains.
5. A `.raw` command lives in the business domain of its resource: `sales.orders-create.raw`. Do not create a `raw` domain.
6. System domains, always present: `help` (catalog, operation, contract, errors) and `system` (health, diagnostics, plans-confirm).

### 3. The `.raw` layer (native coverage)

- Generate it from the official source (OpenAPI, discovery doc, reference docs) frozen in `source/` with revision and SHA-256.
- Each `.raw` command has a typed input and output schema derived from the source.
- Reads run directly. Writes follow C5 and C6, like any other write.
- Keep a check command, `system.surface-check`, that diffs the exposed surface against the live source and lists what is missing and what is extra.

### 4. Resolvers

A resolver turns a human hint (name, nickname, partial SKU, tax ID) into an ID.

- It tries strategies in order and records each one: confirmed alias → exact identifier → exact name → partial → fuzzy.
- Its output always has one state: `none`, `one` or `many`.
  - `one`: returns the ID and the strategy that resolved it.
  - `many`: returns up to N candidates with signals (what matched and how strongly) plus a recommendation. It never picks alone.
  - `none`: returns the questions that unblock it, e.g. "Do you have the full SKU or the GTIN?".
- A write facade requires state `one`. On `many` or `none` it stops and returns the candidates or the questions.
- A human confirmation may become a saved alias. A similarity score never becomes identity.

### 5. Facades

Each domain has facades that answer real requests. They compose resolvers and `.raw` commands.

Example: `sales.order-create` does:
1. `customers.resolve` → `customers.get.raw`
2. `products.resolve` → `products.get.raw`
3. `pricing.table-get.raw`
4. Builds the plan with the exact effect.

The facade output is the envelope (C8). When there is ambiguity, it carries the lookalike candidates so the agent can choose or ask.

### 6. Schemas

- JSON Schema 2020-12 for input and output of every operation, with `additionalProperties: false` on input.
- Every field has a `description` written for an LLM: what it is, its format and an example.
- Validate input before calling the API. Invalid input exits 2 with the field and the fix, and nothing is sent.

### 7. Flags and filters

- One pattern across all commands: `--input '<json>'` (or `--input @file.json`), `--json`, `--limit`, `--page`, `--execute`, `--dry-run`.
- Filters live in the input schema with business names: `since`, `until`, `status`, `customer`. Dates accept ISO and are normalized.
- No flag changes the meaning of another flag.

### 8. Errors

Every error comes in the envelope with: a stable `code` (e.g. `usage.invalid-field`, `api.rate-limited`), `message`, `cause`, `retryable`, `next` (the corrected command) and `field` when relevant.

- Keep the catalog in `contract/errors.json`. Each code has its exit code, origin (cli/api), remedy, and evidence that it happened or was provoked in a test.
- For HTTP 429 and 5xx: back off and retry up to N times, and report `retryable: true` with the wait time.
- Never return a traceback or raw, unclassified API text.

### 9. Help and catalog for LLMs

- `help.catalog` lists the domains and, inside each, facades first and then `.raw` commands, with one line of purpose per command.
- Each command's help is at most 2 KB and answers 5 points:
  1. What it is for, in one sentence.
  2. When to use it and when NOT to, with the right command for the other case.
  3. Minimal input, with a literal example that runs.
  4. Output shape.
  5. Effect: read or write, and what to confirm.
- Start every help with one fixed line: "This tool is operated by an LLM. Follow the `next` field of the envelope."
- Examples never contain real IDs. They use placeholders (`<ORDER_ID>`) and say how to find each one.

### 10. Safe writes

1. **Plan:** the exact effect (method, route, body), before/after values, the idempotency key, the planned read-back and the rollback.
2. **Confirm:** `--execute` or `system.plans-confirm <id>`. The plan is sealed, single-use and expires.
3. **Read back:** read the resource and compare it with the plan. A mismatch is not success.

What decides read vs write is the real route (method and path), never the command's label.

## FOLDER LAYOUT

```
<app>/
  source/          # frozen official spec (revision + SHA-256)
  schemas/         # <domain>.<action>[.raw].json (input and output)
  contract/        # errors.json, version, ID map
  domains/         # facades per domain
  raw/             # layer generated from the source
  resolvers/
  core/            # envelope, transport, retry, pagination, plans
  facades.json     # real requests → facade → calls
  tests/           # contract, fuzz, real data, blind agent
  build.py         # generates the manifest from code, never by hand
```

## VERIFICATION

All verification uses **real data**.

1. **Real reads.** Run every facade and a sample of `.raw` commands per domain against the real account. Store sanitized output in `tests/evidence/`.
2. **Real write on a test record.** Use a disposable record marked as a test: plan → execute → read back → rollback (e.g. a test product in the ERP). The first real write needs the owner's OK.
3. **Coverage.** `system.surface-check` against the live source must show missing 0 and extra 0.
4. **Fuzzing.** Hit every operation with invalid, empty and extreme input. Target: 0 tracebacks and 100% classified errors.
5. **Blind agent (independent critic).** A separate sub-agent gets ONLY the installed CLI and the real requests. It never sees the code or this reasoning. It solves each request using help and envelopes, and returns a prioritized defect list: wrong command, ambiguous help, error without `next`, more than 3 calls. Fix and repeat until nothing above "minor" remains.
6. **Regression.** If the CLI replaces another one, compare the shared operations and declare every difference.

## DONE WHEN

All 6 verifications pass and the TARGET is met.

Deliver:
- the CLI;
- `facades.json`;
- the coverage report;
- the final blind-agent report;
- the real-data evidence;
- a list of what was NOT done or proven.

## References

- `references/envelope.md`: the single envelope, resolver states and error examples.
- `references/observed-patterns.md`: what real integration CLIs got right and wrong, with patterns to copy.
