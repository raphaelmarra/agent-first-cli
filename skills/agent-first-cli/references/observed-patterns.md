# Patterns observed in real CLIs

This method came from studying about 25 production integration CLIs, all operated by LLM agents. They cover ERP, banking, email, ads, analytics, marketplaces, social networks and hosting. The numbers below come from their manifests.

## Copy

| CLI | What to copy | Numbers |
|---|---|---|
| **ERP** | `<domain>.<action>.raw` naming: `.raw` is a marker, not a level. JSON Schema 2020-12 with `additionalProperties: false`. Error catalog with exit code, retryable, remedy and evidence. Product resolver in steps (alias → exact ID → exact name → partial SKU) that returns `none` with questions. | 231 operations, 51 domains, 99% at 2 levels |
| **Ads** | Clean semantic grouping: `ads`, `campaigns`, `query`, `account`, `conversions`, `reports`, `targeting`, `system`. | 185 operations, 10 domains, 100% at 2 levels |
| **Shopping product catalog** | Facades born from real requests, each solved in ≤3 calls. Sealed plan → approve → read back. Help ≤2 KB. Self-test. | 372 operations |
| **Bank** | Full envelope with `ok`, `class`, `data`, `plan`, `readback`, `pagination`, `next` and `error` (code, cause, retryable, next, field). Idempotency and resolvers. | 96 operations, 2 levels |
| **Email** | Catalog and facade have their own schemas: the catalog is a command. | 2 levels |

## Avoid

| CLI | Defect | Why it hurts an LLM |
|---|---|---|
| **Marketplace** | up to 10 levels | mirrors the API path; the LLM gets lost in the tree |
| **Analytics / tag manager** | up to 6 levels | same |
| **Business profile on maps** | up to 7 levels | same |
| **Shopping product catalog** | up to 6 levels despite good facades | depth inherited from the API, not the business |
| **Short-video social network** | 57 domains with verb suffixes (`-plan`, `-apply`, `-recover`, `-verify`) | the verb becomes a domain and the catalog explodes |
| **Email (old version)** | glued intents (`findreread`) | unreadable; the LLM cannot infer the action |
| **ERP (parallel CLI)** | 2nd surface labeled "not for agents" | 2 surfaces for the same API; keep 1 |

## General lesson

- The best CLIs (ERP, bank, catalog) combine 3 things: an error contract, plans with read-back, and resolvers with states.
- None of them combines those 3 with ≤2 levels and full native coverage at the same time. This method does.
