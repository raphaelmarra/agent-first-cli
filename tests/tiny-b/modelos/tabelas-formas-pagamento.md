# Modelo — tiny.v2.tabelas.formas-pagamento

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/tabelas-formas-pagamento.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.tabelas.formas-pagamento
method: POST
path: https://api.tiny.com.br/api2/tabelas.formas.pagamento.php
domain: tabelas
source:
  kind: scrape
  ref: tests/tiny/fontes/tabelas-formas-pagamento.md
summary: "Lista as formas de pagamento disponíveis com seus códigos para uso na API"
produces: [forma_pagamento.codigo, forma_pagamento.descricao]
consumes: []
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.tabelas.formas-pagamento → tiny.v2.pedidos.incluir | produces | `forma_pagamento.codigo` → `forma_pagamento` / `parcela.forma_pagamento` | 0.5 | doc-note: "forma_pagamento — Código conforme tabela de formas" (incluir-pedido.md) + "Cada forma de pagamento inclui seu código para uso na API" (esta página, Descrição) |
| tiny.v2.tabelas.formas-pagamento → tiny.v2.pedidos.obter | produces | `forma_pagamento.codigo` (decodificar retorno) | 0.5 | doc-note: "pedido.forma_pagamento — Código conforme Formas de pagamento" (obter-pedido.md) |

## Metadados por campo (request) — documented

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none |

## Metadados por campo (response)

**Schema de retorno NÃO documentado** → Patch 5: a página só descreve em prosa ("Retorna lista de formas de pagamento como: Dinheiro, Cartão de Crédito, Cartão de Débito, Boleto Bancário, Transferência Bancária, PIX, Depósito, Cheque") e diz que "Cada forma de pagamento inclui seu código para uso na API". A lista é exemplificativa ("como"), não enum fechado. Consequência: o vocab de `forma_pagamento` vira lacuna `tabela-indocumentada`, e **este endpoint é o candidato a validação dinâmica** (uma chamada real revela shape + enum).

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Descobrir os códigos válidos de forma_pagamento antes de montar pedido."
  when_not_to_use: "—"
  side_effects: []
risk: read
idempotent: true   # inferred: consulta
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=?", condition: "qualquer", action: "—", evidence: "página sem exemplos de erro nem de retorno → lacuna"}
constraints: []
examples:
  - "Exemplo de chamada curl (real da fonte); SEM exemplo de retorno na fonte"
```

## Lacunas locais

- [ ] `tabela-indocumentada`: schema de retorno e enum de códigos de forma_pagamento não documentados (candidato a validação dinâmica).
- [ ] Relação código ↔ descrição (ex.: "credito" nos exemplos do incluir ↔ "Cartão de Crédito" aqui) não documentada.
- [ ] Erros não documentados.
