# Modelo — tiny.v2.pedidos.lancar-estoque

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/lancar-estoque.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.lancar-estoque
method: POST
path: https://api.tiny.com.br/api2/pedido.lancar.estoque.php
domain: pedidos
source:
  kind: scrape
  ref: tests/tiny/fontes/lancar-estoque.md
summary: "Dá baixa no estoque dos produtos contidos no pedido"
produces: [retorno.status]
consumes: [pedido.id, deposito.id]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.pedidos.obter → tiny.v2.pedidos.lancar-estoque | consumes | `pedido.id` → param `id` | 0.85 | schema-match: "id — ID do pedido" (Parâmetros) |
| tiny.v2.pedidos.pesquisar → tiny.v2.pedidos.lancar-estoque | consumes | `pedido.id` | 0.85 | schema-match (idem) |
| tiny.v2.pedidos.lancar-estoque → tiny.v2.produtos.obter-estoque | writes | `produto.saldo` | 0.5 | doc-note: "Este serviço realiza a baixa automática no estoque dos produtos contidos no pedido." (Descrição) — o saldo lido em obter-estoque é o que muda |
| tiny.v2.pedidos.lancar-estoque → tiny.v2.pedidos.estornar-estoque (stub external) | sequence | `pedido.id` | 0.7 | naming-heuristic; existência: nav-v2.txt `/api-v2/pedidos/estornar-estoque` (stub `external: true`, existência apenas) |

> Nota de grafo: `id_deposito` sugere um endpoint de depósitos, mas a nav v2 congelada não lista nenhum — sem evidência de existência do nó, a aresta externa não é criada (regra v3.2); registrado como lacuna.

## Metadados por campo (request) — documented, seção Parâmetros

| campo | type | required | vocab | slot | match_role | default_source |
|---|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none | — |
| id | int | sim | free | informable | blocking-key | tiny.v2.pedidos.pesquisar/obter |
| id_deposito | int | não | free | informable | blocking-key | default documentado: "padrão: principal" — origem do id não documentada → lacuna |

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Após aprovar/faturar o pedido, para baixar o estoque dos itens."
  when_not_to_use: "Para baixa manual avulsa de estoque (endpoint fora de escopo: /api-v2/produtos/atualizar-estoque); para desfazer, estorno (fora de escopo)."
  side_effects:
    - "Baixa automática no estoque dos produtos do pedido" — documented, "Este serviço realiza a baixa automática no estoque dos produtos contidos no pedido." (Descrição)
  # pré-condição de situação do pedido NÃO documentada → lacuna
risk: write
idempotent: unknown   # doc não diz se segundo lançamento duplica baixa ou é bloqueado → lacuna
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=?", condition: "qualquer", action: "—", evidence: "página sem exemplos de erro → lacuna (checklist: errors como lacuna registrada)"}
constraints:
  - {type: Requires, fields: [id], evidence: "tabela de Parâmetros"}
examples:
  - "Exemplo de chamada curl + Retorno OK mínimo (reais da fonte)"
```

## Lacunas locais

- [ ] Idempotência: re-lançar estoque do mesmo pedido duplica baixa, retorna erro ou é ignorado?
- [ ] Pré-condição de situação do pedido para lançar estoque.
- [ ] Códigos de erro (sem exemplos de erro na página).
- [ ] Origem/endpoint para descobrir `id_deposito` (nav v2 sem endpoint de depósitos).
- [ ] Shape do retorno em erro e se há retorno por item.
