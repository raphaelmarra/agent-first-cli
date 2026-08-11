# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-11 (sessão 2 — renomeação, modelo enriquecido, primeira bancada do ciclo)

## Onde estamos

- **Macroestrutura nova:** Núcleo 1 = da lista raw até a entrega, em etapas — Etapa 0 (inventário, validada em 3 APIs), Etapa 1 (modelo da API: grafo ODG + metadados enriquecidos), Etapa 2 (orquestração, crua). ADR 0005 registra a renomeação. Gouve esboçou macro visão futura: N1 conhecimento → N2 workflow → N3 construir/testar — a formalizar quando o N1 fechar.
- **Etapa 1 evoluiu para "modelo da API" (spec v3.1):** grafo ODG (4 passadas) + metadados enriquecidos por campo (slots, vocab, match_role, default_source) e por endpoint (semântica operacional, erros, constraints IDL, risco, idempotência, auth, exemplos) + QA normativo (checklist enforced, estabilidade, auditoria adversarial, amostragem). Fonte: pesquisa de 2026-08-11 (3 frentes) — TIL em `docs/til/2026-08-11-modelo-api-agent-first.md`.
- **Skill executável criada:** `skills/modelar-api-agent-first/` — briefing versionado do executor; spec manda, skill reflete. Ciclo de aperfeiçoamento em `metodologia/ciclo-aperfeicoamento.md`.
- **Primeira bancada do ciclo concluída:** `tests/bench/2026-08-11-enriquecimento-piloto/` — executor isolado rodou só a skill: 98,4% fidelidade à fonte, 18/18 lacunas legítimas, blind 10/10 vs. baseline 7,5/10. **Veredito INCONCLUSIVO** (Δ +25 < +30 commitado; confundidor: doc do Tiny regrediu entre baseline e candidato). 8 achados para a v3.2 no resultados.md.
- **Pipeline Etapa 1 (escala, Tiny v3):** subagente coder foi pausado pelo Gouve no meio (agent-9, resumível); artefatos parciais não commitados no working tree (`pipeline/`, `tests_pipeline/`, `casos/tiny/odg/`).

## Próximo passo (ao retomar)

**N1 — curto prazo:** (1) v3.4 (regra cross-page + 9 gaps do braço B); (2) segunda API (Meli ou Inter) — critério de validação do projeto: mesma skill sem adaptar passos. **Endurecimento:** (3) `odg.yaml` real + linter nos 16 modelos; (4) pipeline determinístico (agent-9 pausado, resumível) + tokens instrumentados; (5) validação dinâmica (precisa credencial Tiny); (6) inventário completo v2 (129 links da nav vs. 92 olist-mcp). **Gate de saída do N1 (não é tarefa do N1):** teste de prontidão N1→N2 — desenhar `pedido.criar` só com o modelo — executar ao abrir o N2. Pendências do Gouve: post LinkedIn (deixou pra lá); artefatos parciais do pipeline pausado no working tree.

## Decisões abertas

- "DARAP" — sigla do Gouve? (conceito existe como inferência produtor–consumidor)
- Escopo do scraper HTML→spec: núcleo separado (Tiny v2 e Meli precisam dele)
- Nome definitivo do que o Núcleo 1 produz ("modelo da API" é o candidato corrente)
- Template de bancada (`tests/bench/_template/`): destilar agora ou no segundo caso (indutivo)?

## Fatos que custaram descoberta (não re-descobrir)

- Spec do Banco Inter: `https://developers.inter.co/redocusaurus/<nome>.yaml` (URL escondida, achada via bundle JS)
- Spec Tiny v3: `https://erp.tiny.com.br/public-api/v3/swagger/swagger.json` (pública)
- URLs antigas do Tiny v2 (`tiny.com.br/api-docs/api2-*`) estão **404**; doc viva em `api-docs.erp.olist.com/api-v2/*` (Mintlify — **regrediu: 6 notas, sem numeração; a versão antiga tinha 15 notas numeradas** — baseline do piloto cita notas que não existem mais na fonte atual)
- Meli: portal BR é SSR (scrapável), global é shell SPA; MCP oficial em `mcp.mercadolibre.com/mcp`
- Ground truth comunitário Tiny v2: `github.com/mauriciogior/olist-mcp` (92 endpoints — a reverificar)
- Fonte raw da bancada de enriquecimento preservada em `tests/bench/2026-08-11-enriquecimento-piloto/baseline/fonte-raw.html`
