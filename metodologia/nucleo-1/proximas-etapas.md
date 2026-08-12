# Núcleo 1 — Próximas etapas

**Decisão de estratégia (Gouve, 2026-08-11):** não otimizar agora. Primeiro deixar **funcional**, avançar pelos núcleos, validar um **E2E completo** (lista raw → CLI agent-first funcionando). Só depois de validado o caminho inteiro, voltamos melhorando cada núcleo. Este arquivo é o backlog que garante que nada se perca até lá.

## Sequência macro

```text
N1 funcional (mínimo)  →  N2 funcional  →  N3 funcional  →  E2E validado
                                                              ↓
                                          loop de otimização por núcleo
```

## O mínimo para o N1 estar "funcional"

Critério único: **a mesma skill v3.3, sem adaptar passos, produz o modelo de uma segunda API** (Meli ou Inter). Feito isso, o N1 está liberado para alimentar o N2 — mesmo com os gaps abaixo em aberto.

## Backlog de otimização do N1 (retomar após o E2E)

Gaps conhecidos, agrupados por tema. Nenhum é bloqueante para avançar.

### Skill (metodologia)

- **Cross-page:** regra absorvida na v3.3 (buscar em TODAS as fontes congeladas antes de declarar `tabela-indocumentada`) e reforçada na v3.4 — item encerrado.
- **Dificuldades do executor da bancada v3.4** (`tests/bench/2026-08-12-n1-v034-exemplo-escrita/resultados.md`): target de aresta `writes` quando o dono do recurso não é endpoint modelado; classificação por campo em volume (~75 campos — a regra de grupo da v3.2 não cobre classificação); proveniência de `action` em `errors` quando a fonte não documenta ação; congelamento de fontes da bancada deve incluir o `llms.txt`; rótulo de lacuna para semântica indocumentada (`semantica-indocumentada` foi ad hoc). Candidatas à v3.5.
- **9 gaps do braço B** do A/B (`tests/tiny-b/RELATORIO.md`) ainda não viraram patch na skill estável.

### Formato e ferramental

- **`odg.yaml` real + linter:** hoje só existe o render Markdown; o YAML-fonte-única (ADR 0004) ainda não foi implementado de verdade.
- **Pipeline determinístico** (pausado no agent-9): escalar sem depender de um agente geralista; código parcial no working tree (`pipeline/`, `tests_pipeline/`).
- **Instrumentação de custo:** tokens/tempo por endpoint nunca medidos — autorrelato inválido.

### Validação

- **Validação dinâmica:** confirmar arestas executando contra a API real (precisa credencial Tiny).
- **Inventário v2:** reconciliar 129 links da nav vs. 92 do olist-mcp.

### Higiene do repositório

- Artefatos fora da estrutura (`pipeline/`, `tests_pipeline/`, `casos/tiny/odg/`, `contratos/` vazio, slug `.v1` em `etapa-1-ingestao-documentacao.v1.md`) — decisão pendente, listada no `activeContext.md`.

## Regra de ouro desta fase

Gap novo descoberto durante o E2E **entra neste backlog, não vira desvio de rota**. A única exceção: gap que impede o próximo núcleo de funcionar — esse vira bloqueio e se resolve na hora.
