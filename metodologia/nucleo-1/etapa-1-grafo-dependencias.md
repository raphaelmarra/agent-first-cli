# Núcleo 1 · Etapa 1 — Grafo de dependências (ODG) em escala

> Transformar o inventário (Etapa 0) + a spec/doc num **grafo máquina-legível** de dependências entre endpoints, e renderizar dele os documentos por domínio para agentes.
> v2 — incorpora auditoria de escala (2026-08-11), ADR 0004 e validação em 3 APIs. Substitui o formato prosa-por-domínio da v1 como fonte da verdade.

## Princípio central

**Dois artefatos, duas audiências, uma fonte.** O grafo (`odg.yaml`) é a fonte única da verdade — máquina-legível, lintável, consultável. Os Markdowns por domínio são **renderizados** a partir dele — jamais editados à mão. (Estudo arXiv 2604.13108: acurácia idêntica entre formatos — logo, cada formato serve ao seu consumidor.)

## O grafo — schema

### Nó (endpoint)

```yaml
id: "tiny.v3.pedidos.obter"      # operationId ou "GET /pedidos/{id}" — estável, único
method: GET
path: /pedidos/{id}
domain: pedidos                   # partição MECE auditada pelo linter
source:
  kind: openapi                   # openapi | community | scrape | traffic | fuzz
  ref: specs/tiny-v3-swagger.json
summary: "Obtém um pedido pelo identificador"   # 1 linha, escrita para semantic matching
produces: [pedido.id, pedido.numero]            # campos da response
consumes: [pedido.id]                           # campos de input que referenciam recursos
```

### Aresta

```yaml
from: tiny.v3.pedidos.pesquisar   # produtor
to: tiny.v3.pedidos.obter         # consumidor
type: consumes                    # consumes | produces | writes | auth | sequence
field: pedido.id                  # o dado que flui
confidence: 0.9                   # 0..1 — ver regras abaixo
evidence:
  - kind: schema-match            # schema-match | naming-heuristic | embedding | llm-inference | doc-note | runtime-trace | manual
    ref: "pesquisar.responses.200.items[].id → obter.parameters.id"
validated: false                  # true só após confirmação dinâmica (fase 2)
validatedAt: null
```

### Regras de confidence (normativo)

| Origem da aresta (`evidence.kind`) | confidence |
|---|---|
| `schema-match` ($ref compartilhado) | 0.95 |
| `schema-match` (nome+tipo exato) | 0.85 |
| `naming-heuristic` (sufixo `_id`, path template) | 0.7 |
| `embedding` (similaridade ≥0.7) | 0.6 |
| `llm-inference` / `doc-note` (prosa da doc) | 0.5 |
| `runtime-trace` (validação dinâmica) | 1.0 + `validated: true` |

Toda aresta com `confidence < 1` gera entrada automática em lacunas até ser validada.

## O pipeline — 4 passadas de custo crescente

Cada passada só processa os pares **não resolvidos** pelas anteriores:

1. **Passada 1 — estrutural (grátis):** OpenAPI `links` explícitos + `$ref` de schema compartilhado + match exato nome+tipo (algoritmo RestTestGen, ~200 linhas).
2. **Passada 2 — naming (barato):** sufixos `_id`/`Id`, path template `/pedidos/{id}` ↔ campo `id`, singular/plural (heurísticas RESTler).
3. **Passada 3 — embeddings (médio):** sentence-transformers sobre nomes de parâmetros/campos, similaridade ≥0.7, top-3 por operação (AutoRestTest).
4. **Passada 4 — LLM (caro, <5% dos pares):** confirma/refuta arestas de confidence <0.7 e lê **prosa da doc** (notas de rodapé) — única fonte das arestas `writes` (escrita fantasma) e dos acoplamentos entre campos.

**Disparo da passada 4 (normativo):** endpoint de escrita (POST/PUT/PATCH/DELETE) com <2 arestas após passada 3, OU doc com notas de rodapé não mapeadas, OU par com confidence na zona 0.5–0.7.

## O linter (integridade — roda em CI/pre-commit)

- [ ] Toda aresta aponta para nó existente no grafo
- [ ] Todo endpoint em exatamente um domínio (partição MECE), zero órfãos
- [ ] `confidence` respeita a tabela por `evidence.kind`
- [ ] `validated: true` exige `validatedAt` e `evidence.kind: runtime-trace`
- [ ] Renomear `id` quebra o build (prova de integridade referencial — critério do bench)

Ferramentas: JSON Schema + ajv/check-jsonschema para estrutura; script próprio para regras referenciais.

## O render (YAML → Markdown por domínio)

Template Nunjucks gera `docs/dominios/<dominio>.md` (2–10K tokens) no formato canônico: `Instructions` (regras imperativas e armadilhas), `Endpoints` com propósito + params enxutos + arestas inline (`Produz:` / `Consumido por:` / **Escreve em:**), `Optional` para edge cases. Idempotente: dois renders seguidos produzem diff vazio (critério do bench).

## Fronteira com a Etapa 2

Esta etapa entrega o grafo e os docs. **Orquestração** (sequências de chamadas para um outcome, ex.: `pedido.criar`) é Etapa 2 — que exporta workflows em **Arazzo** usando os ids e arestas daqui (ADR 0004).

## Bancada de validação

`tests/bench/2026-08-11-nucleo1-escala/cenario.md` — primeiro alvo: Tiny v3 (197 endpoints, spec pronta); reproduzir ≥7 das 8 arestas estáticas do piloto artesanal `pedido.incluir`; LLM em <5% dos ~19k pares.
