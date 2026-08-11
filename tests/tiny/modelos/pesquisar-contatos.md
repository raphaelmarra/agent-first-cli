# Modelo — pesquisar-contatos

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/pesquisar-contatos.html` + `fontes/pesquisar-contatos.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.contatos.pesquisar
method: POST
path: https://api.tiny.com.br/api2/contatos.pesquisa.php
domain: contatos
source: { kind: scrape, ref: fontes/pesquisar-contatos.md }
summary: "Pesquisa cadastros (clientes, fornecedores, vendedores etc.) por nome/código (parcial), CPF/CNPJ ou vendedor, paginado 100/página."
produces: [contato.id, contato.codigo, contato.cpf_cnpj, contato.id_lista_preco, vendedor.id, vendedor.nome]
consumes: [contato.nome, contato.codigo, contato.cpf_cnpj, vendedor.id, vendedor.nome]
```

## Parâmetros (request)

Proveniência por tabela: documented — tabela Parâmetros + notas (1)(2).

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | envelope |
| pesquisa | string | **sim** | free | informable | match-evidence | "Nome ou código **(ou parte)** do contato" — busca parcial |
| cpf_cnpj | string(18) | não | free (cpf_cnpj) | informable | blocking-key | |
| idVendedor | int(15) | não | free | informable | blocking-key | "Se o vendedor não for localizado, a consulta não retorna registros" (nota 1) |
| nomeVendedor | string | não | free | informable | match-evidence | "desconsiderado se idVendedor for informado" (nota 1) → constraint |
| situacao | string(15) | não | enum: [Ativo, Excluido] | informable | none | "Sem situação especificada, todas as situações são consideradas" (nota 2); vocab diverge de obter/incluir → L-CON-4 |
| pagina | int | não | free | data | none | "padrão: 1, 100 registros por página" |
| dataCriacao | string(19) | não | free (dd/mm/aaaa hh:mm:ss) | informable | none | |
| dataMinimaAtualizacao | string(19) | não | free (dd/mm/aaaa hh:mm:ss) | informable | none | polling incremental |

## Campos (response)

Proveniência por tabela: documented — tabela Retorno + notas (3)(4). Todos slot `requestable`.

- Raiz: status_processamento, status (enum [OK, Erro]), codigo_erro/erros[] (condicional), **pagina**, **numero_paginas**.
- `contatos[].contato.`: **id** (int → chave para obter-contato), codigo, nome, fantasia, tipo_pessoa (enum [F,J,E]), cpf_cnpj, endereco..uf (8 campos), email, fone, **id_lista_preco** (int), id_vendedor (int 15), nome_vendedor, situacao ("Ativo"/"Excluido" — formato texto, diverge de obter → L-CON-4), data_criacao.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Resolver identidade de contato (achar o id) por nome/código parcial, CPF/CNPJ ou vendedor — passo de entity resolution antes de criar pedido ou obter contato."
  when_not_to_use: "Ler cadastro completo (usar contato.obter.php); listar sem critério (parâmetro pesquisa é obrigatório)."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred: leitura paginada, sem side effects documentados
auth: "token estático form-encoded" — documented
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplo de retorno > Erro - Token inválido)'
  - status: "codigo_erro = 20 (status_processamento 2)"
    condition: "consulta sem resultados — **zero resultados é ERRO, não lista vazia**"
    action: "afrouxar filtro (busca parcial já é default em `pesquisa`); não tratar como falha de infra"
    evidence: '"A Consulta não retornou registros" (Exemplo de retorno > Erro - Nenhum resultado)'
constraints:
  - type: Requires
    fields: [pesquisa]
    evidence: 'ocorrência "obrigatório" (tabela Parâmetros)'
  - type: relational
    fields: [idVendedor, nomeVendedor]
    evidence: '"O parâmetro nomeVendedor é desconsiderado se idVendedor for informado." (nota 1)'
examples:
  - ref: "Exemplo de chamada (curl + PHP); retorno Sucesso (2 contatos) + 2 erros" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.contatos.pesquisar | tiny.v2.contatos.obter | produces | contato.id | 0.85 | schema-match | `contato.id` int → parâmetro `id` int; reforçado por doc-note em obter: "O ID do contato pode ser obtido através do endpoint de pesquisa de contatos" |
| tiny.v2.contatos.pesquisar | tiny.v2.pedidos.incluir | produces | contato.codigo / contato.cpf_cnpj | 0.7 | naming-heuristic | `cliente.codigo`, `cliente.cpf_cnpj` no payload de inclusão de pedido |
| tiny.v2.contatos.pesquisar | tiny.v2.listas-precos.pesquisar | consumes/produces | lista_preco.id | 0.7 | naming-heuristic | `contato.id_lista_preco` |
| tiny.v2.vendedores.pesquisar | tiny.v2.contatos.pesquisar | produces | vendedor.id / vendedor.nome | 0.7 | naming-heuristic | `idVendedor`, `nomeVendedor` |
| tiny.v2.tabelas.lista-municipios (stub, external: true) | tiny.v2.contatos.pesquisar | produces (vocab) | cidade | 0.5 | doc-note | link literal na fonte: "Consulte a [tabela de cidades](/api-v2/tabelas/lista-municipios)" (Observações) — evidência de existência do nó |
| tiny.v2.tabelas.codigos-erros (stub, external: true) | tiny.v2.contatos.pesquisar | produces (vocab) | codigo_erro | 0.5 | doc-note | link literal: "[tabela de códigos de erro](/api-v2/tabelas/codigos-erros)" |

## Lacunas

- **L-PSC-1** — se `cpf_cnpj` pode ser usado sozinho (sem `pesquisa`, que é obrigatório) não declarado.
- **L-PSC-2** — `dataCriacao`: match exato ou a partir de? Semântica do filtro não dita.
- **L-PSC-3** — comportamento de busca parcial em `pesquisa`: escopo (nome+código), case, acentos — só "ou parte" é dito.

## QA (v3.2)

- Endpoint de leitura — metadados preenchidos; erros documentados com âncora.
- Estabilidade de prosa: notas (1)(2) re-extraídas 3× — estáveis.
- Auditoria adversarial: **pendente externa**.
