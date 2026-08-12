# Dominio: listas-precos

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.ordem-compra.ObterOrdemCompraAction`, `tiny.v3.produtos.AdicionarAnexosProdutoAction`, `tiny.v3.produtos.AtualizarAnexosProdutoAction`, `tiny.v3.produtos.AtualizarPrecoProdutoAction`, `tiny.v3.produtos.AtualizarPrecoVariacaoAction`, `tiny.v3.produtos.CriarProdutoAction`, `tiny.v3.produtos.CriarProdutoVariacaoAction`, `tiny.v3.produtos.ListaCustosProdutoAction`, `tiny.v3.produtos.ListarProdutosAction`, `tiny.v3.produtos.ObterAnexosProdutoAction`, `tiny.v3.produtos.ObterProdutoAction`, `tiny.v3.produtos.ObterProdutoFabricadoAction`, `tiny.v3.produtos.ObterProdutoKitAction`, `tiny.v3.produtos.ObterTagsProdutoAction`, `tiny.v3.servicos.ListarServicosAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.produtos.AtualizarPrecoProdutoAction`, `tiny.v3.produtos.AtualizarPrecoVariacaoAction`, `tiny.v3.produtos.CriarProdutoVariacaoAction`, `tiny.v3.produtos.ListarProdutosAction`.

## Endpoints

### GET /listas-precos — `tiny.v3.listas-precos.ListarListasDePrecosAction`

Listar listas de preços

- Consome: `limit`, `nome`, `offset`
- Produz: `itens`, `itens.acrescimoDesconto`, `itens.descricao`, `itens.id`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `idListaDePreco` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.6, embedding)

  - Produz: `idListaDePreco` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idListaDePreco` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `idListaPreco` -> `tiny.v3.produtos.ListarProdutosAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)




### POST /listas-precos — `tiny.v3.listas-precos.CriarListaDePrecosAction`

Criar lista de preços

- Consome: `acrescimoDesconto`, `descricao`, `itens`, `itens.idProduto`, `itens.preco`, `itens.precoPromocional`
- Produz: `id`

- Arestas (como produtor):

  - Produz: `idListaDePreco` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idListaDePreco` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idListaDePreco` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `idListaPreco` -> `tiny.v3.produtos.ListarProdutosAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `itens` (0.6, embedding)

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `itens.idProduto` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `itens.preco` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListaCustosProdutoAction` via `itens.preco` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `itens.preco` (0.85, schema-match)




### GET /listas-precos/{idListaDePreco} — `tiny.v3.listas-precos.ObterListaDePrecosAction`

Obter lista de preços

- Consome: `idListaDePreco`, `idProduto`
- Produz: `acrescimoDesconto`, `descricao`, `excecoes`, `excecoes.codigo`, `excecoes.idProduto`, `excecoes.preco`, `excecoes.precoPromocional`, `id`

- Arestas (como produtor):

  - Produz: `idListaDePreco` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `descricao` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.6, embedding)

  - Produz: `idListaDePreco` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `listaPreco.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `precoPromocional` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.6, embedding)

  - Produz: `precoPromocional` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.6, embedding)

  - Produz: `precos.precoPromocional` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.6, embedding)

  - Produz: `idListaPreco` -> `tiny.v3.produtos.ListarProdutosAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.listas-precos.CriarListaDePrecosAction` via `idListaDePreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `idListaDePreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### PUT /listas-precos/{idListaDePreco} — `tiny.v3.listas-precos.AtualizarListaDePrecosAction`

Atualizar lista de preços

- Consome: `acrescimoDesconto`, `descricao`, `idListaDePreco`, `itens`, `itens.idProduto`, `itens.preco`, `itens.precoPromocional`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.listas-precos.CriarListaDePrecosAction` via `idListaDePreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `idListaDePreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `idListaDePreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `itens.idProduto` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `itens.preco` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `itens.preco` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `itens.preco` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListaCustosProdutoAction` via `itens.preco` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `itens.preco` (0.85, schema-match)




### DELETE /listas-precos/{idListaDePreco}/produtos/{idProduto} — `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction`

Excluir produto de lista de preços

- Consome: `idListaDePreco`, `idProduto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.listas-precos.CriarListaDePrecosAction` via `idListaDePreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `idListaDePreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `idListaDePreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.listas-precos.ListarListasDePrecosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.listas-precos.ListarListasDePrecosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.listas-precos.ListarListasDePrecosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (idListaDePreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idListaDePreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idListaDePreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.pedidos.CriarPedidoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.produtos.ListarProdutosAction (idListaPreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (idListaDePreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idListaDePreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idListaDePreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.pedidos.CriarPedidoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.produtos.ListarProdutosAction (idListaPreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (idListaDePreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idListaDePreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.pedidos.CriarPedidoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.produtos.ListarProdutosAction (idListaPreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.preco; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.preco; schema-match 0.85) — pendente validacao dinamica



