# Dominio: pedidos

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.contatos.ObterContatoContatoAction`, `tiny.v3.depositos.ListarDepositosAction`, `tiny.v3.depositos.ObterDepositoAction`, `tiny.v3.expedicao.ObterAgrupamentoAction`, `tiny.v3.formas-envio.ListarFormasEnvioAction`, `tiny.v3.formas-envio.ObterFormaEnvioAction`, `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction`, `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction`, `tiny.v3.intermediadores.ListarIntermediadoresAction`, `tiny.v3.intermediadores.ObterIntermediadorAction`, `tiny.v3.listas-precos.CriarListaDePrecosAction`, `tiny.v3.listas-precos.ListarListasDePrecosAction`, `tiny.v3.listas-precos.ObterListaDePrecosAction`, `tiny.v3.notas.ObterItemNotaFiscalAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.orcamentos.ListarModelosOrcamentoAction`, `tiny.v3.orcamentos.ObterOrcamentoAction`, `tiny.v3.ordem-compra.ObterOrdemCompraAction`, `tiny.v3.ordem-servico.ObterOrdemServicoAction`, `tiny.v3.produtos.AdicionarAnexosProdutoAction`, `tiny.v3.produtos.AtualizarAnexosProdutoAction`, `tiny.v3.produtos.CriarProdutoAction`, `tiny.v3.produtos.CriarProdutoVariacaoAction`, `tiny.v3.produtos.ListaCustosProdutoAction`, `tiny.v3.produtos.ListarProdutosAction`, `tiny.v3.produtos.ObterAnexosProdutoAction`, `tiny.v3.produtos.ObterProdutoAction`, `tiny.v3.produtos.ObterProdutoFabricadoAction`, `tiny.v3.produtos.ObterProdutoKitAction`, `tiny.v3.produtos.ObterTagsProdutoAction`, `tiny.v3.separacao.ListarSeparacaoAction`, `tiny.v3.separacao.ObterSeparacaoAction`, `tiny.v3.vendedores.ListarVendedoresAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.contatos.AtualizarContatoAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.depositos.ObterDepositoAction`, `tiny.v3.estoque.AtualizarProdutoEstoqueAction`, `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction`, `tiny.v3.formas-pagamento.ObterFormaPagamentoAction`, `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction`, `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction`, `tiny.v3.notas.CriarMarcadoresNotaFiscalAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.ordem-compra.AtualizarOrdemCompraAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction`, `tiny.v3.produtos.AtualizarProdutoFabricadoAction`, `tiny.v3.produtos.AtualizarProdutoKitAction`.

## Endpoints

### GET /pedidos — `tiny.v3.pedidos.ListarPedidosAction`

Listar pedidos

- Consome: `codigoCliente`, `cpfCnpj`, `dataAtualizacao`, `dataFinal`, `dataInicial`, `idVendedor`, `limit`, `marcadores`, `nomeCliente`, `numero`, `numeroPedidoEcommerce`, `offset`, `orderBy`, `origemPedido`, `situacao`
- Produz: `itens`, `itens.cliente`, `itens.cliente.celular`, `itens.cliente.codigo`, `itens.cliente.cpfCnpj`, `itens.cliente.email`, `itens.cliente.endereco`, `itens.cliente.endereco.bairro`, `itens.cliente.endereco.cep`, `itens.cliente.endereco.complemento`, `itens.cliente.endereco.endereco`, `itens.cliente.endereco.municipio`, `itens.cliente.endereco.numero`, `itens.cliente.endereco.pais`, `itens.cliente.endereco.uf`, `itens.cliente.fantasia`, `itens.cliente.id`, `itens.cliente.inscricaoEstadual`, `itens.cliente.nome`, `itens.cliente.rg`, `itens.cliente.telefone`, `itens.cliente.tipoPessoa`, `itens.dataCriacao`, `itens.dataPrevista`, `itens.ecommerce`, `itens.ecommerce.canalVenda`, `itens.ecommerce.id`, `itens.ecommerce.nome`, `itens.ecommerce.numeroPedidoCanalVenda`, `itens.ecommerce.numeroPedidoEcommerce`, `itens.id`, `itens.numeroPedido`, `itens.origemPedido`, `itens.situacao`, `itens.transportador`, `itens.transportador.codigoRastreamento`, `itens.transportador.formaEnvio`, `itens.transportador.formaEnvio.id`, `itens.transportador.formaEnvio.nome`, `itens.transportador.formaFrete`, `itens.transportador.formaFrete.id`, `itens.transportador.formaFrete.nome`, `itens.transportador.fretePorConta`, `itens.transportador.id`, `itens.transportador.nome`, `itens.transportador.urlRastreamento`, `itens.valor`, `itens.vendedor`, `itens.vendedor.id`, `itens.vendedor.nome`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `transportador.fretePorConta` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.6, embedding)

  - Produz: `transportador.fretePorConta` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.6, embedding)

  - Produz: `fretePorConta` -> `tiny.v3.ordem-compra.AtualizarOrdemCompraAction` (0.6, embedding)

  - Produz: `fretePorConta` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarSituacaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.CriarMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens` -> `tiny.v3.pedidos.CriarPedidoAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarContasPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarEstoquePedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ExcluirMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarContasPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarEstoquePedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ObterMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ObterPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `origemPedido` (0.6, embedding)

  - Consumido de: `tiny.v3.separacao.ListarSeparacaoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `idVendedor` (0.7, naming-heuristic)




### POST /pedidos — `tiny.v3.pedidos.CriarPedidoAction`

Criar pedido

- Consome: `consumidorFinal`, `consumidorFinal.clienteConsumidorFinal`, `consumidorFinal.cpfCnpj`, `data`, `dataEntrega`, `dataEnvio`, `dataPrevista`, `deposito`, `deposito.id`, `ecommerce`, `ecommerce.id`, `ecommerce.numeroPedidoEcommerce`, `enderecoEntrega`, `enderecoEntrega.bairro`, `enderecoEntrega.cep`, `enderecoEntrega.complemento`, `enderecoEntrega.cpfCnpj`, `enderecoEntrega.endereco`, `enderecoEntrega.enderecoNro`, `enderecoEntrega.fone`, `enderecoEntrega.ie`, `enderecoEntrega.municipio`, `enderecoEntrega.nomeDestinatario`, `enderecoEntrega.tipoPessoa`, `enderecoEntrega.uf`, `idContato`, `intermediador`, `intermediador.id`, `itens`, `itens.infoAdicional`, `itens.produto`, `itens.produto.id`, `itens.produto.tipo`, `itens.quantidade`, `itens.valorUnitario`, `listaPreco`, `listaPreco.id`, `naturezaOperacao`, `naturezaOperacao.id`, `numeroOrdemCompra`, `observacoes`, `observacoesInternas`, `pagamento`, `pagamento.formaRecebimento`, `pagamento.formaRecebimento.id`, `pagamento.meioPagamento`, `pagamento.meioPagamento.id`, `pagamento.parcelas`, `pagamento.parcelas.data`, `pagamento.parcelas.dias`, `pagamento.parcelas.formaRecebimento`, `pagamento.parcelas.formaRecebimento.id`, `pagamento.parcelas.meioPagamento`, `pagamento.parcelas.meioPagamento.id`, `pagamento.parcelas.observacoes`, `pagamento.parcelas.valor`, `pagamentosIntegrados`, `pagamentosIntegrados.cnpjIntermediador`, `pagamentosIntegrados.codigoAutorizacao`, `pagamentosIntegrados.codigoBandeira`, `pagamentosIntegrados.tipoPagamento`, `pagamentosIntegrados.valor`, `situacao`, `transportador`, `transportador.codigoRastreamento`, `transportador.formaEnvio`, `transportador.formaEnvio.id`, `transportador.formaFrete`, `transportador.formaFrete.id`, `transportador.fretePorConta`, `transportador.id`, `transportador.urlRastreamento`, `valorDesconto`, `valorFrete`, `valorOutrasDespesas`, `vendedor`, `vendedor.id`
- Produz: `id`, `numeroPedido`

- Arestas (como produtor):

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarSituacaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.CriarMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarContasPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarEstoquePedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ExcluirMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarContasPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarEstoquePedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ObterMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ObterPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.depositos.ListarDepositosAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.depositos.ObterDepositoAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `transportador.formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ObterFormaEnvioAction` via `transportador.formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `pagamento.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `pagamento.parcelas.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` via `pagamento.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` via `pagamento.parcelas.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.intermediadores.ListarIntermediadoresAction` via `intermediador.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.intermediadores.ObterIntermediadorAction` via `intermediador.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.CriarListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `ecommerce.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `itens.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `itens.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `itens.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` via `itens.quantidade` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `itens` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `deposito.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ListarSeparacaoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `ecommerce.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `vendedor.id` (0.7, naming-heuristic)




### GET /pedidos/{idPedido} — `tiny.v3.pedidos.ObterPedidoAction`

Obter pedido

- Consome: `idPedido`
- Produz: `cliente`, `cliente.celular`, `cliente.codigo`, `cliente.cpfCnpj`, `cliente.email`, `cliente.endereco`, `cliente.endereco.bairro`, `cliente.endereco.cep`, `cliente.endereco.complemento`, `cliente.endereco.endereco`, `cliente.endereco.municipio`, `cliente.endereco.numero`, `cliente.endereco.pais`, `cliente.endereco.uf`, `cliente.fantasia`, `cliente.id`, `cliente.inscricaoEstadual`, `cliente.nome`, `cliente.rg`, `cliente.telefone`, `cliente.tipoPessoa`, `data`, `dataEntrega`, `dataEnvio`, `dataFaturamento`, `dataPrevista`, `deposito`, `deposito.id`, `deposito.nome`, `ecommerce`, `ecommerce.canalVenda`, `ecommerce.id`, `ecommerce.nome`, `ecommerce.numeroPedidoCanalVenda`, `ecommerce.numeroPedidoEcommerce`, `enderecoEntrega`, `enderecoEntrega.bairro`, `enderecoEntrega.cep`, `enderecoEntrega.complemento`, `enderecoEntrega.cpfCnpj`, `enderecoEntrega.endereco`, `enderecoEntrega.inscricaoEstadual`, `enderecoEntrega.municipio`, `enderecoEntrega.nomeDestinatario`, `enderecoEntrega.numero`, `enderecoEntrega.pais`, `enderecoEntrega.telefone`, `enderecoEntrega.tipoPessoa`, `enderecoEntrega.uf`, `id`, `idNotaFiscal`, `intermediador`, `intermediador.cnpj`, `intermediador.cnpjPagamentoInstituicao`, `intermediador.id`, `intermediador.nome`, `itens`, `itens.infoAdicional`, `itens.produto.descricao`, `itens.produto.id`, `itens.produto.sku`, `itens.produto.tipo`, `itens.quantidade`, `itens.valorUnitario`, `listaPreco`, `listaPreco.acrescimoDesconto`, `listaPreco.id`, `listaPreco.nome`, `naturezaOperacao`, `naturezaOperacao.id`, `naturezaOperacao.nome`, `numeroOrdemCompra`, `numeroPedido`, `observacoes`, `observacoesInternas`, `origemPedido`, `pagamento`, `pagamento.condicaoPagamento`, `pagamento.formaRecebimento`, `pagamento.formaRecebimento.id`, `pagamento.formaRecebimento.nome`, `pagamento.meioPagamento`, `pagamento.meioPagamento.id`, `pagamento.meioPagamento.nome`, `pagamento.parcelas`, `pagamento.parcelas.data`, `pagamento.parcelas.dias`, `pagamento.parcelas.formaRecebimento`, `pagamento.parcelas.formaRecebimento.id`, `pagamento.parcelas.formaRecebimento.nome`, `pagamento.parcelas.meioPagamento`, `pagamento.parcelas.meioPagamento.id`, `pagamento.parcelas.meioPagamento.nome`, `pagamento.parcelas.observacoes`, `pagamento.parcelas.valor`, `pagamentosIntegrados`, `pagamentosIntegrados.cnpjIntermediador`, `pagamentosIntegrados.codigoAutorizacao`, `pagamentosIntegrados.codigoBandeira`, `pagamentosIntegrados.tipoPagamento`, `pagamentosIntegrados.valor`, `situacao`, `transportador`, `transportador.codigoRastreamento`, `transportador.formaEnvio`, `transportador.formaEnvio.id`, `transportador.formaEnvio.nome`, `transportador.formaFrete`, `transportador.formaFrete.id`, `transportador.formaFrete.nome`, `transportador.fretePorConta`, `transportador.id`, `transportador.nome`, `transportador.urlRastreamento`, `valorDesconto`, `valorFrete`, `valorOutrasDespesas`, `valorTotalPedido`, `valorTotalProdutos`, `vendedor`, `vendedor.id`, `vendedor.nome`

- Arestas (como produtor):

  - Produz: `vendedor.id` -> `tiny.v3.contatos.AtualizarContatoAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.CriarContatoAction` (0.85, schema-match)

  - Produz: `idDeposito` -> `tiny.v3.depositos.ObterDepositoAction` (0.6, embedding)

  - Produz: `deposito.id` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.85, schema-match)

  - Produz: `idFormaPagamento` -> `tiny.v3.formas-pagamento.ObterFormaPagamentoAction` (0.6, embedding)

  - Produz: `idFormaRecebimento` -> `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` (0.6, embedding)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.85, schema-match)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.85, schema-match)

  - Produz: `fretePorConta` -> `tiny.v3.ordem-compra.AtualizarOrdemCompraAction` (0.6, embedding)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `deposito.id` -> `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction` (0.85, schema-match)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.85, schema-match)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.infoAdicional` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.85, schema-match)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.parcelas.data` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.85, schema-match)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarSituacaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.CriarMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.85, schema-match)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarContasPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarEstoquePedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ExcluirMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens.quantidade` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.85, schema-match)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarContasPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarEstoquePedidoAction` (0.7, naming-heuristic)

  - Produz: `origemPedido` -> `tiny.v3.pedidos.ListarPedidosAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ObterMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `produtos.produto.tipo` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.6, embedding)

  - Produz: `produto.tipo` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `idPedido` (0.6, embedding)




### PUT /pedidos/{idPedido} — `tiny.v3.pedidos.AtualizarPedidoAction`

Atualizar pedido

- Consome: `dataEnvio`, `dataPrevista`, `idPedido`, `observacoes`, `observacoesInternas`, `pagamento`, `pagamento.parcelas`, `pagamento.parcelas.data`, `pagamento.parcelas.dias`, `pagamento.parcelas.formaRecebimento`, `pagamento.parcelas.formaRecebimento.id`, `pagamento.parcelas.meioPagamento`, `pagamento.parcelas.meioPagamento.id`, `pagamento.parcelas.observacoes`, `pagamento.parcelas.valor`, `pagamentosIntegrados`, `pagamentosIntegrados.cnpjIntermediador`, `pagamentosIntegrados.codigoAutorizacao`, `pagamentosIntegrados.codigoBandeira`, `pagamentosIntegrados.tipoPagamento`, `pagamentosIntegrados.valor`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `observacoes` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `pagamento.parcelas.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` via `pagamento.parcelas.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `pagamentosIntegrados.cnpjIntermediador` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `pagamento.parcelas.observacoes` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `observacoes` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `pagamento.parcelas.data` (0.85, schema-match)




### PUT /pedidos/{idPedido}/despacho — `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction`

Atualizar informações de rastreamento do pedido

- Consome: `codigoRastreamento`, `dataPrevista`, `formaEnvio`, `formaEnvio.id`, `formaFrete`, `formaFrete.id`, `fretePagoEmpresa`, `idContatoTransportadora`, `idPedido`, `observacoes`, `pesoBruto`, `pesoLiquido`, `urlRastreamento`, `volumes`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.expedicao.ObterAgrupamentoAction` via `formaEnvio.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ObterFormaEnvioAction` via `formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `pesoBruto` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `codigoRastreamento` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `pesoLiquido` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `formaEnvio.id` (0.85, schema-match)




### POST /pedidos/{idPedido}/estornar-contas — `tiny.v3.pedidos.EstornarContasPedidoAction`

Estornar contas do pedido

- Consome: `idPedido`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `idPedido` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)




### POST /pedidos/{idPedido}/estornar-estoque — `tiny.v3.pedidos.EstornarEstoquePedidoAction`

Estornar estoque do pedido

- Consome: `idPedido`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `idPedido` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)




### POST /pedidos/{idPedido}/gerar-nota-fiscal — `tiny.v3.pedidos.GerarNotaFiscalPedidoAction`

Gerar nota fiscal do pedido

- Consome: `idPedido`, `modelo`
- Produz: `id`, `numero`, `serie`

- Arestas (como produtor):

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.AtualizarSituacaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.CriarMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarContasPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarEstoquePedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ExcluirMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarContasPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarEstoquePedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ObterMarcadoresPedidoAction` (0.7, naming-heuristic)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ObterPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `idPedido` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)




### POST /pedidos/{idPedido}/gerar-ordem-producao — `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction`

Gerar ordem de produção do pedido

- Consome: `gerarOrdensRelacionadas`, `idPedido`, `itens`, `itens.idProduto`, `itens.quantidade`, `lancarEstoque`
- Produz: `itens`, `itens.descricao`, `itens.mensagem`, `itens.quantidade`, `itens.quantidadeGerada`

- Arestas (como produtor):

  - Produz: `itens.quantidade` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.pedidos.AtualizarMarcadoresPedidoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.pedidos.CriarMarcadoresPedidoAction` (0.6, embedding)

  - Produz: `itens.quantidade` -> `tiny.v3.pedidos.CriarPedidoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `itens` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `itens.idProduto` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `itens.idProduto` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `itens.quantidade` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `itens.quantidade` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `itens.quantidade` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `itens.quantidade` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListaCustosProdutoAction` via `itens` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `itens.idProduto` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `itens.quantidade` (0.85, schema-match)




### PUT /pedidos/{idPedido}/itens — `tiny.v3.pedidos.AtualizarItensPedidoAction`

Atualizar itens do pedido

- Consome: `idPedido`, `itens`, `itens.infoAdicional`, `itens.produto`, `itens.produto.id`, `itens.produto.tipo`, `itens.quantidade`, `itens.valorUnitario`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `itens.produto.tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `itens.quantidade` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `itens.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `itens.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `itens.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` via `itens.quantidade` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `itens.infoAdicional` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListaCustosProdutoAction` via `itens.produto` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `itens.infoAdicional` (0.85, schema-match)




### POST /pedidos/{idPedido}/lancar-contas — `tiny.v3.pedidos.LancarContasPedidoAction`

Lançar contas do pedido

- Consome: `idPedido`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `idPedido` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)




### POST /pedidos/{idPedido}/lancar-estoque — `tiny.v3.pedidos.LancarEstoquePedidoAction`

Lançar estoque do pedido

- Consome: `idPedido`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `idPedido` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)




### DELETE /pedidos/{idPedido}/marcadores — `tiny.v3.pedidos.ExcluirMarcadoresPedidoAction`

Excluir marcadores do pedido

- Consome: `idPedido`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `idPedido` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)




### GET /pedidos/{idPedido}/marcadores — `tiny.v3.pedidos.ObterMarcadoresPedidoAction`

Obter marcadores do pedido

- Consome: `idPedido`
- Produz: `descricao`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.notas.CriarMarcadoresNotaFiscalAction` (0.6, embedding)

  - Produz: `pesoLiquido` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.pedidos.AtualizarMarcadoresPedidoAction` (0.6, embedding)

  - Produz: `observacoes` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.pedidos.CriarMarcadoresPedidoAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarContasPedidoAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.EstornarEstoquePedidoAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ExcluirMarcadoresPedidoAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarContasPedidoAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.LancarEstoquePedidoAction` (0.6, embedding)

  - Produz: `idPedido` -> `tiny.v3.pedidos.ObterPedidoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)




### POST /pedidos/{idPedido}/marcadores — `tiny.v3.pedidos.CriarMarcadoresPedidoAction`

Criar marcadores do pedido

- Consome: `descricao`, `idPedido`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `descricao` (0.6, embedding)




### PUT /pedidos/{idPedido}/marcadores — `tiny.v3.pedidos.AtualizarMarcadoresPedidoAction`

Atualizar marcadores do pedido

- Consome: `descricao`, `idPedido`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `descricao` (0.6, embedding)




### PUT /pedidos/{idPedido}/situacao — `tiny.v3.pedidos.AtualizarSituacaoPedidoAction`

Atualizar situação do pedido

- Consome: `idPedido`, `situacao`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.expedicao.ObterAgrupamentoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.CriarPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.GerarNotaFiscalPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idPedido` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ListarSeparacaoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `situacao` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.pedidos.AtualizarPedidoAction (observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.pedidos.CriarPedidoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.pedidos.CriarPedidoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.pedidos.CriarPedidoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.expedicao.AdicionarOrigensAgrupamentoAction (idsPedidos; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.expedicao.CriarAgrupamentoAction (idsPedidos; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.pedidos.CriarPedidoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.pedidos.CriarPedidoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.pedidos.AtualizarPedidoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.pedidos.CriarPedidoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.pedidos.CriarPedidoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.pedidos.AtualizarPedidoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.pedidos.CriarPedidoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.pedidos.CriarPedidoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.intermediadores.ListarIntermediadoresAction -> tiny.v3.pedidos.CriarPedidoAction (intermediador.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.intermediadores.ObterIntermediadorAction -> tiny.v3.pedidos.CriarPedidoAction (intermediador.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.pedidos.CriarPedidoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.pedidos.CriarPedidoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.pedidos.CriarPedidoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (pesoBruto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (codigoRastreamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.AtualizarPedidoAction (pagamentosIntegrados.cnpjIntermediador; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.CriarPedidoAction (ecommerce.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.pedidos.AtualizarPedidoAction (pagamento.parcelas.observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.pedidos.CriarPedidoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.AtualizarMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.AtualizarPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.CriarMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.EstornarContasPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.ExcluirMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.GerarNotaFiscalPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.LancarContasPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.ObterMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.ObterPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.AtualizarMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.AtualizarPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.CriarMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.EstornarContasPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.ExcluirMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.LancarContasPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.ObterMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.ObterPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarOrdemProducaoPedidoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.quantidade; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarOrdemProducaoPedidoAction -> tiny.v3.pedidos.AtualizarMarcadoresPedidoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarOrdemProducaoPedidoAction -> tiny.v3.pedidos.CriarMarcadoresPedidoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarOrdemProducaoPedidoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.quantidade; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (transportador.fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (transportador.fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.AtualizarMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.AtualizarPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.CriarMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.CriarPedidoAction (itens; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.EstornarContasPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.ExcluirMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.GerarNotaFiscalPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.LancarContasPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.ObterMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.ObterPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.notas.CriarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (pesoLiquido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.AtualizarMarcadoresPedidoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.AtualizarPedidoAction (observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.CriarMarcadoresPedidoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.EstornarContasPedidoAction (idPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.ExcluirMarcadoresPedidoAction (idPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.GerarNotaFiscalPedidoAction (idPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.LancarContasPedidoAction (idPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.ObterPedidoAction (idPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.depositos.ObterDepositoAction (idDeposito; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.formas-pagamento.ObterFormaPagamentoAction (idFormaPagamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.formas-recebimento.ObterFormaRecebimentoAction (idFormaRecebimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.infoAdicional; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.AtualizarMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.AtualizarPedidoAction (pagamento.parcelas.data; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.CriarMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.CriarPedidoAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.EstornarContasPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.ExcluirMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.GerarNotaFiscalPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.LancarContasPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.ListarPedidosAction (origemPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.ObterMarcadoresPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.AtualizarMarcadoresPedidoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.CriarMarcadoresPedidoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListaCustosProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.pedidos.CriarPedidoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.pedidos.ListarPedidosAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.infoAdicional; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.CriarPedidoAction (ecommerce.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.ListarPedidosAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.pedidos.CriarPedidoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.pedidos.ListarPedidosAction (idVendedor; naming-heuristic 0.7) — pendente validacao dinamica



