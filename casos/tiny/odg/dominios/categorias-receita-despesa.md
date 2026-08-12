# Dominio: categorias-receita-despesa

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.categorias.ObterCategoriaAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.separacao.ListarSeparacaoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.categorias.AtualizarCategoriaAction`, `tiny.v3.categorias.CriarCategoriaAction`, `tiny.v3.categorias.ExcluirCategoriaAction`, `tiny.v3.categorias.ObterCategoriaAction`.

## Endpoints

### GET /categorias-receita-despesa — `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction`

Listar categorias de receita e despesa

- Consome: `descricao`, `grupo`, `limit`, `offset`, `orderBy`
- Produz: `itens`, `itens.descricao`, `itens.grupo`, `itens.id`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.categorias.AtualizarCategoriaAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.categorias.CriarCategoriaAction` (0.6, embedding)

  - Produz: `idCategoria` -> `tiny.v3.categorias.ExcluirCategoriaAction` (0.6, embedding)

  - Produz: `idCategoria` -> `tiny.v3.categorias.ObterCategoriaAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.separacao.ListarSeparacaoAction` via `offset` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction -> tiny.v3.categorias.AtualizarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction -> tiny.v3.categorias.CriarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction -> tiny.v3.categorias.ExcluirCategoriaAction (idCategoria; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction -> tiny.v3.categorias.ObterCategoriaAction (idCategoria; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction (offset; embedding 0.6) — pendente validacao dinamica



