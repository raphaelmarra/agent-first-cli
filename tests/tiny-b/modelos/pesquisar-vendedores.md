# Modelo — tiny.v2.vendedores.pesquisar

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/pesquisar-vendedores.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.vendedores.pesquisar
method: POST
path: https://api.tiny.com.br/api2/vendedores.pesquisa.php
domain: vendedores
source:
  kind: scrape
  ref: tests/tiny/fontes/pesquisar-vendedores.md
summary: "Consulta vendedores por nome ou código"
produces: [vendedor.id, vendedor.codigo, vendedor.nome, vendedor.cpf_cnpj, vendedor.situacao]
consumes: []
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.vendedores.pesquisar → tiny.v2.pedidos.incluir | produces | `vendedor.id` → `id_vendedor` | 0.7 | naming-heuristic + doc-note: "Vendedores não existentes geram erro" (incluir-pedido.md, Notas) |
| tiny.v2.vendedores.pesquisar → tiny.v2.pedidos.pesquisar | produces | `vendedor.id/nome` → `idVendedor/nomeVendedor` | 0.7 | naming-heuristic |
| tiny.v2.vendedores.pesquisar → tiny.v2.contatos.pesquisar | produces | `vendedor.id/nome` → `idVendedor/nomeVendedor` | 0.7 | naming-heuristic + doc-note: "Se o vendedor não for localizado, a consulta não retorna registros" (pesquisar-contatos.md, nota 1) |
| tiny.v2.vendedores.pesquisar → tiny.v2.contatos.incluir | produces | `vendedor.id` → `id_vendedor` | 0.7 | naming-heuristic + doc-note: "deve existir no sistema, caso contrário retornará erro" (incluir-contato.md, nota 7) |

## Metadados por campo (request) — documented

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none |
| pesquisa | string | **sim** | free | informable | match-evidence | "Nome ou código do vendedor" |
| pagina | int | não | default 1, 100/página | informable | none |

## Metadados por campo (response) — documented

`vendedores[].vendedor.{id, codigo, nome, fantasia, tipo_pessoa, cpf_cnpj, email, endereco..uf, situacao}` — requestable. **`vendedor.situacao` sem vocab documentado** (exemplo mostra "Ativo") → lacuna (vocab indocumentado; tabela de domínio de vendedor não existe no escopo).

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Resolver o id do vendedor antes de criar pedido/contato ou de filtrar pesquisas por vendedor."
  when_not_to_use: "Para dados de contato do vendedor como pessoa — vendedores também aparecem em contatos (pesquisar-contatos cobre \"vendedores\")."
  side_effects: []
risk: read
idempotent: true   # inferred: consulta
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=2", condition: "token invalido", action: "corrigir token", evidence: "Exemplos de retorno > Erro"}
  - {status: "codigo_erro=20 (presumido)", condition: "consulta sem registros", action: "—", evidence: "NÃO documentado nesta página → lacuna"}
constraints: []   # sem inter-parâmetro documentada
examples:
  - "PHP; Sucesso; Erro token (reais da fonte)"
```

## Lacunas locais

- [ ] Vocab de `situacao` do vendedor indocumentado (sem endpoint de tabela de domínio de vendedor no escopo — candidato a validação dinâmica).
- [ ] Erro de "consulta sem registros" não exemplificado.
- [ ] Sobreposição vendedor ↔ contato (vendedor é contato?) não esclarecida na doc do escopo.
