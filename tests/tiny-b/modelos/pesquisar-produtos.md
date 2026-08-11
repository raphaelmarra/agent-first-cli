# Modelo — tiny.v2.produtos.pesquisar

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/pesquisar-produtos.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.produtos.pesquisar
method: POST
path: https://api.tiny.com.br/api2/produtos.pesquisa.php
domain: produtos
source:
  kind: scrape
  ref: tests/tiny/fontes/pesquisar-produtos.md
summary: "Consulta produtos por nome/código (parcial), GTIN, tag ou lista de preço"
produces: [produto.id, produto.codigo, produto.nome, produto.preco, produto.preco_promocional, produto.unidade, produto.gtin, produto.tipoVariacao, produto.situacao]
consumes: [tag.id, lista_preco.id]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.produtos.pesquisar → tiny.v2.produtos.obter | produces | `produtos[].produto.id` → param `id` | 0.85 | schema-match: "Número de identificação do produto" (Retorno) ↔ "id — Número de identificação do produto na Olist" (obter-produto.md) |
| tiny.v2.produtos.pesquisar → tiny.v2.produtos.obter-estoque | produces | `produto.id` → param `id` | 0.85 | schema-match: "id — Número de identificação do produto na Olist" (obter-estoque.md) |
| tiny.v2.produtos.pesquisar → tiny.v2.pedidos.incluir | produces | `produto.codigo/id` → `item.codigo/id_produto` | 0.7 | naming-heuristic + doc-note do incluir-pedido: "Campos de código buscam registros existentes" (Notas) |
| tiny.v2.listas-precos.pesquisar → tiny.v2.produtos.pesquisar | consumes | `registro.id` → `idListaPreco` | 0.7 | naming-heuristic: "idListaPreco — Número de identificação da lista de preço" |
| tiny.v2.tags.pesquisar (stub external) → tiny.v2.produtos.pesquisar | consumes | `idTag` | 0.7 | naming-heuristic: "idTag — Número de identificação da tag na Olist"; existência: nav-v2.txt `/api-v2/tags/pesquisar-tags` |

## Metadados por campo (request) — documented, seção Parâmetros

| campo | type | required | vocab | slot | match_role | default_source |
|---|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none | — |
| pesquisa | string | **sim** | free | informable | match-evidence | "Nome ou código (ou parte)" |
| idTag | int | não | free | informable | blocking-key | tiny.v2.tags.pesquisar (externo) |
| idListaPreco | int | não | free | informable | blocking-key | tiny.v2.listas-precos.pesquisar — "preços calculados conforme lista informada" |
| pagina | int | não | default 1, 100/página | informable | none | — |
| gtin | string | não | free (GTIN/EAN) | informable | blocking-key | — |
| situacao | string | não | enum: [A, I, E]; **default "Ativo e Inativo"** | informable | blocking-key | — |
| dataCriacao | string | não | free (dd/mm/aaaa hh:mm:ss) | informable | none | — |

## Metadados por campo (response) — documented, seção Retorno

`produtos[].produto.{id, nome(120), codigo(30), preco, preco_promocional, preco_custo, preco_custo_medio, unidade(3), gtin(14), tipoVariacao [N,P,V], localizacao, situacao [A,I,E], data_criacao}` — requestable; `produto.id` blocking-key de saída. Nota de prosa: "Campos com valores decimais utilizam \".\" (ponto) como separador" (documented).

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Resolver produto (id/código) para item de pedido; obter preço conforme lista de preço."
  when_not_to_use: "Já tendo o id e precisando do cadastro completo — tiny.v2.produtos.obter; para saldo — tiny.v2.produtos.obter-estoque."
  side_effects: []
risk: read
idempotent: true   # inferred: consulta
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=2", condition: "token invalido", action: "corrigir token", evidence: "Erro - Token inválido"}
  - {status: "codigo_erro=20", condition: "\"A Consulta não retornou registros\"", action: "afrouxar critério; tentar gtin", evidence: "Erro - Consulta sem registros"}
constraints: []   # pesquisa obrigatória; demais filtros independentes — nenhuma inter-parâmetro documentada
examples:
  - "curl; Sucesso com 2 produtos; Erros (reais da fonte)"
```

## Lacunas locais

- [ ] `situacao` filtro [A,I,E] com default "Ativo e Inativo" vs obter-produto que documenta só ["A","I"] → `divergencia-intra-fonte` (largura de vocab entre irmãos).
- [ ] Interação entre `pesquisa` e filtros (AND?) não documentada.
