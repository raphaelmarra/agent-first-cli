# Modelo — tiny.v2.listas-precos.pesquisar

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/pesquisar-listas-precos.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.listas-precos.pesquisar
method: POST
path: https://api.tiny.com.br/api2/listas.precos.pesquisa.php
domain: listas-precos
source:
  kind: scrape
  ref: tests/tiny/fontes/pesquisar-listas-precos.md
summary: "Consulta listas de preços cadastradas (id, descrição, acréscimo/desconto %)"
produces: [lista_preco.id, lista_preco.descricao, lista_preco.acrescimo_desconto]
consumes: []
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.listas-precos.pesquisar → tiny.v2.pedidos.incluir | produces | `registro.id` → `id_lista_preco` | 0.7 | naming-heuristic: "id_lista_preco — Identificador da lista de preços" (incluir-pedido.md) |
| tiny.v2.listas-precos.pesquisar → tiny.v2.produtos.pesquisar | produces | `registro.id` → `idListaPreco` | 0.7 | naming-heuristic: "idListaPreco — Número de identificação da lista de preço (preços calculados conforme lista informada)" (pesquisar-produtos.md) |
| tiny.v2.contatos.pesquisar/obter → tiny.v2.listas-precos.pesquisar | sequence | `contato.id_lista_preco` → `registro.id` | 0.7 | naming-heuristic: contato carrega "Identificação da lista de preço" — resolve descrição da lista do cliente |

## Metadados por campo (request) — documented

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none |
| pesquisa | string | **não** | free | informable | match-evidence | "Descrição ou parte da descrição" — único pesquisar do escopo sem critério obrigatório |
| pagina | int | não | default 1, 100/página | informable | none |

## Metadados por campo (response) — documented

`retorno.{status_processamento,status,codigo_erro,pagina,numero_paginas}`; `registros[].registro.{id, descricao(30), acrescimo_desconto(decimal %)}` — requestable. Nota: "Campo `acrescimo_desconto` utiliza \".\" (ponto) como separador decimal."

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Descobrir o id de uma lista de preços antes de criar pedido ou consultar preços de produto por lista."
  when_not_to_use: "Para preços efetivos por produto — usar tiny.v2.produtos.pesquisar com idListaPreco."
  side_effects: []
risk: read
idempotent: true   # inferred: consulta
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=2", condition: "token invalido", action: "corrigir token", evidence: "Exemplos de retorno > Erro"}
  - {status: "codigo_erro=20 (presumido)", condition: "consulta sem registros", action: "—", evidence: "NÃO documentado nesta página → lacuna (não assumir o código dos irmãos)"}
constraints: []   # sem inter-parâmetro documentada
examples:
  - "PHP; Sucesso com 2 listas; Erro token (reais da fonte)"
```

## Lacunas locais

- [ ] Erro de "consulta sem registros" não exemplificado (código presumível mas não documentado).
- [ ] Se `acrescimo_desconto` negativo = desconto (exemplos mostram -5, -10) — semântica do sinal não explicada em prosa.
