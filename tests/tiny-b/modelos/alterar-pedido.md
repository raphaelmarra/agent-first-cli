# Modelo — tiny.v2.pedidos.alterar

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/alterar-pedido.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.alterar
method: POST
path: https://api.tiny.com.br/api2/pedido.alterar.php
domain: pedidos
source:
  kind: scrape
  ref: tests/tiny/fontes/alterar-pedido.md
summary: "Altera dados de um pedido existente (substituição completa)"
produces: [pedido.id, pedido.numero]
consumes: [pedido.id, pedido.* (payload completo)]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.pedidos.obter → tiny.v2.pedidos.alterar | consumes | `pedido.id` + payload | 0.85 | schema-match: "id — ID do pedido a ser alterado" (Parâmetros); sequence reforçada por "A alteração substitui completamente os dados anteriores" (Observações) → ler antes de alterar |
| tiny.v2.pedidos.pesquisar → tiny.v2.pedidos.alterar | consumes | `pedido.id` | 0.85 | schema-match (ver obter) |
| tiny.v2.pedidos.incluir → tiny.v2.pedidos.alterar | sequence | estrutura do payload | 0.5 | doc-note: "Utilize a mesma estrutura XML do serviço de inclusão" (Observações) |
| tiny.v2.pedidos.alterar → tiny.v2.pedidos.obter | produces | `registro.id` | 0.85 | schema-match: retorno "registros[].registro.id" ↔ obter param `id` |

## Metadados por campo (request) — documented, seção Parâmetros

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none |
| id | int | sim | free | informable | blocking-key |
| pedido | xml | sim | free — **apenas XML declarado** (incluir aceita xml/json) → lacuna `divergencia-intra-fonte` | data | none |

O payload `pedido` segue a estrutura do incluir-pedido (ver modelo `incluir-pedido.md`) — doc-note acima; metadados de campos internos herdados por referência documentada, não re-extraídos aqui.

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Corrigir/atualizar um pedido existente em aberto ou aprovado."
  when_not_to_use: "Pedido fora de \"aberto\"/\"aprovado\" (faturado, enviado, cancelado...) — a doc diz que não pode ser alterado; para mudança de situação há endpoint próprio fora de escopo (nav-v2: /api-v2/pedidos/atualizar-situacao)."
  side_effects:
    - "Substitui completamente os dados anteriores (full replace — campos omitidos são perdidos)" — documented, "A alteração substitui completamente os dados anteriores" (Observações)
    # side effects do payload (atualizar cliente, criar marcador) presumivelmente herdados do incluir — NÃO documentado nesta página → lacuna, não suposição
risk: write
idempotent: true
  provenance: inferred
  evidence: "full replace documentado (\"substitui completamente os dados anteriores\") → re-envio do mesmo payload converge para o mesmo estado; sem confirmação dinâmica"
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=?", condition: "pedido fora de \"aberto\"/\"aprovado\"", action: "não alterar; obter situação atual via tiny.v2.pedidos.obter antes", evidence: "\"Apenas pedidos com situação \"aberto\" ou \"aprovado\" podem ser alterados\" (Observações) — código de erro não documentado → lacuna"}
  - {status: "codigo_erro=32 (presumido)", condition: "pedido não localizado", action: "—", evidence: "NÃO documentado nesta página → lacuna (não assumir o código do obter)"}
constraints:
  - {type: Requires, fields: [id, pedido], evidence: "ambos obrigatórios na tabela de Parâmetros"}
examples:
  - "Exemplo de chamada curl + Retorno OK (reais da fonte)"
```

## Lacunas locais

- [ ] Códigos de erro específicos (situação inválida, pedido inexistente, validação do payload) não documentados — página sem seção de exemplos de erro.
- [ ] Se aceita JSON além de XML (incluir aceita ambos; aqui só `xml` declarado) → `divergencia-intra-fonte`.
- [ ] Se os side effects do incluir (atualizar_cliente, criação de marcador) também ocorrem no alterar.
- [ ] Grafia das situações: "aberto"/"aprovado" (aqui) vs "Em aberto"/"Aprovado" (obter) → consolidada na lacuna de vocab de situacao.
- [ ] Retorno documenta só o caso OK mínimo; shape de erro por registro não documentado.
