# Dominio: tags

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.grupos-tags.ListarGruposTagsAction`, `tiny.v3.produtos.ObterTagsProdutoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.grupos-tags.ListarGruposTagsAction`, `tiny.v3.produtos.AtualizarTagsProdutoAction`, `tiny.v3.produtos.CriarTagsProdutoAction`.

## Endpoints

### GET /tags — `tiny.v3.tags.ListarTagsAction`

Listar tags de produtos

- Consome: `idGrupo`, `limit`, `offset`, `pesquisa`
- Produz: `itens`, `itens.grupo`, `itens.id`, `itens.idGrupoTag`, `itens.nome`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `offset` -> `tiny.v3.grupos-tags.ListarGruposTagsAction` (0.6, embedding)

  - Produz: `idTag` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idTag` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idTag` -> `tiny.v3.tags.CriarTagsAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)




### POST /tags — `tiny.v3.tags.CriarTagsAction`

Criar tags de produtos

- Consome: `idGrupoTag`, `idTag`, `nome`, `nomeGrupoTag`
- Produz: `tags`, `tags.grupo`, `tags.id`, `tags.idGrupoTag`, `tags.nome`

- Arestas (como produtor):

  - Produz: `pesquisa` -> `tiny.v3.grupos-tags.ListarGruposTagsAction` (0.6, embedding)

  - Produz: `idTag` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idTag` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.grupos-tags.ListarGruposTagsAction` via `idGrupoTag` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idGrupoTag` (0.6, embedding)

  - Consumido de: `tiny.v3.tags.ListarTagsAction` via `idTag` (0.7, naming-heuristic)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Dominio divergente em GET /tags: inventario='tagproduto' vs grafo='tag'

- [ ] Dominio divergente em POST /tags: inventario='tagproduto' vs grafo='tag'

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.tags.ListarTagsAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.tags.ListarTagsAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.tags.ListarTagsAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.grupos-tags.ListarGruposTagsAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idGrupoTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.grupos-tags.ListarGruposTagsAction -> tiny.v3.produtos.CriarTagsProdutoAction (idGrupoTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.grupos-tags.ListarGruposTagsAction -> tiny.v3.tags.CriarTagsAction (idGrupoTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.grupos-tags.ListarGruposTagsAction (pesquisa; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AtualizarProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.CriarProdutoAction (kit.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.CriarProdutoAction (producao.produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.tags.CriarTagsAction (idGrupoTag; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.CriarTagsAction -> tiny.v3.grupos-tags.ListarGruposTagsAction (pesquisa; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.CriarTagsAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.CriarTagsAction -> tiny.v3.produtos.CriarTagsProdutoAction (idTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.ListarTagsAction -> tiny.v3.grupos-tags.ListarGruposTagsAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.ListarTagsAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.ListarTagsAction -> tiny.v3.produtos.CriarTagsProdutoAction (idTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.ListarTagsAction -> tiny.v3.tags.CriarTagsAction (idTag; naming-heuristic 0.7) — pendente validacao dinamica



