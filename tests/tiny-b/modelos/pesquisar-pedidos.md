# Modelo — tiny.v2.pedidos.pesquisar

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/pesquisar-pedidos.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.pesquisar
method: POST
path: https://api.tiny.com.br/api2/pedidos.pesquisa.php
domain: pedidos
source:
  kind: scrape
  ref: tests/tiny/fontes/pesquisar-pedidos.md
summary: "Consulta pedidos de venda por critérios (número, cliente, datas, situação, vendedor, marcador)"
produces: [pedido.id, pedido.numero, pedido.numero_ecommerce, pedido.situacao, pedido.valor, pedido.id_vendedor, pagina, numero_paginas]
consumes: [vendedor.id, vendedor.nome, contato.nome, contato.codigo, contato.cpf_cnpj, pedido.situacao, marcador.descricao]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.pedidos.pesquisar → tiny.v2.pedidos.obter | produces | `pedidos[].pedido.id` → param `id` | 0.85 | schema-match (nome+tipo): "ID do pedido no Olist ERP" (Retorno) ↔ "id — ID do pedido no Olist ERP" (obter-pedido.md) |
| tiny.v2.pedidos.pesquisar → tiny.v2.pedidos.alterar | produces | `pedido.id` → param `id` | 0.85 | schema-match: "id — ID do pedido a ser alterado" (alterar-pedido.md) |
| tiny.v2.pedidos.pesquisar → tiny.v2.pedidos.lancar-estoque | produces | `pedido.id` → param `id` | 0.85 | schema-match: "id — ID do pedido" (lancar-estoque.md) |
| tiny.v2.pedidos.pesquisar → tiny.v2.pedidos.lancar-contas | produces | `pedido.id` → param `id` | 0.85 | schema-match: "id — ID do pedido" (lancar-contas.md) |
| tiny.v2.vendedores.pesquisar → tiny.v2.pedidos.pesquisar | consumes | `vendedor.id/nome` → `idVendedor/nomeVendedor` | 0.7 | naming-heuristic: "idVendedor — Número de identificação do vendedor" / "nomeVendedor — Nome do vendedor no Olist" |
| tiny.v2.tabelas.pedido → tiny.v2.pedidos.pesquisar | consumes | `situacao` (vocab) | 0.5 | doc-note: "situacao — Situação do pedido conforme tabela de situações" (Parâmetros) |

## Metadados por campo (request) — documented, seção Parâmetros

| campo | type | required | vocab | slot | match_role | default_source |
|---|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none | — |
| numero | string | não (grupo AtLeastOne) | free | informable | blocking-key | — |
| cliente | string | não (grupo) | free | informable | match-evidence | "(busca parcial)" — nome ou código |
| cpf_cnpj | string | não (grupo) | free (cpf_cnpj) | informable | blocking-key | — |
| dataInicial / dataFinal | string | não (grupo) | free (dd/mm/yyyy) | informable | none | — |
| dataAtualizacao | string | não (grupo) | free (dd/mm/yyyy hh:mm:ss) | informable | none | — |
| situacao | string | não (grupo) | enum indocumentado → `tabela-indocumentada` | informable | blocking-key | tiny.v2.tabelas.pedido |
| numeroEcommerce | string | não (grupo) | free | informable | blocking-key | — |
| idVendedor | string | não (grupo) | free | informable | blocking-key | tiny.v2.vendedores.pesquisar |
| nomeVendedor | string | não (grupo) | free | informable | match-evidence | tiny.v2.vendedores.pesquisar |
| marcador | string | não (grupo) | free | informable | match-evidence | — |
| dataInicialOcorrencia / dataFinalOcorrencia / situacaoOcorrencia | string | não (grupo) | free | informable | none | vocab de situacaoOcorrencia não documentado → lacuna |
| pagina | int | não | free (default 1; 100 reg/página) | informable | none | — |
| sort | string | não | enum: [ASC, DESC] | informable | none | — |

## Metadados por campo (response) — documented, seção Retorno

`retorno.{status_processamento,status,pagina,numero_paginas}`; `pedidos[].pedido.{id, numero, numero_ecommerce, data_pedido, data_prevista, nome, valor, id_vendedor, nome_vendedor, situacao, codigo_rastreamento}` — todos requestable; `pedido.id` é a blocking-key de saída para os demais endpoints de pedido. **Anomalia documentada**: `nome_vendedor` tipado `int` na tabela com exemplo `"Vendedor Teste"` (string) → lacuna `divergencia-intra-fonte` (tipo vs exemplo na mesma página).

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Resolver pedido a partir de critérios de negócio (número, cliente, CPF/CNPJ, e-commerce) para obter o id interno."
  when_not_to_use: "Já tendo o id — chamar tiny.v2.pedidos.obter direto (pesquisa retorna visão resumida, não o pedido completo)."
  side_effects: []
risk: read
idempotent: true   # inferred: consulta sem escrita documentada
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=?", condition: "nenhum parâmetro de pesquisa informado", action: "informar ≥1 critério", evidence: "\"(1) Ao menos um parâmetro de pesquisa deve ser informado.\" (nota de rodapé dos Parâmetros) — código/status do erro não documentado → lacuna"}
constraints:
  - {type: AtLeastOne, fields: [numero, cliente, cpf_cnpj, dataInicial, dataFinal, dataAtualizacao, situacao, numeroEcommerce, idVendedor, nomeVendedor, marcador, dataInicialOcorrencia, dataFinalOcorrencia, situacaoOcorrencia], evidence: "\"(1) Ao menos um parâmetro de pesquisa deve ser informado.\" — Patch 3: AtLeastOne em vez de relational"}
examples:
  - "curl com dataInicial/dataFinal; retorno Sucesso (reais da fonte)"
```

## Lacunas locais

- [ ] Exemplo de retorno mostra `situacao: "Atendido"` — valor fora da lista de 8 situações das Notas do obter-pedido → `divergencia-intra-fonte` (vocab situacao).
- [ ] Tipo `int` de `nome_vendedor` no retorno contradiz o exemplo → `divergencia-intra-fonte` intra-página.
- [ ] Erro de "consulta sem registros" não exemplificado nesta página (existe análogo cod. 20 em contatos/produtos — não assumir; registrar).
- [ ] Código/status do erro quando nenhum critério é informado.
- [ ] Vocab de `situacaoOcorrencia` e semântica de "ocorrência" não documentados.
