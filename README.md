# Agent-First CLI

![Agent-First CLI: human-first vs agent-first](assets/social-preview.png)

**Design CLIs and API tools that LLM agents use correctly on the first try.**

A method, packaged as an [Agent Skill](https://agentskills.io) (`SKILL.md`), for building command-line tools and API wrappers whose user is an AI agent — Claude Code, Codex, Cursor, MCP clients, or any LLM with a shell.

[Português](i18n/pt-BR/README.md)

---

## The problem

Most API CLIs are built for humans. They mirror the API's URL tree, return free-text errors and assume someone reads the docs. An LLM agent fails on that ground: it picks the wrong command, invents fields, retries a write and creates a duplicate order.

## Before and after

```text
Human-first (API mirror)                    Agent-first
──────────────────────────────────────────  ─────────────────────────────────────────
accounts.v1.orders.lineItems.create         sales.order-create        ← facade
error: "400 Bad Request"                    sales.orders-create.raw   ← native API
writes immediately, no way back             { ok, data, plan, next, error{...} }
"customer acme" → takes the 1st hit         exit 3 = plan; --execute = effect; read back
                                            resolver: none | one | many + candidates
```

## The rules in 30 seconds

1. **At most 2 levels.** `<domain>.<action>`, domain first.
2. **The whole native API exists as `.raw`.** `.raw` is a marker, not a level.
3. **Per-domain facades** solve real requests in ≤3 calls by composing `.raw` commands.
4. **Resolvers with 3 states:** `none`, `one`, `many`. On `many`, they never pick alone.
5. **Typed schemas** for input and output (JSON Schema 2020-12).
6. **One envelope** for every output: `ok`, `data`, `plan`, `readback`, `pagination`, `next`, `error`.
7. **Fixed exit codes:** `0` ok · `1` failure · `2` usage error · `3` plan only, nothing sent.
8. **Actionable errors:** `code`, `cause`, `retryable`, `next` (the corrected command). Backoff on 429.
9. **Safe writes:** plan → `--execute` → read back, with an idempotency key.
10. **Bounded pagination**, with the ready-to-run command for the next page.
11. **Normalized data:** money in integer cents, ISO dates with time zone.
12. **Invisible credentials:** resolved by the CLI, never printed.
13. **Help and catalog written for LLMs.** Each help ≤2 KB and says when NOT to use the command.

Full spec: [`skills/agent-first-cli/SKILL.md`](skills/agent-first-cli/SKILL.md).

## Install

Works with any agent that reads Markdown skills.

```bash
git clone https://github.com/raphaelmarra/agent-first-cli
# Claude Code
cp -r agent-first-cli/skills/agent-first-cli ~/.claude/skills/
# Codex / other agents: copy into your skills folder or reference SKILL.md from AGENTS.md
```

Then ask your agent: *"build an agent-first CLI for the X API"*.

## What's inside

```text
skills/agent-first-cli/
  SKILL.md                          the method: priorities, constraints, target, spec, verification
  references/envelope.md            envelope, resolver, plan and error catalog, with examples
  references/observed-patterns.md   what real integration CLIs got right and wrong
i18n/pt-BR/                         Portuguese version
```

## How a CLI built with this method is verified

A CLI is done only when it passes 6 checks:

1. Reads against real data.
2. A real write on a test record, with read-back and rollback.
3. Coverage against the live official spec: missing 0, extra 0.
4. Input fuzzing: 0 tracebacks.
5. **Blind agent:** an LLM that sees only the help and real requests — never the code — tries to solve each request. Repeat until nothing above "minor" remains.
6. Regression against the previous CLI, when one exists.

## Where it comes from — and its limits

- Distilled from about 25 production integration CLIs (ERP, banking, email, ads, analytics, marketplaces, social networks) operated daily by LLM agents. See [observed patterns](skills/agent-first-cli/references/observed-patterns.md).
- Not yet applied from scratch to a new CLI and measured against its own target. That is the next step; reports are welcome.
- The previous version of this repo (N1/N2/N3 methodology, ADRs, benches) lives in the git history, tag `v2-metodologia-n1n2n3`.

## Contributing

Issues and PRs are welcome — especially before/after examples from real CLIs and blind-agent reports.

## License

MIT. See [LICENSE](LICENSE).
