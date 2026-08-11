# Modelo — tiny.v2.tabelas.pedido

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/tabelas-pedido.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.tabelas.pedido
method: POST
path: https://api.tiny.com.br/api2/tabelas.pedido.php
domain: tabelas
source:
  kind: scrape
  ref: tests/tiny/fontes/tabelas-pedido.md
summary: "Retorna tabelas auxiliares de pedidos (situações, formas de pagamento, formas de frete, tipos de desconto)"
produces: [pedido.situacao (vocab), forma_pagamento (vocab), forma_frete (vocab), tipo_desconto (vocab)]
consumes: []
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.tabelas.pedido → tiny.v2.pedidos.incluir | produces | vocab `situacao` | 0.5 | doc-note: "situacao — Situação conforme tabela de pedidos" (incluir-pedido.md) + "Retorna tabelas auxiliares como: Situações de pedido..." (esta página, Descrição) |
| tiny.v2.tabelas.pedido → tiny.v2.pedidos.obter | produces | vocab `situacao` | 0.5 | doc-note: "pedido.situacao — Conforme tabela Situações dos Pedidos" (obter-pedido.md) |
| tiny.v2.tabelas.pedido → tiny.v2.pedidos.pesquisar | produces | vocab `situacao` (filtro) | 0.5 | doc-note: "situacao — Situação do pedido conforme tabela de situações" (pesquisar-pedidos.md) |
| tiny.v2.tabelas.pedido → tiny.v2.pedidos.incluir | produces | vocab `forma_envio`/`forma_frete` | 0.5 | doc-note: "forma_envio — Forma conforme tabela" (incluir-pedido.md, Transportadora e Frete) |

## Metadados por campo (request) — documented

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none |

## Metadados por campo (response)

**Schema de retorno NÃO documentado** → Patch 5: a página só diz em prosa "Retorna tabelas auxiliares como: Situações de pedido, Formas de pagamento, Formas de frete, Tipos de desconto". Consequências:
- vocab de `situacao` do pedido → lacuna `tabela-indocumentada` (as grafias divergentes nas outras páginas — ver `divergencia-intra-fonte` — seriam resolvidas por esta tabela, mas ela não tem schema);
- vocabs de `forma_envio`/`forma_frete` e `tipo_desconto` → lacuna `tabela-indocumentada`;
- **este endpoint é candidato a validação dinâmica** (chamada real revela shapes e enums).

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Descobrir valores válidos de situacao/forma_envio antes de criar ou filtrar pedidos."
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

- [ ] `tabela-indocumentada`: schema de retorno e enums (situações, formas de pagamento, formas de frete, tipos de desconto) não documentados (candidato a validação dinâmica).
- [ ] Sobreposição com tabelas-formas-pagamento (ambas cobrem formas de pagamento) — redundância/diferença não explicada.
- [ ] Erros não documentados.
