# Dominio: marcas

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.notas.ObterItemNotaFiscalAction`, `tiny.v3.notas.ObterMarcadoresNotaFiscalAction`, `tiny.v3.notas.ObterNotaFiscalAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.produtos.AtualizarProdutoAction`, `tiny.v3.produtos.AtualizarProdutoVariacaoAction`, `tiny.v3.produtos.CriarProdutoAction`.

## Endpoints

### GET /marcas — `tiny.v3.marcas.ListarMarcasAction`

Listar marcas

- Consome: `descricao`, `limit`, `offset`
- Produz: `itens`, `itens.descricao`, `itens.id`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `idMarca` -> `tiny.v3.marcas.AtualizarMarcaAction` (0.7, naming-heuristic)

  - Produz: `descricao` -> `tiny.v3.marcas.CriarMarcaAction` (0.6, embedding)

  - Produz: `marca.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `marca.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `marca.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)




### POST /marcas — `tiny.v3.marcas.CriarMarcaAction`

Criar marca

- Consome: `descricao`
- Produz: `id`

- Arestas (como produtor):

  - Produz: `idMarca` -> `tiny.v3.marcas.AtualizarMarcaAction` (0.7, naming-heuristic)

  - Produz: `marca.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `marca.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `marca.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.marcas.ListarMarcasAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `descricao` (0.6, embedding)




### PUT /marcas/{idMarca} — `tiny.v3.marcas.AtualizarMarcaAction`

Atualizar marca

- Consome: `descricao`, `idMarca`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.marcas.CriarMarcaAction` via `idMarca` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.marcas.ListarMarcasAction` via `idMarca` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterMarcadoresNotaFiscalAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `descricao` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.marcas.ListarMarcasAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.marcas.ListarMarcasAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.marcas.ListarMarcasAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.CriarMarcaAction -> tiny.v3.marcas.AtualizarMarcaAction (idMarca; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.CriarMarcaAction -> tiny.v3.produtos.AtualizarProdutoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.CriarMarcaAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.CriarMarcaAction -> tiny.v3.produtos.CriarProdutoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.ListarMarcasAction -> tiny.v3.marcas.AtualizarMarcaAction (idMarca; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.ListarMarcasAction -> tiny.v3.marcas.CriarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.ListarMarcasAction -> tiny.v3.produtos.AtualizarProdutoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.ListarMarcasAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.ListarMarcasAction -> tiny.v3.produtos.CriarProdutoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.marcas.AtualizarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.marcas.CriarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterMarcadoresNotaFiscalAction -> tiny.v3.marcas.AtualizarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.marcas.AtualizarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.marcas.CriarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica



