# Modelo — tiny.v2.contatos.pesquisar

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/pesquisar-contatos.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.contatos.pesquisar
method: POST
path: https://api.tiny.com.br/api2/contatos.pesquisa.php
domain: contatos
source:
  kind: scrape
  ref: tests/tiny/fontes/pesquisar-contatos.md
summary: "Consulta cadastros de contatos (clientes, fornecedores, vendedores etc.) por nome/código/CPF-CNPJ"
produces: [contato.id, contato.codigo, contato.nome, contato.cpf_cnpj, contato.tipo_pessoa, contato.id_vendedor, contato.id_lista_preco, contato.situacao]
consumes: [vendedor.id, vendedor.nome]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.contatos.pesquisar → tiny.v2.contatos.obter | produces | `contatos[].contato.id` → param `id` | 0.85 | schema-match: "Identificação do contato na Olist" (Retorno) ↔ "id — Número de identificação do contato na Olist" (obter-contato.md) |
| tiny.v2.contatos.pesquisar → tiny.v2.pedidos.incluir | produces | `contato.codigo/nome/cpf_cnpj` → `cliente.*` | 0.7 | naming-heuristic + doc-note do incluir: "Campos de código buscam registros existentes" (incluir-pedido.md, Notas) |
| tiny.v2.vendedores.pesquisar → tiny.v2.contatos.pesquisar | consumes | `vendedor.id/nome` → `idVendedor/nomeVendedor` | 0.7 | naming-heuristic: "idVendedor — Número de identificação do vendedor na Olist" |
| tiny.v2.contatos.pesquisar → tiny.v2.tabelas.lista-municipios (stub external) | consumes | `contato.cidade` | 0.5 | doc-note: "Consulte a tabela de cidades para valores válidos" (Observações); existência: nav-v2.txt `/api-v2/tabelas/lista-municipios` |
| tiny.v2.contatos.pesquisar → tiny.v2.tabelas.codigos-erros (stub external) | consumes | `codigo_erro` | 0.5 | doc-note: "Consulte a tabela de códigos de erro" (Observações); existência: nav-v2.txt `/api-v2/tabelas/codigos-erros` |

## Metadados por campo (request) — documented, seção Parâmetros

| campo | type | required | vocab | slot | match_role | default_source |
|---|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none | — |
| pesquisa | string | **sim** | free | informable | match-evidence | "Nome ou código (ou parte)" — busca parcial |
| cpf_cnpj | string(18) | não | free (cpf_cnpj) | informable | blocking-key | — |
| idVendedor | int(15) | não | free | informable | blocking-key | tiny.v2.vendedores.pesquisar |
| nomeVendedor | string | não | free | informable | match-evidence | desconsiderado se idVendedor informado → constraint |
| situacao | string(15) | não | enum: ["Ativo", "Excluido"] — **diverge** de obter/incluir → `divergencia-intra-fonte` | informable | blocking-key | sem situacao, todas consideradas (nota 2) |
| pagina | int | não | default 1, 100/página | informable | none | — |
| dataCriacao / dataMinimaAtualizacao | string(19) | não | free (dd/mm/aaaa hh:mm:ss) | informable | none | — |

## Metadados por campo (response) — documented, seção Retorno

`retorno.{status_processamento,status,codigo_erro,erros[],pagina,numero_paginas}`; `contatos[].contato.{id,codigo,nome,fantasia,tipo_pessoa,cpf_cnpj,endereco..uf,email,fone,id_lista_preco,id_vendedor,nome_vendedor,situacao,data_criacao}` — requestable; `contato.id` = blocking-key de saída. `contato.situacao` no retorno usa "Ativo"/"Excluido" (mesma grafia do filtro; diverge de obter-contato).

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Entity resolution do cliente antes de criar pedido; achar o id do contato para obter o cadastro completo."
  when_not_to_use: "Já tendo o id — usar tiny.v2.contatos.obter."
  side_effects: []
risk: read
idempotent: true   # inferred: consulta
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=2", condition: "token invalido", action: "corrigir token", evidence: "Erro - Token inválido"}
  - {status: "codigo_erro=20", condition: "\"A Consulta não retornou registros\"", action: "afrouxar critério (pesquisa parcial) ou cadastrar contato", evidence: "Erro - Nenhum resultado"}
  - {status: "sem erro", condition: "vendedor do filtro não localizado → consulta não retorna registros", action: "validar idVendedor via tiny.v2.vendedores.pesquisar", evidence: "\"Se o vendedor não for localizado, a consulta não retorna registros.\" (nota 1)"}
constraints:
  - {type: OnlyOne, fields: [idVendedor, nomeVendedor], evidence: "\"O parâmetro nomeVendedor é desconsiderado se idVendedor for informado.\" (nota 1) — idVendedor tem precedência"}
  # pesquisa é obrigatória sozinha → sem AtLeastOne aqui (diferente de pesquisar-pedidos)
examples:
  - "curl + PHP; Sucesso com 2 contatos; Erros (reais da fonte)"
```

## Lacunas locais

- [ ] Vocab de `situacao` divergente entre páginas de contato → `divergencia-intra-fonte` (consolidada).
- [ ] Comportamento combinando `pesquisa` + `cpf_cnpj` (AND?) não documentado.
- [ ] `dataCriacao` como filtro exato ou prefixo? Não documentado.
