# ADR 0007: Validação híbrida (nativa quando existe, emulada quando não) e divisão de risco N1/N2

**Data:** 2026-08-12
**Status:** accepted

## Contexto

O estudo do Núcleo 3 (`metodologia/pesquisas/2026-08-12-nucleo3/`, síntese em `matriz-insumos.md`) verificou o que N1+N2 entregam para a implementação de um CLI agent-first. Duas decisões de desenho emergiram com alternativas reais:

1. **Entity resolution / validação de escrita.** O fluxo alvo ("mando entradas aproximadas → recebo matches com confiança → valido → subo o pedido completo") pode morar no servidor (endpoint esperto de match/validação/preview, padrão *validate-then-commit* — Terraform plan/apply, preview de invoice do Stripe) ou no CLI (composição de endpoints de pesquisa + scorer próprio). A premissa do framework é *qualquer API raw* — a Tiny, caso de referência, não tem endpoint esperto.
2. **Classificação de risco.** A pesquisa de mercado (frente A, I1) pede 4 bandas (`low|medium|high|destructive`) no modelo da API; o ODG hoje tem `read|write` binário e a granulação fina vive no contrato N2 (`helland: retriable|compensatable|pivot` + gates). A matriz registrou a divergência e pediu decisão (INS-2).

## Decisão

1. **Híbrido:** quando a API oferece endpoint nativo de match/validação/preview, o N1 o marca no ODG (metadado de papel, com proveniência) e o N2 o prefere no contrato; na ausência, o N2 emula (entity resolution por endpoints de pesquisa + prévia + confirmação). A emulação é o denominador universal; o nativo é o atalho preferido.
2. **Risco:** o N1 mantém `read|write` binário no ODG; as bandas finas ficam no N2 (`helland` + gates de confirmação). Nenhum campo novo de risco no N1; a spec v3.4 ganha nota normativa declarando a divisão.

## Alternativas consideradas

- **Só endpoint nativo (exigir API esperta)** — rejeitada: quebra a premissa "qualquer API raw"; a Tiny não oferece match/validate.
- **Só emulação (ignorar endpoint nativo quando existe)** — rejeitada: desperdiça match autoritativo do servidor (regra de negócio oficial) e adiciona roundtrips sem ganho.
- **4 bandas de risco no N1** — rejeitada: risco fino depende do contexto da tarefa (o mesmo endpoint é pivot num workflow e retriable em outro); o N1 modela a API, não a tarefa. Granulação fina no N1 duplicaria o que o N2 já materializa com `helland`+gates.

## Consequências

- **Positivas:** o framework serve qualquer API raw e aproveita APIs mais ricas quando aparecem; a divisão de risco mantém o ODG estável e a decisão fina onde o contexto existe (contrato); alinha o projeto ao padrão de mercado (validate-then-commit) sem depender dele.
- **Negativas/custos:** o N2 precisa carregar os dois caminhos (nativo e emulado) no contrato — complexidade de spec; o runner do N3 terá de suportar ambos; a marcação de papel nativo no ODG é mais um metadado a manter com proveniência.

## Notas

- Origem: `matriz-insumos.md` §2 (divergências entre frentes) e §3.2; discussão da sessão 2026-08-12 sobre o fluxo "endpoint esperto".
- A marcação concreta do papel nativo entra na spec N1 v3.4; a preferência "nativo > emulado" entra na skill N2 v0.3.3. Ambas passam por bancada antes de consolidar (ciclo de aperfeiçoamento).
