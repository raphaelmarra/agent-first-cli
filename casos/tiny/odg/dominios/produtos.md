# Dominio: produtos

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.categorias.CriarCategoriaAction`, `tiny.v3.categorias.ListarArvoreCategoriasAction`, `tiny.v3.categorias.ObterCategoriaAction`, `tiny.v3.contas-pagar.ObterContaPagarAction`, `tiny.v3.contas-receber.ObterContaReceberAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.estoque.ObterProdutoEstoqueAction`, `tiny.v3.grupos-tags.ListarGruposTagsAction`, `tiny.v3.listas-precos.CriarListaDePrecosAction`, `tiny.v3.listas-precos.ListarListasDePrecosAction`, `tiny.v3.listas-precos.ObterListaDePrecosAction`, `tiny.v3.marcas.CriarMarcaAction`, `tiny.v3.marcas.ListarMarcasAction`, `tiny.v3.notas.ObterItemNotaFiscalAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.orcamentos.ListarModelosOrcamentoAction`, `tiny.v3.ordem-compra.ObterOrdemCompraAction`, `tiny.v3.ordem-servico.ObterOrdemServicoAction`, `tiny.v3.pedidos.ObterPedidoAction`, `tiny.v3.tags.CriarTagsAction`, `tiny.v3.tags.ListarTagsAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.categorias.ExcluirCategoriaAction`, `tiny.v3.categorias.ObterCategoriaAction`, `tiny.v3.contas-pagar.AtualizarContaPagarAction`, `tiny.v3.contas-pagar.BaixarContaPagarAction`, `tiny.v3.contas-pagar.CriarContaPagarAction`, `tiny.v3.contas-receber.AtualizarContaReceberAction`, `tiny.v3.contas-receber.BaixarContaReceberAction`, `tiny.v3.contas-receber.CriarContaReceberAction`, `tiny.v3.estoque.AtualizarProdutoEstoqueAction`, `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction`, `tiny.v3.estoque.ObterProdutoEstoqueAction`, `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction`, `tiny.v3.expedicao.CriarAgrupamentoAction`, `tiny.v3.grupos-tags.ListarGruposTagsAction`, `tiny.v3.listas-precos.AtualizarListaDePrecosAction`, `tiny.v3.listas-precos.CriarListaDePrecosAction`, `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction`, `tiny.v3.listas-precos.ObterListaDePrecosAction`, `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction`, `tiny.v3.notas.CriarMarcadoresNotaFiscalAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.pedidos.AtualizarItensPedidoAction`, `tiny.v3.pedidos.AtualizarMarcadoresPedidoAction`, `tiny.v3.pedidos.CriarMarcadoresPedidoAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction`, `tiny.v3.servicos.AtualizarServicoAction`, `tiny.v3.tags.CriarTagsAction`.

## Endpoints

### GET /produtos — `tiny.v3.produtos.ListarProdutosAction`

Listar produtos

- Consome: `codigo`, `dataAlteracao`, `dataCriacao`, `gtin`, `idListaPreco`, `limit`, `nome`, `offset`, `situacao`
- Produz: `itens`, `itens.dataAlteracao`, `itens.dataCriacao`, `itens.descricao`, `itens.estoque`, `itens.estoque.localizacao`, `itens.gtin`, `itens.id`, `itens.precos`, `itens.precos.preco`, `itens.precos.precoCusto`, `itens.precos.precoCustoMedio`, `itens.precos.precoPromocional`, `itens.situacao`, `itens.sku`, `itens.tipo`, `itens.tipoVariacao`, `itens.unidade`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `kit.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `producao.produtos.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.listas-precos.CriarListaDePrecosAction` via `idListaPreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `idListaPreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `idListaPreco` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListaCustosProdutoAction` via `limit` (0.6, embedding)




### POST /produtos — `tiny.v3.produtos.CriarProdutoAction`

Criar produto

- Consome: `anexos.externo`, `anexos.url`, `categoria`, `categoria.id`, `codigoEspecificadorSubstituicaoTributaria`, `descricao`, `descricaoComplementar`, `dimensoes`, `dimensoes.altura`, `dimensoes.comprimento`, `dimensoes.diametro`, `dimensoes.embalagem`, `dimensoes.embalagem.id`, `dimensoes.embalagem.tipo`, `dimensoes.largura`, `dimensoes.pesoBruto`, `dimensoes.pesoLiquido`, `estoque`, `estoque.controlar`, `estoque.diasPreparacao`, `estoque.inicial`, `estoque.localizacao`, `estoque.maximo`, `estoque.minimo`, `estoque.sobEncomenda`, `fornecedores`, `fornecedores.codigoProdutoNoFornecedor`, `fornecedores.id`, `fornecedores.padrao`, `garantia`, `grade`, `gtin`, `kit`, `kit.produto`, `kit.produto.id`, `kit.produto.tipo`, `kit.quantidade`, `marca`, `marca.id`, `ncm`, `observacoes`, `origem`, `precos`, `precos.preco`, `precos.precoCusto`, `precos.precoPromocional`, `producao`, `producao.etapas`, `producao.produtos`, `producao.produtos.produto`, `producao.produtos.produto.id`, `producao.produtos.produto.tipo`, `producao.produtos.quantidade`, `seo`, `seo.descricao`, `seo.keywords`, `seo.linkVideo`, `seo.slug`, `seo.titulo`, `sku`, `tipo`, `tributacao`, `tributacao.classeIPI`, `tributacao.gtinEmbalagem`, `tributacao.valorIPIFixo`, `unidade`, `unidadePorCaixa`, `variacoes`, `variacoes.estoque`, `variacoes.estoque.inicial`, `variacoes.grade`, `variacoes.grade.chave`, `variacoes.grade.valor`, `variacoes.gtin`, `variacoes.precos`, `variacoes.precos.preco`, `variacoes.precos.precoPromocional`, `variacoes.sku`
- Produz: `codigo`, `descricao`, `id`, `variacoes.codigo`, `variacoes.descricao`, `variacoes.id`

- Arestas (como produtor):

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `descricao` -> `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.notas.CriarMarcadoresNotaFiscalAction` (0.6, embedding)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `descricao` -> `tiny.v3.pedidos.AtualizarMarcadoresPedidoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.pedidos.CriarMarcadoresPedidoAction` (0.6, embedding)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.estoque.ObterProdutoEstoqueAction` via `estoque.localizacao` (0.6, embedding)

  - Consumido de: `tiny.v3.marcas.CriarMarcaAction` via `marca.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.marcas.ListarMarcasAction` via `marca.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `kit.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `producao.produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `kit.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `producao.produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `precos.precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `precos.precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `kit.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `producao.produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `kit.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `producao.produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `kit.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `producao.produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `kit.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `producao.produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `kit.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `producao.produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `kit.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `producao.produtos.produto.id` (0.7, naming-heuristic)




### DELETE /produtos/{idProduto} — `tiny.v3.produtos.ExcluirProdutoAction`

Excluir produto

- Consome: `excluirAnexosVinculados`, `idProduto`
- Produz: —


- Arestas (como consumidor):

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




### GET /produtos/{idProduto} — `tiny.v3.produtos.ObterProdutoAction`

Obter produto

- Consome: `idProduto`
- Produz: `anexos`, `anexos.externo`, `anexos.id`, `anexos.url`, `categoria`, `categoria.caminhoCompleto`, `categoria.id`, `categoria.nome`, `codigoListaServicos`, `descricao`, `descricaoComplementar`, `dimensoes`, `dimensoes.altura`, `dimensoes.comprimento`, `dimensoes.diametro`, `dimensoes.embalagem`, `dimensoes.embalagem.descricao`, `dimensoes.embalagem.id`, `dimensoes.embalagem.tipo`, `dimensoes.largura`, `dimensoes.pesoBruto`, `dimensoes.pesoLiquido`, `dimensoes.quantidadeVolumes`, `estoque`, `estoque.controlar`, `estoque.diasPreparacao`, `estoque.localizacao`, `estoque.maximo`, `estoque.minimo`, `estoque.quantidade`, `estoque.sobEncomenda`, `fornecedores`, `fornecedores.codigoProdutoNoFornecedor`, `fornecedores.id`, `fornecedores.nome`, `garantia`, `gtin`, `id`, `kit`, `kit.produto.descricao`, `kit.produto.id`, `kit.produto.sku`, `kit.produto.tipo`, `kit.quantidade`, `marca`, `marca.id`, `marca.nome`, `ncm`, `observacoes`, `origem`, `precos`, `precos.preco`, `precos.precoCusto`, `precos.precoCustoMedio`, `precos.precoPromocional`, `producao`, `producao.etapas`, `producao.produtos`, `producao.produtos.produto.descricao`, `producao.produtos.produto.id`, `producao.produtos.produto.sku`, `producao.produtos.produto.tipo`, `producao.produtos.quantidade`, `produtoPai.descricao`, `produtoPai.id`, `produtoPai.sku`, `produtoPai.tipo`, `seo`, `seo.descricao`, `seo.keywords`, `seo.linkVideo`, `seo.slug`, `seo.titulo`, `situacao`, `sku`, `tipo`, `tipoVariacao`, `tributacao`, `tributacao.classeIPI`, `tributacao.gtinEmbalagem`, `tributacao.valorIPIFixo`, `unidade`, `unidadePorCaixa`, `variacoes`, `variacoes.descricao`, `variacoes.estoque`, `variacoes.estoque.controlar`, `variacoes.estoque.diasPreparacao`, `variacoes.estoque.localizacao`, `variacoes.estoque.maximo`, `variacoes.estoque.minimo`, `variacoes.estoque.quantidade`, `variacoes.estoque.sobEncomenda`, `variacoes.grade`, `variacoes.grade.chave`, `variacoes.grade.valor`, `variacoes.gtin`, `variacoes.id`, `variacoes.precos`, `variacoes.precos.preco`, `variacoes.precos.precoCusto`, `variacoes.precos.precoCustoMedio`, `variacoes.precos.precoPromocional`, `variacoes.sku`

- Arestas (como produtor):

  - Produz: `idCategoria` -> `tiny.v3.categorias.ExcluirCategoriaAction` (0.6, embedding)

  - Produz: `idCategoria` -> `tiny.v3.categorias.ObterCategoriaAction` (0.6, embedding)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.85, schema-match)

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `volume.embalagem.tipo` -> `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction` (0.6, embedding)

  - Produz: `objetosAvulsos.volume.embalagem.tipo` -> `tiny.v3.expedicao.CriarAgrupamentoAction` (0.6, embedding)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `anexos.url` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `anexos.url` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.85, schema-match)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.85, schema-match)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.85, schema-match)

  - Produz: `precos.preco` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.85, schema-match)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.servicos.AtualizarServicoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### PUT /produtos/{idProduto} — `tiny.v3.produtos.AtualizarProdutoAction`

Atualizar produto

- Consome: `categoria`, `categoria.id`, `codigoEspecificadorSubstituicaoTributaria`, `descricao`, `descricaoComplementar`, `dimensoes`, `dimensoes.altura`, `dimensoes.comprimento`, `dimensoes.diametro`, `dimensoes.embalagem`, `dimensoes.embalagem.id`, `dimensoes.embalagem.tipo`, `dimensoes.largura`, `dimensoes.pesoBruto`, `dimensoes.pesoLiquido`, `estoque`, `estoque.controlar`, `estoque.diasPreparacao`, `estoque.localizacao`, `estoque.maximo`, `estoque.minimo`, `estoque.sobEncomenda`, `fornecedores`, `fornecedores.codigoProdutoNoFornecedor`, `fornecedores.id`, `fornecedores.padrao`, `garantia`, `gtin`, `idProduto`, `marca`, `marca.id`, `ncm`, `observacoes`, `origem`, `precos`, `precos.preco`, `precos.precoCusto`, `precos.precoPromocional`, `seo`, `seo.descricao`, `seo.keywords`, `seo.linkVideo`, `seo.slug`, `seo.titulo`, `sku`, `tributacao`, `tributacao.classeIPI`, `tributacao.gtinEmbalagem`, `tributacao.valorIPIFixo`, `unidade`, `unidadePorCaixa`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.estoque.ObterProdutoEstoqueAction` via `estoque.localizacao` (0.6, embedding)

  - Consumido de: `tiny.v3.marcas.CriarMarcaAction` via `marca.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.marcas.ListarMarcasAction` via `marca.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `precos.precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `precos.precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### DELETE /produtos/{idProduto}/anexos — `tiny.v3.produtos.DeletarAnexoProdutoAction`

Deletar anexos e imagens do produto

- Consome: `externo`, `id`, `idProduto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `externo` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `externo` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### GET /produtos/{idProduto}/anexos — `tiny.v3.produtos.ObterAnexosProdutoAction`

Obter anexos e imagens do produto

- Consome: `idProduto`
- Produz: `externo`, `id`, `url`

- Arestas (como produtor):

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `kit.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `producao.produtos.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### POST /produtos/{idProduto}/anexos — `tiny.v3.produtos.AdicionarAnexosProdutoAction`

Adicionar anexos e imagens ao produto

- Consome: `externo`, `idProduto`, `url`
- Produz: `externo`, `id`, `url`

- Arestas (como produtor):

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `kit.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `producao.produtos.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `externo` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `externo` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### PUT /produtos/{idProduto}/anexos — `tiny.v3.produtos.AtualizarAnexosProdutoAction`

Atualizar todos os anexos e imagens do produto

- Consome: `externo`, `idProduto`, `url`
- Produz: `externo`, `id`, `url`

- Arestas (como produtor):

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `kit.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `producao.produtos.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `externo` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `externo` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### GET /produtos/{idProduto}/custos — `tiny.v3.produtos.ListaCustosProdutoAction`

Listar custos do produto

- Consome: `dataFinal`, `dataInicial`, `idProduto`, `limit`, `offset`
- Produz: `itens`, `itens.custoMedio`, `itens.data`, `itens.impostosRecuperaveis`, `itens.precoCusto`, `itens.precoVenda`, `itens.saldoAnterior`, `itens.saldoAtual`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `itens.preco` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.6, embedding)

  - Produz: `itens.preco` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.6, embedding)

  - Produz: `itens.produto` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.6, embedding)

  - Produz: `itens` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.6, embedding)

  - Produz: `preco` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.6, embedding)

  - Produz: `preco` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.produtos.ListarProdutosAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)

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




### GET /produtos/{idProduto}/fabricado — `tiny.v3.produtos.ObterProdutoFabricadoAction`

Obter produto fabricado

- Consome: —
- Produz: `etapas`, `produtos`, `produtos.produto.descricao`, `produtos.produto.id`, `produtos.produto.sku`, `produtos.produto.tipo`, `produtos.quantidade`

- Arestas (como produtor):

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.85, schema-match)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `kit.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `producao.produtos.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.7, naming-heuristic)





### PUT /produtos/{idProduto}/fabricado — `tiny.v3.produtos.AtualizarProdutoFabricadoAction`

Atualizar produto fabricado

- Consome: `etapas`, `idProduto`, `produtos`, `produtos.produto`, `produtos.produto.id`, `produtos.produto.tipo`, `produtos.quantidade`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `produtos.produto.tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `produtos.produto.tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `produtos.produto.tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `produtos.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `produtos.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `produtos.produto.id` (0.7, naming-heuristic)




### GET /produtos/{idProduto}/kit — `tiny.v3.produtos.ObterProdutoKitAction`

Obter produto kit

- Consome: —
- Produz: `produto.descricao`, `produto.id`, `produto.sku`, `produto.tipo`, `quantidade`

- Arestas (como produtor):

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.85, schema-match)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `kit.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `producao.produtos.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.7, naming-heuristic)





### PUT /produtos/{idProduto}/kit — `tiny.v3.produtos.AtualizarProdutoKitAction`

Atualizar kit do produto

- Consome: `produto`, `produto.id`, `produto.tipo`, `quantidade`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `produto.tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `produto.tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `produto.tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `produto.id` (0.7, naming-heuristic)




### PUT /produtos/{idProduto}/preco — `tiny.v3.produtos.AtualizarPrecoProdutoAction`

Atualizar preço do produto

- Consome: `idProduto`, `preco`, `precoPromocional`
- Produz: `preco`, `precoPromocional`

- Arestas (como produtor):

  - Produz: `itens.preco` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.6, embedding)

  - Produz: `externo` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.6, embedding)

  - Produz: `externo` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.6, embedding)

  - Produz: `preco` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.6, embedding)

  - Produz: `precos.precoPromocional` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.6, embedding)

  - Produz: `precos.precoPromocional` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.6, embedding)

  - Produz: `precos.precoPromocional` -> `tiny.v3.produtos.CriarProdutoAction` (0.6, embedding)

  - Produz: `precos.precoPromocional` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.6, embedding)

  - Produz: `externo` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListaCustosProdutoAction` via `preco` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### DELETE /produtos/{idProduto}/tags — `tiny.v3.produtos.ExcluirTagsProdutoAction`

Excluir tags do produto

- Consome: `idProduto`
- Produz: —


- Arestas (como consumidor):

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




### GET /produtos/{idProduto}/tags — `tiny.v3.produtos.ObterTagsProdutoAction`

Obter tags do produto

- Consome: `idProduto`
- Produz: `codigo`, `id`, `nome`, `tags`, `tags.id`, `tags.idGrupoTag`, `tags.nome`, `tags.nomeGrupoTag`

- Arestas (como produtor):

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `pesquisa` -> `tiny.v3.grupos-tags.ListarGruposTagsAction` (0.6, embedding)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `kit.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `producao.produtos.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.7, naming-heuristic)

  - Produz: `idGrupoTag` -> `tiny.v3.tags.CriarTagsAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)




### POST /produtos/{idProduto}/tags — `tiny.v3.produtos.CriarTagsProdutoAction`

Criar tags do produto

- Consome: `idGrupoTag`, `idProduto`, `idTag`, `nome`, `nomeGrupoTag`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.grupos-tags.ListarGruposTagsAction` via `idGrupoTag` (0.7, naming-heuristic)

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

  - Consumido de: `tiny.v3.tags.CriarTagsAction` via `idTag` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.tags.ListarTagsAction` via `idTag` (0.7, naming-heuristic)




### PUT /produtos/{idProduto}/tags — `tiny.v3.produtos.AtualizarTagsProdutoAction`

Atualizar tags do produto

- Consome: `idGrupoTag`, `idProduto`, `idTag`, `nome`, `nomeGrupoTag`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.grupos-tags.ListarGruposTagsAction` via `idGrupoTag` (0.7, naming-heuristic)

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

  - Consumido de: `tiny.v3.tags.CriarTagsAction` via `idTag` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.tags.ListarTagsAction` via `idTag` (0.7, naming-heuristic)




### POST /produtos/{idProduto}/variacoes — `tiny.v3.produtos.CriarProdutoVariacaoAction`

Criar variação do produto

- Consome: `estoque`, `estoque.inicial`, `grade`, `grade.chave`, `grade.valor`, `gtin`, `idProduto`, `precos`, `precos.preco`, `precos.precoPromocional`, `sku`
- Produz: `codigo`, `descricao`, `id`

- Arestas (como produtor):

  - Produz: `idProduto` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.estoque.ObterProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ObterListaDePrecosAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `assistenciaTecnica.pecas.produto.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarPrecoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.id` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.7, naming-heuristic)

  - Produz: `produto.id` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `kit.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `producao.produtos.produto.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.CriarTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ExcluirTagsProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.7, naming-heuristic)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `precos.precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `precos.precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `precos.precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `precos.preco` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### DELETE /produtos/{idProduto}/variacoes/{idVariacao} — `tiny.v3.produtos.DeletarProdutoVariacaoAction`

Deletar variação do produto

- Consome: `idProduto`, `idVariacao`
- Produz: —


- Arestas (como consumidor):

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




### PUT /produtos/{idProduto}/variacoes/{idVariacao} — `tiny.v3.produtos.AtualizarProdutoVariacaoAction`

Atualizar variação do produto

- Consome: `categoria`, `categoria.id`, `codigoEspecificadorSubstituicaoTributaria`, `descricaoComplementar`, `dimensoes`, `dimensoes.altura`, `dimensoes.comprimento`, `dimensoes.diametro`, `dimensoes.embalagem`, `dimensoes.embalagem.id`, `dimensoes.embalagem.tipo`, `dimensoes.largura`, `dimensoes.pesoBruto`, `dimensoes.pesoLiquido`, `estoque`, `estoque.controlar`, `estoque.diasPreparacao`, `estoque.localizacao`, `estoque.maximo`, `estoque.minimo`, `estoque.sobEncomenda`, `fornecedores`, `fornecedores.codigoProdutoNoFornecedor`, `fornecedores.id`, `fornecedores.padrao`, `garantia`, `gtin`, `idProduto`, `idVariacao`, `marca`, `marca.id`, `ncm`, `observacoes`, `origem`, `precos`, `precos.preco`, `precos.precoCusto`, `precos.precoPromocional`, `seo`, `seo.descricao`, `seo.keywords`, `seo.linkVideo`, `seo.slug`, `seo.titulo`, `sku`, `tributacao`, `tributacao.classeIPI`, `tributacao.gtinEmbalagem`, `tributacao.valorIPIFixo`, `unidade`, `unidadePorCaixa`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.estoque.ObterProdutoEstoqueAction` via `estoque.localizacao` (0.6, embedding)

  - Consumido de: `tiny.v3.marcas.CriarMarcaAction` via `marca.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.marcas.ListarMarcasAction` via `marca.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `precos.precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoVariacaoAction` via `precos.precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




### PUT /produtos/{idProduto}/variacoes/{idVariacao}/preco — `tiny.v3.produtos.AtualizarPrecoVariacaoAction`

Atualizar preço da variação do produto

- Consome: `idProduto`, `idVariacao`, `preco`, `precoPromocional`
- Produz: `preco`, `precoPromocional`

- Arestas (como produtor):

  - Produz: `itens.preco` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction` (0.6, embedding)

  - Produz: `externo` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.6, embedding)

  - Produz: `externo` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.6, embedding)

  - Produz: `precoPromocional` -> `tiny.v3.produtos.AtualizarPrecoProdutoAction` (0.6, embedding)

  - Produz: `precos.precoPromocional` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.6, embedding)

  - Produz: `precos.precoPromocional` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.6, embedding)

  - Produz: `precos.precoPromocional` -> `tiny.v3.produtos.CriarProdutoAction` (0.6, embedding)

  - Produz: `precos.precoPromocional` -> `tiny.v3.produtos.CriarProdutoVariacaoAction` (0.6, embedding)

  - Produz: `externo` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `precoPromocional` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarPrecoProdutoAction` via `preco` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListaCustosProdutoAction` via `preco` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `idProduto` (0.7, naming-heuristic)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.produtos.ListaCustosProdutoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.produtos.ListarProdutosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.produtos.ListaCustosProdutoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.produtos.ListaCustosProdutoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.produtos.ListarProdutosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.produtos.AtualizarProdutoAction (estoque.localizacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (estoque.localizacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.produtos.CriarProdutoAction (estoque.localizacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.grupos-tags.ListarGruposTagsAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idGrupoTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.grupos-tags.ListarGruposTagsAction -> tiny.v3.produtos.CriarTagsProdutoAction (idGrupoTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.produtos.ListarProdutosAction (idListaPreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.produtos.ListarProdutosAction (idListaPreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.produtos.ListarProdutosAction (idListaPreco; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.CriarMarcaAction -> tiny.v3.produtos.AtualizarProdutoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.CriarMarcaAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.CriarMarcaAction -> tiny.v3.produtos.CriarProdutoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.ListarMarcasAction -> tiny.v3.produtos.AtualizarProdutoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.ListarMarcasAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.marcas.ListarMarcasAction -> tiny.v3.produtos.CriarProdutoAction (marca.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.CriarProdutoAction (kit.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.CriarProdutoAction (producao.produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.CriarProdutoAction (kit.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.CriarProdutoAction (producao.produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (externo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (externo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.produtos.AtualizarProdutoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.produtos.CriarProdutoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoProdutoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (externo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (externo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (externo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.produtos.AtualizarProdutoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.produtos.CriarProdutoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (precos.precoPromocional; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarPrecoVariacaoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (externo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.notas.CriarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.AtualizarMarcadoresPedidoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.CriarMarcadoresPedidoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.CriarProdutoAction (kit.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.CriarProdutoAction (producao.produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (preco; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.produtos.ListarProdutosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.CriarProdutoAction (kit.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.CriarProdutoAction (producao.produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.CriarProdutoAction (kit.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.CriarProdutoAction (producao.produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.categorias.ExcluirCategoriaAction (idCategoria; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.categorias.ObterCategoriaAction (idCategoria; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction (volume.embalagem.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.expedicao.CriarAgrupamentoAction (objetosAvulsos.volume.embalagem.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (anexos.url; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (anexos.url; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (precos.preco; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.servicos.AtualizarServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AtualizarProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.CriarProdutoAction (kit.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.CriarProdutoAction (producao.produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.listas-precos.ExcluirProdutoListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.listas-precos.ObterListaDePrecosAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarPrecoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarPrecoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.CriarProdutoAction (kit.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.CriarProdutoAction (producao.produtos.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.CriarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.CriarTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.DeletarProdutoVariacaoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.ExcluirProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.ExcluirTagsProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.ListaCustosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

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

- [ ] Validar aresta tiny.v3.tags.CriarTagsAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.CriarTagsAction -> tiny.v3.produtos.CriarTagsProdutoAction (idTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.ListarTagsAction -> tiny.v3.produtos.AtualizarTagsProdutoAction (idTag; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.tags.ListarTagsAction -> tiny.v3.produtos.CriarTagsProdutoAction (idTag; naming-heuristic 0.7) — pendente validacao dinamica



