# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-11 (sessão 3 — estado atual consolidado + auditoria de estrutura)

## Estado atual

**Núcleo 1 está funcional como MVP, mas ainda não otimizado nem generalizado.** A skill `modelar-api-agent-first` v3.3 provou que consegue, sozinha, receber uma lista de links de documentação raw e entregar modelos de endpoint estruturados + grafo de dependências + lacunas, com alta fidelidade (98,4% no braço A/B) e sem alucinação pós-auditoria. O que falta é: (a) endurecimento do formato (`odg.yaml` real + linter), (b) cobertura de casos adversos (cross-page, 9 gaps do braço B, segunda API), (c) medição real de custo/tempo por endpoint e (d) pipeline determinístico que escale sem depender de um agente geralista.

## O que está pronto

- **Macroestrutura formalizada** (ADR 0006): N1 Modelo da API → N2 Workflow do agente → N3 Construir e testar.
- **Spec v3.3** em `metodologia/nucleo-1/`: Etapa 0 (inventário), Etapa 1 (grafo ODG + metadados enriquecidos), Etapa 2 (placeholder).
- **Skill executável v3.3** em `skills/modelar-api-agent-first/SKILL.md` — briefing versionado validado em bancada.
- **Evidências de qualidade:**
  - Bancada de enriquecimento: 98,4% fidelidade, 10/10 vs. baseline 7,5/10.
  - Bancada A/B v3.2 vs. v3.3: MELHOROU — 6/6 gaps cobertos.
  - E2E Tiny v2 (16 endpoints, braço A): 16 modelos + GRAFO (61 arestas) + 73 lacunas.
  - E2E braço B (mesmos 16 endpoints, skill experimental): 16 modelos + GRAFO + LACUNAS + RELATORIO.
- **Ciclo de aperfeiçoamento** documentado em `metodologia/ciclo-aperfeicoamento.md`.

## Estratégia: funcional primeiro, otimizar depois

Decisão do Gouve (2026-08-11): **não otimizar o N1 agora.** Deixar funcional, avançar para N2 e N3, validar um E2E completo (lista raw → CLI agent-first), e só então voltar melhorando cada núcleo. Gaps e melhorias do N1 ficam no backlog versionado: `metodologia/nucleo-1/proximas-etapas.md`. Regra de ouro: gap novo descoberto durante o E2E entra no backlog, não vira desvio de rota — salvo se bloquear o próximo núcleo.

## Auditoria de estrutura

**Bem colocados:**
- `memory-bank/`, `AGENTS.md`, `README.md`, `docs/`, `metodologia/`, `skills/`, `tests/bench/`, `tests/tiny/`, `tests/tiny-b/`, `casos/` (exceto `odg/`).

**Fora da estrutura / a decidir:**
- `pipeline/` — código do pipeline Etapa 1 na raiz. Deveria migrar para `src/pipeline/` ou `tools/pipeline/`.
- `tests_pipeline/` — testes do pipeline na raiz. Deveriam migrar para `tests/pipeline/`.
- `casos/tiny/odg/` — ODG gerado pelo pipeline pausado. Deveria ficar em `tests/tiny/odg/` (artefato de teste) ou ser descartado se o pipeline for refeito.
- `contratos/` — diretório vazio desde a fundação; manter para N2 ou remover.
- `metodologia/nucleo-1/etapa-1-ingestao-documentacao.v1.md` — nome fora do padrão (versão no meio do slug).

## Próximo passo

**Rodar a segunda API (Meli ou Inter) com a skill v3.3 sem adaptar passos** — é o critério único para declarar o N1 funcional e abrir o N2. Tudo o mais (v3.4, endurecimento, higiene de pastas) está no backlog em `metodologia/nucleo-1/proximas-etapas.md`, para a fase de otimização pós-E2E.
