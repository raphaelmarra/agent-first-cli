# The single envelope

Every output uses this shape: success, plan or error. The LLM always reads the same fields.

```json
{
  "ok": true,
  "contract": "app/1",
  "operation": "sales.order-create",
  "class": "read | write | plan",
  "data": {},
  "resolution": null,
  "plan": null,
  "readback": null,
  "pagination": { "limit": 50, "returned": 50, "has_more": true },
  "next": "app sales.list --input '{\"cursor\":\"<CURSOR>\"}'",
  "warnings": [],
  "error": null
}
```

Rules:
- `next` is always a runnable command, or `null`. Never a vague sentence.
- Money: `{ "cents": 129900, "currency": "BRL" }`. Dates: `"2026-12-04T14:30:00-03:00"`.
- `class` comes from the real route (method and path), not from the command name.

## Resolver — 3 states

```json
"resolution": {
  "target": "customer",
  "hint": "acme",
  "state": "many",
  "strategies": [
    { "step": "alias", "result": "none" },
    { "step": "exact-name", "result": "none" },
    { "step": "partial", "result": "many", "total": 2 }
  ],
  "candidates": [
    { "customer_id": "<ID_A>", "name": "Acme Industries Inc.", "signals": ["name contains hint", "active tax ID", "ordered in last 90 days"] },
    { "customer_id": "<ID_B>", "name": "Acme Trading", "signals": ["similar name"] }
  ],
  "recommendation": "<ID_A> has recent history; confirm with the operator before writing.",
  "questions": []
}
```

- `one`: `candidates` has 1 item and `winning_strategy` is set.
- `none`: `candidates` is empty and `questions` holds what unblocks it, e.g. "Do you have the tax ID?".
- A write facade on `many` or `none` returns `ok: false` with `error.code = "resolution.ambiguous"` or `"resolution.none"`, exit 2.

## Plan (write without `--execute`, exit 3)

```json
"plan": {
  "plan_id": "pl_<ID>",
  "effect": { "method": "POST", "route": "/orders", "body": {} },
  "before": null,
  "after": { "total": { "cents": 180000, "currency": "BRL" } },
  "idempotency_key": "sales.order-create:<input-hash>",
  "planned_readback": "app sales.orders-get.raw --input '{\"order_id\":\"<NEW_ID>\"}'",
  "rollback": "app sales.orders-cancel.raw ...",
  "expires_at": "2026-12-04T15:00:00-03:00"
},
"next": "app system.plans-confirm --input '{\"plan_id\":\"pl_<ID>\"}' --execute"
```

## Error

```json
"error": {
  "code": "api.rate-limited",
  "class": "api",
  "message": "The API refused because of too many calls.",
  "cause": "HTTP 429",
  "retryable": true,
  "wait_seconds": 30,
  "field": null,
  "next": "app sales.list --input '{...}'"
}
```

Catalog in `contract/errors.json`:

```json
{
  "usage.invalid-field": { "exit": 2, "origin": "cli", "retryable": false, "remedy": "Fix the field named in error.field.", "evidence": "tests/fuzz/invalid-field.json" },
  "api.rate-limited":    { "exit": 1, "origin": "api", "retryable": true,  "remedy": "Wait wait_seconds and retry.", "evidence": "tests/evidence/429.json" },
  "write.unknown":       { "exit": 1, "origin": "cli", "retryable": false, "remedy": "Do NOT resend. Run the read-back and reconcile.", "evidence": "" }
}
```

| Exit | Meaning | The LLM should |
|---|---|---|
| 0 | ok | follow `next` or stop |
| 1 | execution failure | check `retryable`; if `false`, report |
| 2 | usage error | fix the input and retry |
| 3 | plan, nothing sent | show the plan and confirm |
