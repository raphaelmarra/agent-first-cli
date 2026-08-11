# Modelo — tiny.v2.produtos.obter-estoque

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/obter-estoque.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.produtos.obter-estoque
method: POST
path: https://api.tiny.com.br/api2/produto.obter.estoque.php
domain: produtos
source:
  kind: scrape
  ref: tests/tiny/fontes/obter-estoque.md
summary: "Consulta o saldo em estoque de um produto (total e por depósito)"
produces: [produto.id, produto.saldo, produto.saldoReservado, produto.depositos[]]
consumes: [produto.id]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.produtos.pesquisar → tiny.v2.produtos.obter-estoque | consumes | `produto.id` → param `id` | 0.85 | schema-match: "id — Número de identificação do produto na Olist" (Parâmetros) |
| tiny.v2.produtos.obter-estoque → tiny.v2.pedidos.incluir | sequence | `produto.saldo` (pré-checagem) | 0.5 | doc-note cruzada: incluir-pedido retorna erro "\"Produto PROD-001 sem estoque disponível\"" (incluir-pedido.md, Erro - Produto sem estoque) → checar saldo antes de incluir |
| tiny.v2.pedidos.lancar-estoque → tiny.v2.produtos.obter-estoque | writes | `produto.saldo` | 0.5 | doc-note: "baixa automática no estoque dos produtos contidos no pedido" (lancar-estoque.md, Descrição) |

## Metadados por campo

### Request — documented

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none |
| id | int | sim | free | informable | blocking-key |

### Response — documented

`produto.{id, nome(120), codigo(30), unidade(3), saldo, saldoReservado}`; `depositos[].deposito.{nome(120), desconsiderar [S,N], saldo, empresa(120)}` — requestable.
Notas de prosa (documented):
- "Campo `saldoReservado` retornado apenas se conta possui extensão \"Reserva de Estoques\" habilitada."
- "Campo `desconsiderar` indica se o saldo do depósito é considerado no total em estoque do produto."
- "Com extensão MultiEmpresas, configure \"Considerar estoque para API\" nas configurações da empresa."

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Pré-checagem de disponibilidade antes de incluir pedido; conferir efeito do lançar-estoque."
  when_not_to_use: "Para cadastro/preço do produto — tiny.v2.produtos.obter."
  side_effects: []
risk: read
idempotent: true   # inferred: consulta
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=2", condition: "token invalido", action: "corrigir token", evidence: "Erro - Token inválido"}
  - {status: "codigo_erro=32", condition: "\"Produto não localizado\"", action: "resolver id via tiny.v2.produtos.pesquisar", evidence: "Erro - Produto não localizado"}
constraints: []   # 1 param de negócio
examples:
  - "PHP; Sucesso - Produto com estoque (3 depósitos); Erros (reais da fonte)"
```

## Lacunas locais

- [ ] `saldo`/`saldoReservado` declarados com "Tamanho 3" — sentido do 3 em decimal não documentado.
- [ ] Semântica de depósito com saldo 0 vs ausente não documentada.
- [ ] Disponibilidade real para venda = saldo − saldoReservado? Regra não documentada.
