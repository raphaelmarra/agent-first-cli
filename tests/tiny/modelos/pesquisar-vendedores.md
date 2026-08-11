# Modelo — pesquisar-vendedores

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/pesquisar-vendedores.html` + `fontes/pesquisar-vendedores.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.vendedores.pesquisar
method: POST
path: https://api.tiny.com.br/api2/vendedores.pesquisa.php
domain: vendedores
source: { kind: scrape, ref: fontes/pesquisar-vendedores.md }
summary: "Consulta vendedores por nome ou código, paginado 100/página."
produces: [vendedor.id, vendedor.codigo, vendedor.nome, vendedor.cpf_cnpj]
consumes: [vendedor.nome, vendedor.codigo]
```

## Parâmetros (request)

Proveniência por tabela: documented — tabela Parâmetros.

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | envelope |
| pesquisa | string | **sim** | free | informable | match-evidence | "Nome ou código do vendedor" — **sem "(ou parte)"**: busca parcial não afirmada aqui → L-PVE-1 |
| pagina | int | não | free | data | none | 100/página, padrão 1 |

## Campos (response)

Proveniência por tabela: documented — tabela Retorno. Todos slot `requestable`.

- Raiz: status_processamento, status, pagina, numero_paginas — **sem codigo_erro/erros[] na tabela** (exemplo de erro os exibe → L-PVE-2).
- `vendedores[].vendedor.`: **id** (int → chave para `id_vendedor`/`idVendedor`), codigo (string; exemplo mostra número → L-PVE-3), nome, fantasia, tipo_pessoa, cpf_cnpj, email, endereco..uf (7 campos), situacao (string — exemplo "Ativo"; vocab não declarado → L-PVE-4).

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Resolver id_vendedor para pedido.incluir ('Vendedores não existentes geram erro') ou contato.incluir (nota 7: id inexistente retorna erro)."
  when_not_to_use: "Dados além do cadastro básico (não há obter-vendedor na doc v2 — nav completa checada; pesquisar-contatos também lista vendedores)."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred
auth: "token estático form-encoded" — documented
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplos de retorno > Erro)'
  - status: "(não exemplificado)"
    condition: "zero resultados — formato não documentado"
    action: "assumir possível erro 20 (padrão dos outros pesquisa) somente após validação dinâmica"
    evidence: 'ausência de exemplo em fontes/pesquisar-vendedores.md'
    provenance_condition: unknown → L-PVE-5
constraints:
  - type: Requires
    fields: [pesquisa]
    evidence: 'ocorrência "obrigatório" (tabela Parâmetros)'
examples:
  - ref: "Exemplo de chamada (PHP); retorno Sucesso + 1 erro" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.vendedores.pesquisar | tiny.v2.pedidos.incluir | produces | vendedor.id | 0.7 | naming-heuristic | `id_vendedor` + nota "Vendedores não existentes geram erro" (incluir-pedido) |
| tiny.v2.vendedores.pesquisar | tiny.v2.contatos.incluir | produces | vendedor.id | 0.7 | naming-heuristic + doc-note | nota 7 de incluir-contato |
| tiny.v2.vendedores.pesquisar | tiny.v2.pedidos.pesquisar | produces | vendedor.id / nome | 0.7 | naming-heuristic | `idVendedor`, `nomeVendedor` |
| tiny.v2.vendedores.pesquisar | tiny.v2.contatos.pesquisar | produces | vendedor.id / nome | 0.7 | naming-heuristic | `idVendedor` (int 15), `nomeVendedor` |

## Lacunas

- **L-PVE-1** — busca parcial não afirmada (diferente de contatos/produtos/listas, que dizem "ou parte").
- **L-PVE-2** — bloco de erros ausente da tabela de retorno.
- **L-PVE-3** — tipo real de `codigo` (declarado string, exemplo numérico).
- **L-PVE-4** — vocab de `situacao` não declarado.
- **L-PVE-5** — formato de zero resultados e de erros de negócio.

## QA (v3.2)

- Endpoint de leitura — metadados preenchidos ou lacuna registrada.
- Estabilidade de prosa: re-extração 3× — estável.
- Auditoria adversarial: **pendente externa**.
