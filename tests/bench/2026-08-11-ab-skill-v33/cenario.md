# Cenário A/B: skill v3.2 (estável) vs. v3.3exp (6 patches) — e2e Tiny v2, 16 endpoints

**Classificação:** hipótese (B ≥ A em cobertura dos gaps + custo) + componente (auditoria adversarial mede fidelidade nos dois braços).
**Hipótese:** a skill experimental v3.3 (6 patches dos gaps do e2e) produz, sobre as **mesmas fontes congeladas**, entrega **igual ou melhor** que a v3.2 — com os 6 gaps resolvidos por instrução (não por improviso) e custo de extração menor (render `.md` oficial).

## Braços

- **A (congelado):** `tests/tiny/` — entrega do e2e com skill v3.2 (16 modelos, GRAFO, LACUNAS, RELATORIO). Já existe; não se roda de novo.
- **B:** `tests/tiny-b/` — 1 agente fresco executando `skills/modelar-api-agent-first-v33exp/SKILL.md`, sobre **as mesmas fontes congeladas** (`tests/tiny/fontes/` — proibido re-baixar; a doc pode ter mudado e o confundidor de fonte já nos custou um veredito). Executor B não lê nada de `tests/tiny/` (braço A) nem dos artefatos desta bancada.

## Critérios de passou/reprovou (commitados antes da execução)

### Cobertura dos gaps (o coração do teste)
- [ ] **Gap 1:** B usa o render `.md` oficial por instrução da skill (evidência: cita o probe no relatório; não "descobre por acaso").
- [ ] **Gap 2:** B registra a cobertura parcial do llms.txt (alvo fora do índice) explicitamente.
- [ ] **Gap 3:** constraint de `pesquisar-pedidos` sai como `AtLeastOne` (não forçada em `relational`).
- [ ] **Gap 4:** divergências intra-fonte (situacao 3 grafias, tamanhos incluir vs obter) registradas com a classificação nova e variantes ancoradas.
- [ ] **Gap 5:** tabelas de domínio sem schema → lacuna `tabela-indocumentada` (não "externa" genérica).
- [ ] **Gap 6:** estabilidade executada com distância de contexto (procedimento do patch 6), registrada como tal.

### Qualidade e custo
- [ ] **Fidelidade (auditoria adversarial):** amostra de 5 modelos por braço, mesmo auditor-cego-por-amostra; B não pode ter taxa de reprovação > A (+1 p.p. de tolerância).
- [ ] **Cobertura funcional:** B cobre os 16 endpoints e produz GRAFO + LACUNAS + RELATORIO com ≥ as estatísticas de A (arestas por tipo não pode cair >10% sem explicação).
- [ ] **Custo:** tokens/tempo de B ≤ A (espera-se queda pelo render `.md`); medido por relatório do executor.

### Vereditos
- **MELHOROU:** 6/6 gaps cobertos + fidelidade dentro da tolerância + cobertura funcional mantida.
- **PIOROU:** fidelidade cai além da tolerância, ou cobertura funcional cai.
- **IGUAL/INCONCLUSIVO:** gaps parcialmente cobertos (3–5) com qualidade mantida → decisão de merge gap a gap.

## Registro

`tests/bench/2026-08-11-ab-skill-v33/resultados.md`. Se MELHOROU → merge v3.3 na skill estável (skill experimental é deletada); senão → postmortem gap a gap.
