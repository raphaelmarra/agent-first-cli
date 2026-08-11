# Modelo — pesquisar-produtos

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/pesquisar-produtos.html` + `fontes/pesquisar-produtos.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.produtos.pesquisar
method: POST
path: https://api.tiny.com.br/api2/produtos.pesquisa.php
domain: produtos
source: { kind: scrape, ref: fontes/pesquisar-produtos.md }
summary: "Pesquisa produtos por nome/código (parcial), GTIN, tag ou lista de preço (com preços recalculados pela lista), paginado 100/página."
produces: [produto.id, produto.codigo, produto.gtin, produto.preco, produto.preco_promocional]
consumes: [produto.nome, produto.codigo, produto.gtin, tag.id, lista_preco.id]
```

## Parâmetros (request)

Proveniência por tabela: documented — tabela Parâmetros.

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | envelope |
| pesquisa | string | **sim** | free | informable | match-evidence | "Nome ou código **(ou parte)**" — busca parcial |
| idTag | int | não | free | informable | blocking-key | → stub tags (existência: `"/api-v2/tags/pesquisar-tags"` na nav) |
| idListaPreco | int | não | free | informable | blocking-key | **"preços calculados conforme lista informada"** — muda a saída (ver default_source) → aresta listas-precos |
| pagina | int | não | free | data | none | 100 registros/página, padrão 1 |
| gtin | string | não | free (gtin/ean) | informable | blocking-key | |
| situacao | string | não | enum: [A, I, E] | informable | none | "padrão: Ativo e Inativo" |
| dataCriacao | string | não | free (dd/mm/aaaa hh:mm:ss) | informable | none | |

## Campos (response)

Proveniência por tabela: documented — tabela Retorno + nota decimal. Todos slot `requestable`.

- Raiz: status_processamento, status, codigo_erro/erros[] (condicional), pagina, numero_paginas.
- `produtos[].produto.`: **id** (int, obrigatório), nome (string 120, obrigatório), codigo (string 30), **preco** (decimal, obrigatório), **preco_promocional** (obrigatório), preco_custo, preco_custo_medio, unidade (3), gtin (14), **tipoVariacao** (string 1, obrigatório, enum [N, P, V] — "Normal, Pai, Variação"), localizacao, situacao (enum [A, I, E]), data_criacao.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Resolver identidade/preço de produto para itens do pedido; obter preço já calculado numa lista de preço (idListaPreco) — candidato a default de item.valor_unitario."
  when_not_to_use: "Dados completos do produto (usar produto.obter.php); saldo de estoque (produto.obter.estoque.php)."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred
auth: "token estático form-encoded" — documented
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplos de retorno > Erro - Token inválido)'
  - status: "codigo_erro = 20 (status_processamento 2)"
    condition: "consulta sem resultados — zero resultados é ERRO"
    action: "afrouxar filtro; conferir situacao (padrão exclui 'E')"
    evidence: '"A Consulta não retornou registros" (Exemplos de retorno > Erro - Consulta sem registros)'
constraints:
  - type: Requires
    fields: [pesquisa]
    evidence: 'ocorrência "obrigatório" (tabela Parâmetros)'
default_source:
  - field: item.valor_unitario (pedido.incluir)
    from: tiny.v2.produtos.pesquisar
    field_source: preco / preco_promocional (com idListaPreco)
    evidence: '"preços calculados conforme lista informada" (tabela Parâmetros)'
    provenance: inferred   # candidato forte; a doc não afirma que pedido.incluir aplica a lista → ver L-INC-4
examples:
  - ref: "Exemplo de chamada (curl); retorno Sucesso (2 produtos, P e N) + 2 erros" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.produtos.pesquisar | tiny.v2.produtos.obter | produces | produto.id | 0.85 | schema-match | `produto.id` int → parâmetro `id` int |
| tiny.v2.produtos.pesquisar | tiny.v2.produtos.obter-estoque | produces | produto.id | 0.85 | schema-match | idem |
| tiny.v2.produtos.pesquisar | tiny.v2.pedidos.incluir | produces | produto.id / produto.codigo | 0.7 | naming-heuristic | `item.id_produto`, `item.codigo` |
| tiny.v2.listas-precos.pesquisar | tiny.v2.produtos.pesquisar | produces | lista_preco.id | 0.7 | naming-heuristic | parâmetro `idListaPreco` int |
| tiny.v2.tags.pesquisar (stub, external: true) | tiny.v2.produtos.pesquisar | produces | tag.id | 0.7 | naming-heuristic | parâmetro `idTag`; existência: `"/api-v2/tags/pesquisar-tags"` na nav (`fontes/nav-v2.txt`) |

## Lacunas

- **L-PSPR-1** — `pesquisa` casa nome E código com a mesma string? Precedência?
- **L-PSPR-2** — interação `idListaPreco` × `preco_promocional` (promocional também recalculado?).
- **L-PSPR-3** — sem filtro por código exato dedicado (só busca parcial) — risco de falso match em entity resolution.

## QA (v3.2)

- Endpoint de leitura — metadados preenchidos; erros com âncora.
- Estabilidade de prosa: nota "preços calculados conforme lista informada" re-extraída 3× — estável.
- Auditoria adversarial: **pendente externa**.
