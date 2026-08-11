# Modelo — tiny.v2.pedidos.lancar-contas

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/lancar-contas.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.lancar-contas
method: POST
path: https://api.tiny.com.br/api2/pedido.lancar.contas.php
domain: pedidos
source:
  kind: scrape
  ref: tests/tiny/fontes/lancar-contas.md
summary: "Gera contas a receber a partir das parcelas do pedido"
produces: [conta_receber.id, conta_receber.numero_doc]
consumes: [pedido.id]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.pedidos.obter → tiny.v2.pedidos.lancar-contas | consumes | `pedido.id` → param `id` | 0.85 | schema-match: "id — ID do pedido" (Parâmetros) |
| tiny.v2.pedidos.pesquisar → tiny.v2.pedidos.lancar-contas | consumes | `pedido.id` | 0.85 | schema-match (idem) |
| tiny.v2.pedidos.lancar-contas → tiny.v2.contas-receber.incluir (stub external) | writes | conta a receber | 0.5 | doc-note: "Este serviço gera automaticamente contas a receber baseadas nas parcelas configuradas no pedido." (Descrição); existência do nó: nav-v2.txt `/api-v2/contas-receber/incluir-conta-receber` |
| tiny.v2.pedidos.lancar-contas → tiny.v2.pedidos.estornar-contas (stub external) | sequence | `pedido.id` | 0.7 | naming-heuristic; existência: nav-v2.txt `/api-v2/pedidos/estornar-contas` |
| tiny.v2.pedidos.incluir → tiny.v2.pedidos.lancar-contas | consumes | `parcelas[]` (configuradas no pedido) | 0.5 | doc-note: "baseadas nas parcelas configuradas no pedido" (Descrição) — as parcelas escritas no incluir/alterar alimentam este endpoint |

## Metadados por campo (request) — documented, seção Parâmetros

| campo | type | required | vocab | slot | match_role | default_source |
|---|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none | — |
| id | int | sim | free | informable | blocking-key | tiny.v2.pedidos.pesquisar/obter |

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Gerar os títulos a receber no financeiro depois que o pedido tem parcelas definidas."
  when_not_to_use: "Pedido sem parcelas configuradas — o efeito não é documentado; para estorno há endpoint próprio fora de escopo."
  side_effects:
    - "Cria contas a receber automaticamente a partir das parcelas do pedido" — documented, "gera automaticamente contas a receber baseadas nas parcelas configuradas no pedido" (Descrição)
risk: write
idempotent: unknown   # re-lançar duplica contas? doc não diz → lacuna
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=?", condition: "qualquer", action: "—", evidence: "página sem exemplos de erro → lacuna (checklist: errors como lacuna)"}
constraints:
  - {type: Requires, fields: [id], evidence: "tabela de Parâmetros"}
examples:
  - "Exemplo de chamada curl + Retorno OK com registros[].registro.{id, numero_doc} (reais da fonte)"
```

## Lacunas locais

- [ ] Idempotência: re-lançar contas do mesmo pedido duplica títulos?
- [ ] Pré-condição de situação do pedido e comportamento sem parcelas.
- [ ] Códigos de erro (página sem exemplos de erro).
- [ ] Significado exato de `numero_doc` ("12345/01") — documento/parcela? Não descrito.
