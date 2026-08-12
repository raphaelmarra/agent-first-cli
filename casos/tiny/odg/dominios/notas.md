# Dominio: notas

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.expedicao.ListarAgrupamentosAction`, `tiny.v3.expedicao.ObterAgrupamentoAction`, `tiny.v3.formas-envio.ListarFormasEnvioAction`, `tiny.v3.formas-envio.ObterFormaEnvioAction`, `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction`, `tiny.v3.pedidos.ObterMarcadoresPedidoAction`, `tiny.v3.produtos.CriarProdutoAction`, `tiny.v3.separacao.ObterSeparacaoAction`, `tiny.v3.vendedores.ListarVendedoresAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.contas-receber.ListarContasReceberAction`, `tiny.v3.contatos.AtualizarContatoAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.estoque.AtualizarProdutoEstoqueAction`, `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction`, `tiny.v3.formas-pagamento.ObterFormaPagamentoAction`, `tiny.v3.intermediadores.ObterIntermediadorAction`, `tiny.v3.listas-precos.AtualizarListaDePrecosAction`, `tiny.v3.listas-precos.CriarListaDePrecosAction`, `tiny.v3.marcas.AtualizarMarcaAction`, `tiny.v3.marcas.CriarMarcaAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.ordem-compra.AtualizarOrdemCompraAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction`, `tiny.v3.pedidos.AtualizarItensPedidoAction`, `tiny.v3.pedidos.AtualizarPedidoAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction`, `tiny.v3.produtos.AdicionarAnexosProdutoAction`, `tiny.v3.produtos.AtualizarAnexosProdutoAction`, `tiny.v3.produtos.AtualizarProdutoFabricadoAction`, `tiny.v3.produtos.AtualizarProdutoKitAction`, `tiny.v3.produtos.DeletarAnexoProdutoAction`, `tiny.v3.produtos.ObterAnexosProdutoAction`, `tiny.v3.produtos.ObterProdutoAction`, `tiny.v3.produtos.ObterTagsProdutoAction`.

## Endpoints

### GET /notas — `tiny.v3.notas.ListarNotasFiscaisAction`

Listar notas fiscais

- Consome: `cpfCnpj`, `dataFinal`, `dataInicial`, `idFormaEnvio`, `idVenda`, `idVendedor`, `limit`, `marcadores`, `numero`, `numeroPedidoEcommerce`, `offset`, `orderBy`, `situacao`, `tipo`
- Produz: `itens`, `itens.chaveAcesso`, `itens.cliente`, `itens.cliente.celular`, `itens.cliente.codigo`, `itens.cliente.cpfCnpj`, `itens.cliente.email`, `itens.cliente.endereco`, `itens.cliente.endereco.bairro`, `itens.cliente.endereco.cep`, `itens.cliente.endereco.complemento`, `itens.cliente.endereco.endereco`, `itens.cliente.endereco.municipio`, `itens.cliente.endereco.numero`, `itens.cliente.endereco.pais`, `itens.cliente.endereco.uf`, `itens.cliente.fantasia`, `itens.cliente.id`, `itens.cliente.inscricaoEstadual`, `itens.cliente.nome`, `itens.cliente.rg`, `itens.cliente.telefone`, `itens.cliente.tipoPessoa`, `itens.codigoRastreamento`, `itens.dataEmissao`, `itens.dataPrevista`, `itens.ecommerce`, `itens.ecommerce.canalVenda`, `itens.ecommerce.id`, `itens.ecommerce.nome`, `itens.ecommerce.numeroPedidoCanalVenda`, `itens.ecommerce.numeroPedidoEcommerce`, `itens.enderecoEntrega`, `itens.enderecoEntrega.bairro`, `itens.enderecoEntrega.cep`, `itens.enderecoEntrega.complemento`, `itens.enderecoEntrega.cpfCnpj`, `itens.enderecoEntrega.endereco`, `itens.enderecoEntrega.inscricaoEstadual`, `itens.enderecoEntrega.municipio`, `itens.enderecoEntrega.nomeDestinatario`, `itens.enderecoEntrega.numero`, `itens.enderecoEntrega.pais`, `itens.enderecoEntrega.telefone`, `itens.enderecoEntrega.tipoPessoa`, `itens.enderecoEntrega.uf`, `itens.fretePorConta`, `itens.id`, `itens.idFormaEnvio`, `itens.idFormaFrete`, `itens.numero`, `itens.origem`, `itens.origem.id`, `itens.origem.tipo`, `itens.pesoBruto`, `itens.pesoLiquido`, `itens.qtdVolumes`, `itens.serie`, `itens.situacao`, `itens.tipo`, `itens.urlRastreamento`, `itens.valor`, `itens.valorFrete`, `itens.valorProdutos`, `itens.vendedor`, `itens.vendedor.id`, `itens.vendedor.nome`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `idNota` -> `tiny.v3.contas-receber.ListarContasReceberAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.contatos.ListarContatosContatoAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.AutorizarNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `serieNota` -> `tiny.v3.notas.CancelarXmlNotaFiscalAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.CriarMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ExcluirMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.LancarContasNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.LancarEstoqueNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterItemNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterLinkNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterXmlNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `itens.valor` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `idFormaEnvio` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ObterFormaEnvioAction` via `idFormaEnvio` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `idVendedor` (0.7, naming-heuristic)




### POST /notas/nota-fiscal-consumidor/xml — `tiny.v3.notas.IncluirXmlNotaFiscalConsumidorAction`

Incluir nota fiscal de consumidor por XML

- Consome: `lancarContas`, `lancarEstoque`, `numeroPedido`, `xml`
- Produz: `idNota`

- Arestas (como produtor):

  - Produz: `idNota` -> `tiny.v3.notas.AutorizarNotaFiscalAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `xml` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.CancelarXmlNotaFiscalAction` via `xml` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `numeroPedido` (0.6, embedding)




### POST /notas/xml — `tiny.v3.notas.IncluirXmlNotaFiscalAction`

Incluir nota fiscal por XML

- Consome: `lancarContas`, `lancarEstoque`, `numeroPedido`, `xml`
- Produz: `idNota`

- Arestas (como produtor):

  - Produz: `idNota` -> `tiny.v3.notas.AutorizarNotaFiscalAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `xml` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.CancelarXmlNotaFiscalAction` via `xml` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `numeroPedido` (0.6, embedding)




### POST /notas/xml/cancelar — `tiny.v3.notas.CancelarXmlNotaFiscalAction`

Cancelar nota fiscal

- Consome: `estornarContas`, `estornarEstoque`, `modeloNota`, `numeroNota`, `serieNota`, `xml`
- Produz: `estornarContas`, `estornarEstoque`, `modeloNota`, `numeroNota`, `serieNota`, `xml`

- Arestas (como produtor):

  - Produz: `xml` -> `tiny.v3.notas.IncluirXmlNotaFiscalAction` (0.6, embedding)

  - Produz: `xml` -> `tiny.v3.notas.IncluirXmlNotaFiscalConsumidorAction` (0.6, embedding)

  - Produz: `xml` -> `tiny.v3.notas.IncluirXmlNotaFiscalFornecedorAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `xml` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `serieNota` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `serieNota` (0.6, embedding)




### POST /notas/xml/fornecedor — `tiny.v3.notas.IncluirXmlNotaFiscalFornecedorAction`

Incluir nota fiscal de fornecedor por XML

- Consome: `lancarContas`, `lancarEstoque`, `numeroPedido`, `xml`
- Produz: `idNota`

- Arestas (como produtor):

  - Produz: `idNota` -> `tiny.v3.notas.AutorizarNotaFiscalAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `xml` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.CancelarXmlNotaFiscalAction` via `xml` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `numeroPedido` (0.6, embedding)




### GET /notas/{idNota} — `tiny.v3.notas.ObterNotaFiscalAction`

Obter nota fiscal

- Consome: `idNota`
- Produz: `baseIcms`, `baseIcmsSt`, `chaveAcesso`, `cliente`, `cliente.celular`, `cliente.codigo`, `cliente.cpfCnpj`, `cliente.email`, `cliente.endereco`, `cliente.endereco.bairro`, `cliente.endereco.cep`, `cliente.endereco.complemento`, `cliente.endereco.endereco`, `cliente.endereco.municipio`, `cliente.endereco.numero`, `cliente.endereco.pais`, `cliente.endereco.uf`, `cliente.fantasia`, `cliente.id`, `cliente.inscricaoEstadual`, `cliente.nome`, `cliente.rg`, `cliente.telefone`, `cliente.tipoPessoa`, `codigoRastreamento`, `condicaoPagamento`, `dataEmissao`, `dataInclusao`, `dataPrevista`, `ecommerce`, `ecommerce.canalVenda`, `ecommerce.id`, `ecommerce.nome`, `ecommerce.numeroPedidoCanalVenda`, `ecommerce.numeroPedidoEcommerce`, `enderecoEntrega`, `enderecoEntrega.bairro`, `enderecoEntrega.cep`, `enderecoEntrega.complemento`, `enderecoEntrega.cpfCnpj`, `enderecoEntrega.endereco`, `enderecoEntrega.inscricaoEstadual`, `enderecoEntrega.municipio`, `enderecoEntrega.nomeDestinatario`, `enderecoEntrega.numero`, `enderecoEntrega.pais`, `enderecoEntrega.telefone`, `enderecoEntrega.tipoPessoa`, `enderecoEntrega.uf`, `finalidade`, `fretePorConta`, `id`, `idFormaEnvio`, `idFormaFrete`, `idFormaPagamento`, `idIntermediador`, `idMeioPagamento`, `idNaturezaOperacao`, `itens`, `itens.cfop`, `itens.codigo`, `itens.descricao`, `itens.idItem`, `itens.idProduto`, `itens.naturezaOperacao`, `itens.ncm`, `itens.quantidade`, `itens.unidade`, `itens.valorTotal`, `itens.valorUnitario`, `marcadores`, `marcadores.cor`, `marcadores.descricao`, `numero`, `observacoes`, `origem`, `origem.id`, `origem.tipo`, `pagamentosIntegrados`, `pagamentosIntegrados.cnpjIntermediador`, `pagamentosIntegrados.codigoAutorizacao`, `pagamentosIntegrados.codigoBandeira`, `pagamentosIntegrados.tipoPagamento`, `pagamentosIntegrados.valor`, `parcelas`, `parcelas.data`, `parcelas.dias`, `parcelas.idFormaPagamento`, `parcelas.idMeioPagamento`, `parcelas.observacoes`, `parcelas.valor`, `percentualICMSPartilhaDestino`, `pesoBruto`, `pesoLiquido`, `qtdVolumes`, `regimeTributario`, `serie`, `situacao`, `tipo`, `tipoNotaCredito`, `tipoNotaDebito`, `transportador`, `transportador.cpfCnpj`, `transportador.endereco`, `transportador.ie`, `transportador.municipio`, `transportador.nome`, `transportador.uf`, `urlRastreamento`, `valor`, `valorBaseDiferimento`, `valorDesconto`, `valorFaturado`, `valorFrete`, `valorIPIDevolvido`, `valorIcms`, `valorIcmsSt`, `valorIpi`, `valorIssqn`, `valorNotaComImpostos`, `valorOutras`, `valorProdutos`, `valorSeguro`, `valorServicos`, `valorTotalBCIBSCBS`, `valorTotalCBS`, `valorTotalIBSUF`, `valorTotalICMSFCPDestino`, `vendedor`, `vendedor.id`, `vendedor.nome`

- Arestas (como produtor):

  - Produz: `idNota` -> `tiny.v3.contas-receber.ListarContasReceberAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.AtualizarContatoAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.CriarContatoAction` (0.85, schema-match)

  - Produz: `tipo` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.6, embedding)

  - Produz: `idFormaPagamento` -> `tiny.v3.formas-pagamento.ObterFormaPagamentoAction` (0.6, embedding)

  - Produz: `idIntermediador` -> `tiny.v3.intermediadores.ObterIntermediadorAction` (0.6, embedding)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.85, schema-match)

  - Produz: `itens.idProduto` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.85, schema-match)

  - Produz: `descricao` -> `tiny.v3.marcas.AtualizarMarcaAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.marcas.CriarMarcaAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.AutorizarNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `serieNota` -> `tiny.v3.notas.CancelarXmlNotaFiscalAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.CriarMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ExcluirMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.LancarContasNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.LancarEstoqueNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.notas.ListarNotasFiscaisAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.ObterItemNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterLinkNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterXmlNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `itens.quantidade` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.85, schema-match)

  - Produz: `itens.quantidade` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.85, schema-match)

  - Produz: `parcelas.dias` -> `tiny.v3.ordem-compra.AtualizarOrdemCompraAction` (0.85, schema-match)

  - Produz: `parcelas.dias` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `marcadores.descricao` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `marcadores.descricao` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `codigoRastreamento` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.6, embedding)

  - Produz: `itens.quantidade` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.85, schema-match)

  - Produz: `pagamentosIntegrados.cnpjIntermediador` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.85, schema-match)

  - Produz: `ecommerce.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.85, schema-match)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.85, schema-match)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




### PUT /notas/{idNota}/despacho — `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction`

Atualizar informações de rastreamento da nota fiscal

- Consome: `codigoRastreamento`, `formaEnvio`, `formaEnvio.id`, `formaFrete`, `formaFrete.id`, `fretePagoEmpresa`, `idContatoTransportadora`, `idNota`, `pesoBruto`, `pesoLiquido`, `urlRastreamento`, `volumes`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `codigoRastreamento` (0.6, embedding)

  - Consumido de: `tiny.v3.expedicao.ListarAgrupamentosAction` via `formaEnvio.id` (0.6, embedding)

  - Consumido de: `tiny.v3.expedicao.ObterAgrupamentoAction` via `formaEnvio.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ObterFormaEnvioAction` via `formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `formaEnvio.id` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `formaEnvio.id` (0.85, schema-match)




### POST /notas/{idNota}/emitir — `tiny.v3.notas.AutorizarNotaFiscalAction`

Autorizar nota fiscal

- Consome: `enviarEmail`, `idNota`
- Produz: `chaveAcesso`, `id`, `linkAcesso`, `situacao`, `xml`

- Arestas (como produtor):

  - Produz: `idNota` -> `tiny.v3.contas-receber.ListarContasReceberAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `xml` -> `tiny.v3.notas.CancelarXmlNotaFiscalAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.CriarMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ExcluirMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `xml` -> `tiny.v3.notas.IncluirXmlNotaFiscalAction` (0.6, embedding)

  - Produz: `xml` -> `tiny.v3.notas.IncluirXmlNotaFiscalConsumidorAction` (0.6, embedding)

  - Produz: `xml` -> `tiny.v3.notas.IncluirXmlNotaFiscalFornecedorAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.LancarContasNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.LancarEstoqueNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.notas.ListarNotasFiscaisAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.ObterItemNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterLinkNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterXmlNotaFiscalAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.IncluirXmlNotaFiscalAction` via `idNota` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.IncluirXmlNotaFiscalConsumidorAction` via `idNota` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.IncluirXmlNotaFiscalFornecedorAction` via `idNota` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




### GET /notas/{idNota}/itens/{idItem} — `tiny.v3.notas.ObterItemNotaFiscalAction`

Obter item da nota fiscal

- Consome: `idNota`
- Produz: `cfop`, `codigo`, `cofins`, `cofins.valorImposto`, `descricao`, `gtin`, `gtinEmbalagem`, `ibsCbsIs`, `ibsCbsIs.cClassTribIbsCbs`, `ibsCbsIs.cstIbsCbs`, `ibsCbsIs.valorImpostoCbs`, `ibsCbsIs.valorImpostoIbsUf`, `icms`, `icms.valorImposto`, `id`, `idProduto`, `infoAdicional`, `ipi`, `ipi.valorImposto`, `naturezaOperacao`, `ncm`, `numeroItemPedidoCompra`, `numeroPedidoCompra`, `obs`, `origem`, `pesoBruto`, `pesoLiq`, `pis`, `pis.valorImposto`, `quantidade`, `simples`, `simples.valorImposto`, `tipo`, `unidade`, `valorFrete`, `valorTotal`, `valorTotalComImpostos`, `valorUnitario`

- Arestas (como produtor):

  - Produz: `idNota` -> `tiny.v3.contas-receber.ListarContasReceberAction` (0.7, naming-heuristic)

  - Produz: `descricao` -> `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.marcas.AtualizarMarcaAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.marcas.CriarMarcaAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.AutorizarNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.CriarMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ExcluirMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `numeroPedido` -> `tiny.v3.notas.IncluirXmlNotaFiscalAction` (0.6, embedding)

  - Produz: `numeroPedido` -> `tiny.v3.notas.IncluirXmlNotaFiscalConsumidorAction` (0.6, embedding)

  - Produz: `numeroPedido` -> `tiny.v3.notas.IncluirXmlNotaFiscalFornecedorAction` (0.6, embedding)

  - Produz: `idNota` -> `tiny.v3.notas.LancarContasNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.LancarEstoqueNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterLinkNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterMarcadoresNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idNota` -> `tiny.v3.notas.ObterXmlNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `pesoBruto` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.6, embedding)

  - Produz: `itens.produto.tipo` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.6, embedding)

  - Produz: `itens.idProduto` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.produtos.AdicionarAnexosProdutoAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.produtos.AtualizarAnexosProdutoAction` (0.6, embedding)

  - Produz: `produtos.produto.tipo` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.6, embedding)

  - Produz: `produto.tipo` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.produtos.DeletarAnexoProdutoAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterAnexosProdutoAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterProdutoAction` (0.6, embedding)

  - Produz: `idProduto` -> `tiny.v3.produtos.ObterTagsProdutoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




### POST /notas/{idNota}/lancar-contas — `tiny.v3.notas.LancarContasNotaFiscalAction`

Lançar contas da nota fiscal

- Consome: `idNota`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




### POST /notas/{idNota}/lancar-estoque — `tiny.v3.notas.LancarEstoqueNotaFiscalAction`

Lançar estoque da nota fiscal

- Consome: `idNota`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




### GET /notas/{idNota}/link — `tiny.v3.notas.ObterLinkNotaFiscalAction`

Obter link da nota fiscal

- Consome: `idNota`
- Produz: `link`


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




### DELETE /notas/{idNota}/marcadores — `tiny.v3.notas.ExcluirMarcadoresNotaFiscalAction`

Excluir marcadores da nota fiscal

- Consome: `idNota`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




### GET /notas/{idNota}/marcadores — `tiny.v3.notas.ObterMarcadoresNotaFiscalAction`

Obter marcadores da nota fiscal

- Consome: `idNota`
- Produz: `descricao`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.marcas.AtualizarMarcaAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.notas.CriarMarcadoresNotaFiscalAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




### POST /notas/{idNota}/marcadores — `tiny.v3.notas.CriarMarcadoresNotaFiscalAction`

Criar marcadores da nota fiscal

- Consome: `descricao`, `idNota`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterMarcadoresNotaFiscalAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `descricao` (0.6, embedding)




### PUT /notas/{idNota}/marcadores — `tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction`

Atualizar marcadores da nota fiscal

- Consome: `descricao`, `idNota`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterMarcadoresNotaFiscalAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `descricao` (0.6, embedding)




### GET /notas/{idNota}/xml — `tiny.v3.notas.ObterXmlNotaFiscalAction`

Obter XML da nota fiscal

- Consome: `idNota`
- Produz: `xmlCancelamento`, `xmlNfe`


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (codigoRastreamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.CriarAgrupamentoAction -> tiny.v3.expedicao.AdicionarOrigensAgrupamentoAction (idsNotasFiscais; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.notas.ListarNotasFiscaisAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.notas.ListarNotasFiscaisAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.contas-receber.ListarContasReceberAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.CancelarXmlNotaFiscalAction (xml; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.CriarMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.ExcluirMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.IncluirXmlNotaFiscalAction (xml; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.IncluirXmlNotaFiscalConsumidorAction (xml; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.IncluirXmlNotaFiscalFornecedorAction (xml; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.LancarContasNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.LancarEstoqueNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.ListarNotasFiscaisAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.ObterItemNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.ObterLinkNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.ObterMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.ObterNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.ObterXmlNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.CancelarXmlNotaFiscalAction -> tiny.v3.notas.IncluirXmlNotaFiscalAction (xml; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.CancelarXmlNotaFiscalAction -> tiny.v3.notas.IncluirXmlNotaFiscalConsumidorAction (xml; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.CancelarXmlNotaFiscalAction -> tiny.v3.notas.IncluirXmlNotaFiscalFornecedorAction (xml; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.IncluirXmlNotaFiscalAction -> tiny.v3.notas.AutorizarNotaFiscalAction (idNota; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.IncluirXmlNotaFiscalConsumidorAction -> tiny.v3.notas.AutorizarNotaFiscalAction (idNota; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.IncluirXmlNotaFiscalFornecedorAction -> tiny.v3.notas.AutorizarNotaFiscalAction (idNota; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.contas-receber.ListarContasReceberAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.contatos.ListarContatosContatoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.AutorizarNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.CancelarXmlNotaFiscalAction (serieNota; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.CriarMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.ExcluirMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.LancarContasNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.LancarEstoqueNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.ObterItemNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.ObterLinkNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.ObterMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.ObterNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.ObterXmlNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.valor; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.contas-receber.ListarContasReceberAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.marcas.AtualizarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.marcas.CriarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.AutorizarNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.CriarMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.ExcluirMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.IncluirXmlNotaFiscalAction (numeroPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.IncluirXmlNotaFiscalConsumidorAction (numeroPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.IncluirXmlNotaFiscalFornecedorAction (numeroPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.LancarContasNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.LancarEstoqueNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.ObterLinkNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.ObterMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.ObterNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.ObterXmlNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (pesoBruto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.AdicionarAnexosProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.AtualizarAnexosProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.DeletarAnexoProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterMarcadoresNotaFiscalAction -> tiny.v3.marcas.AtualizarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterMarcadoresNotaFiscalAction -> tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterMarcadoresNotaFiscalAction -> tiny.v3.notas.CriarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.contas-receber.ListarContasReceberAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.formas-pagamento.ObterFormaPagamentoAction (idFormaPagamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.intermediadores.ObterIntermediadorAction (idIntermediador; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.idProduto; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.idProduto; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.marcas.AtualizarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.marcas.CriarMarcaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.AutorizarNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.CancelarXmlNotaFiscalAction (serieNota; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.CriarMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.ExcluirMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.LancarContasNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.LancarEstoqueNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.ListarNotasFiscaisAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.ObterItemNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.ObterLinkNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.ObterMarcadoresNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.ObterXmlNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (parcelas.dias; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (parcelas.dias; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (marcadores.descricao; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (marcadores.descricao; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (codigoRastreamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.AtualizarPedidoAction (pagamentosIntegrados.cnpjIntermediador; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.CriarPedidoAction (ecommerce.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.idProduto; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.produtos.ObterAnexosProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.produtos.ObterProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.produtos.ObterTagsProdutoAction (idProduto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.notas.CriarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.notas.AtualizarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.notas.CriarMarcadoresNotaFiscalAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.notas.ListarNotasFiscaisAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.notas.ListarNotasFiscaisAction (idVendedor; naming-heuristic 0.7) — pendente validacao dinamica



