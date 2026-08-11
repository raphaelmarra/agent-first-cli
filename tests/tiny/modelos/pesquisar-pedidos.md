# Modelo — pesquisar-pedidos

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/pesquisar-pedidos.html` + `fontes/pesquisar-pedidos.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.pesquisar
method: POST
path: https://api.tiny.com.br/api2/pedidos.pesquisa.php
domain: pedidos
source: { kind: scrape, ref: fontes/pesquisar-pedidos.md }
summary: "Pesquisa pedidos de venda por filtros (cliente, período, situação, vendedor, marcador) com paginação de 100/página."
produces: [pedido.id, pedido.numero, pedido.numero_ecommerce, pedido.situacao, pedido.codigo_rastreamento, vendedor.id]
consumes: [pedido.numero, contato.nome, contato.codigo, contato.cpf_cnpj, pedido.numero_ecommerce, vendedor.id, vendedor.nome, marcador.descricao]
```

## Parâmetros (request)

Proveniência por tabela: documented — tabela Parâmetros. `slot`/`match_role` inferred por naming + descrição.

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | envelope |
| numero | string | (1) | free | informable | blocking-key | "Número do pedido no Olist" |
| cliente | string | (1) | free | informable | match-evidence | "Nome ou código do cliente **(busca parcial)**" |
| cpf_cnpj | string | (1) | free (cpf_cnpj) | informable | blocking-key | |
| dataInicial / dataFinal | string | (1) | free (dd/mm/yyyy) | informable | none | "Data … de cadastro" |
| dataAtualizacao | string | (1) | free (dd/mm/yyyy hh:mm:ss) | informable | none | polling incremental |
| situacao | string | (1) | enum externo: tabela de situações | informable | none | "conforme tabela de situações" → aresta tabelas-pedido |
| numeroEcommerce | string | (1) | free | informable | blocking-key | |
| idVendedor | string | (1) | free | informable | blocking-key | → aresta vendedores (tipo declarado string, response `id_vendedor` int → L-PSP-1) |
| nomeVendedor | string | (1) | free | informable | match-evidence | |
| marcador | string | (1) | free | informable | match-evidence | "Descrição do marcador" |
| dataInicialOcorrencia / dataFinalOcorrencia | string | (1) | free (data) | informable | none | filtro por ocorrências do pedido (sem endpoint de ocorrências no escopo) |
| situacaoOcorrencia | string | (1) | free | informable | unknown | vocab não referenciado → L-PSP-2 |
| pagina | int | não | free | data | none | "padrão: 1; 100 registros/página" |
| sort | string | não | enum: [ASC, DESC] | data | none | campo de ordenação não documentado → L-PSP-3 |

## Campos (response)

Proveniência por tabela: documented — tabela Retorno. Todos slot `requestable`.

- Raiz: status_processamento, status (enum [OK, Erro]), **pagina** (int), **numero_paginas** (int) — contrato de paginação completo.
- `retorno.pedidos[].pedido.`: **id** (int, "ID do pedido no Olist ERP" → chave para obter/alterar/lançamentos), numero (int), numero_ecommerce (string 50), data_pedido, data_prevista (date 10), nome (string 50, nome do cliente), valor (decimal, total), id_vendedor (int), nome_vendedor (**declarado int** na fonte — incoerência → L-PSP-1), situacao (string 15), codigo_rastreamento (string 25).
- **Sem bloco `erros[]` documentado** na tabela de retorno → L-PSP-4.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Resolver identidade de pedidos (achar o id) a partir de dados de negócio; listar pedidos por período/situação; polling por dataAtualizacao."
  when_not_to_use: "Ler todos os dados de um pedido já identificado (usar pedido.obter.php — a pesquisa retorna subconjunto)."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred: leitura paginada sem side effects documentados
auth: "token estático form-encoded" — documented
errors:
  - status: "(sem exemplos de erro na fonte)"
    condition: "nenhum filtro informado (viola a constraint (1))"
    action: "sempre enviar ≥1 parâmetro de pesquisa"
    evidence: '"(1) Ao menos um parâmetro de pesquisa deve ser informado." (nota sob a tabela Parâmetros)'
    provenance_condition: inferred   # a condição de erro existe; o formato do erro não está documentado → L-PSP-4
constraints:
  - type: relational   # "at least one of" — taxonomia IDL não tem AtLeastOne; registrado como relational
    fields: [numero, cliente, cpf_cnpj, dataInicial, dataFinal, dataAtualizacao, situacao, numeroEcommerce, idVendedor, nomeVendedor, marcador, dataInicialOcorrencia, dataFinalOcorrencia, situacaoOcorrencia]
    evidence: '"(1) Ao menos um parâmetro de pesquisa deve ser informado."'
  - type: relational
    fields: [dataInicial, dataFinal]
    evidence: 'par conceitual de intervalo ("Data inicial/final de cadastro") — obrigatoriedade em conjunto não declarada → ver L-PSP-5'
examples:
  - ref: "Exemplo de chamada (curl com dataInicial/dataFinal); Exemplo de retorno Sucesso" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.pedidos.pesquisar | tiny.v2.pedidos.obter | produces | pedido.id | 0.85 | schema-match | `pedidos[].pedido.id` int → parâmetro `id` int de obter |
| tiny.v2.pedidos.pesquisar | tiny.v2.pedidos.alterar | produces | pedido.id | 0.85 | schema-match | idem → `id` de alterar |
| tiny.v2.pedidos.pesquisar | tiny.v2.pedidos.lancar-estoque | produces | pedido.id | 0.85 | schema-match | idem |
| tiny.v2.pedidos.pesquisar | tiny.v2.pedidos.lancar-contas | produces | pedido.id | 0.85 | schema-match | idem |
| tiny.v2.vendedores.pesquisar | tiny.v2.pedidos.pesquisar | produces | vendedor.id / vendedor.nome | 0.7 | naming-heuristic | `idVendedor`, `nomeVendedor` |
| tiny.v2.tabelas.pedido | tiny.v2.pedidos.pesquisar | produces (vocab) | situacao | 0.5 | doc-note | '"conforme tabela de situações" (Parâmetros)' |

## Lacunas

- **L-PSP-1** — incoerências de tipo da fonte: `nome_vendedor` declarado int no retorno; `idVendedor` string no request vs `id_vendedor` int no response.
- **L-PSP-2** — vocab de `situacaoOcorrencia` não referenciado; não há endpoint de ocorrências no escopo.
- **L-PSP-3** — campo sobre o qual `sort` ordena não documentado.
- **L-PSP-4** — nenhum exemplo de erro documentado (formato de erro da pesquisa, erro de "nenhum parâmetro").
- **L-PSP-5** — se `dataInicial`/`dataFinal` exigem-se mutuamente (intervalo) não declarado.
- **L-PSP-6** — exemplo de sucesso mostra `situacao: "Atendido"`, valor ausente do enum documentado na página obter-pedido ("Em aberto, Aprovado, …") — vocabulário real de situações diverge entre páginas (ver tabelas-pedido).

## QA (v3.2)

- Endpoint de leitura — `risk`/`semantics`/`errors`/`constraints` preenchidos (ou lacuna registrada).
- Estabilidade de prosa: constraint (1) re-extraída 3× — estável.
- Auditoria adversarial: **pendente externa**.
