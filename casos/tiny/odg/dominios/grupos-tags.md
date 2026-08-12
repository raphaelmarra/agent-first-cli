# Dominio: grupos-tags

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.produtos.ObterTagsProdutoAction`, `tiny.v3.tags.CriarTagsAction`, `tiny.v3.tags.ListarTagsAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.produtos.AtualizarTagsProdutoAction`, `tiny.v3.produtos.CriarTagsProdutoAction`, `tiny.v3.tags.CriarTagsAction`.

## Endpoints

### GET /grupos-tags — `tiny.v3.grupos-tags.ListarGruposTagsAction`

Listar grupos de tags

- Consome: `limit`, `offset`, `pesquisa`
- Produz: `itens`, `itens.id`, `itens.nome`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `idGrupoTag` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idGrupoTag` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idGrupoTag` -> `tiny.v3.tags.CriarTagsAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `pesquisa` (0.6, embedding)

  - Consumido de: `tiny.v3.tags.CriarTagsAction` via `pesquisa` (0.6, embedding)

  - Consumido de: `tiny.v3.tags.ListarTagsAction` via `offset` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.grupos-tags.ListarGruposTagsAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idGrupoTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.grupos-tags.ListarGruposTagsAction -> tiny.v3.produtos.CriarTagsProdutoAction (idGrupoTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.grupos-tags.ListarGruposTagsAction -> tiny.v3.tags.CriarTagsAction (idGrupoTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.grupos-tags.ListarGruposTagsAction (pesquisa; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.CriarTagsAction -> tiny.v3.grupos-tags.ListarGruposTagsAction (pesquisa; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.ListarTagsAction -> tiny.v3.grupos-tags.ListarGruposTagsAction (offset; embedding 0.6) — pendente validacao dinamica



