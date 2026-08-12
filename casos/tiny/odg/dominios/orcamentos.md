# Dominio: orcamentos

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contas-pagar.ObterContaPagarAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.contatos.ObterContatoContatoAction`, `tiny.v3.estoque.AtualizarProdutoEstoqueAction`, `tiny.v3.formas-envio.ListarFormasEnvioAction`, `tiny.v3.formas-envio.ObterFormaEnvioAction`, `tiny.v3.listas-precos.CriarListaDePrecosAction`, `tiny.v3.listas-precos.ListarListasDePrecosAction`, `tiny.v3.listas-precos.ObterListaDePrecosAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.ordem-compra.ListarOrdensCompraAction`, `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction`, `tiny.v3.ordem-compra.ObterOrdemCompraAction`, `tiny.v3.ordem-servico.ListarOrdemServicoAction`, `tiny.v3.ordem-servico.ObterOrdemServicoAction`, `tiny.v3.pedidos.ListarPedidosAction`, `tiny.v3.pedidos.ObterPedidoAction`, `tiny.v3.produtos.AdicionarAnexosProdutoAction`, `tiny.v3.produtos.AtualizarAnexosProdutoAction`, `tiny.v3.produtos.CriarProdutoAction`, `tiny.v3.produtos.CriarProdutoVariacaoAction`, `tiny.v3.produtos.ListarProdutosAction`, `tiny.v3.produtos.ObterAnexosProdutoAction`, `tiny.v3.produtos.ObterProdutoAction`, `tiny.v3.produtos.ObterProdutoFabricadoAction`, `tiny.v3.produtos.ObterProdutoKitAction`, `tiny.v3.produtos.ObterTagsProdutoAction`, `tiny.v3.separacao.ObterSeparacaoAction`, `tiny.v3.vendedores.ListarVendedoresAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.contas-pagar.CriarContaPagarAction`, `tiny.v3.contas-receber.CriarContaReceberAction`, `tiny.v3.contatos.AtualizarContatoAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.pedidos.AtualizarItensPedidoAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction`, `tiny.v3.produtos.AtualizarProdutoFabricadoAction`, `tiny.v3.produtos.AtualizarProdutoKitAction`.

## Endpoints

### GET /orcamentos — `tiny.v3.orcamentos.ListarOrcamentosAction`

Listar orçamentos (propostas comerciais)

- Consome: `consulta`, `dataFim`, `dataInicio`, `idVendedor`, `limit`, `offset`, `situacao`
- Produz: `itens`, `itens.contato.id`, `itens.data`, `itens.dataProximoContato`, `itens.id`, `itens.nomeModelo`, `itens.numeroProposta`, `itens.situacao`, `itens.valorTotal`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `itens` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ObterOrcamentoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `idVendedor` (0.7, naming-heuristic)




### POST /orcamentos — `tiny.v3.orcamentos.CriarOrcamentoAction`

Criar orçamentos (propostas comerciais)

- Consome: `anexo.url`, `assinatura`, `assinatura.responsavel`, `assinatura.saudacao`, `condicoesComerciais`, `condicoesComerciais.parcelas`, `condicoesComerciais.parcelas.condicao`, `condicoesComerciais.parcelas.dias`, `condicoesComerciais.parcelas.obs`, `condicoesComerciais.textoLivre`, `condicoesComerciais.tipo`, `condicoesGerais`, `condicoesGerais.dataPrevistaEntrega`, `condicoesGerais.descricaoPrazoEntrega`, `condicoesGerais.validade`, `contato.id`, `data`, `dataProximoContato`, `enderecoAlternativo`, `enderecoAlternativo.bairro`, `enderecoAlternativo.cep`, `enderecoAlternativo.complemento`, `enderecoAlternativo.cpfCnpj`, `enderecoAlternativo.endereco`, `enderecoAlternativo.enderecoNro`, `enderecoAlternativo.fone`, `enderecoAlternativo.idOrigem`, `enderecoAlternativo.ie`, `enderecoAlternativo.municipio`, `enderecoAlternativo.nomeDestinatario`, `enderecoAlternativo.tipo`, `enderecoAlternativo.tipoPessoa`, `enderecoAlternativo.uf`, `extras`, `extras.desconto`, `extras.descricao`, `extras.frete`, `extras.pesoBruto`, `extras.pesoLiq`, `extras.total`, `introducao`, `itens`, `itens.descrComplementarOrc`, `itens.prazoDisponibilidade`, `itens.produto`, `itens.produto.id`, `itens.quantidade`, `itens.valorUnitario`, `listaPreco`, `listaPreco.id`, `naturezaOperacao`, `naturezaOperacao.id`, `observacao`, `transportador`, `transportador.codigoRastreamento`, `transportador.formaEnvio`, `transportador.formaEnvio.id`, `transportador.formaFrete`, `transportador.formaFrete.id`, `transportador.fretePorConta`, `transportador.id`, `transportador.urlRastreamento`, `vendedor`, `vendedor.id`
- Produz: `id`, `numeroProposta`

- Arestas (como produtor):

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ObterOrcamentoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `transportador.formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ObterFormaEnvioAction` via `transportador.formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.CriarListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `itens.quantidade` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` via `vendedor.id` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `assinatura.responsavel` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarOrcamentosAction` via `itens` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `assinatura.responsavel` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `transportador.fretePorConta` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `itens.produto.id` (0.85, schema-match)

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

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `itens.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `vendedor.id` (0.7, naming-heuristic)




### GET /orcamentos/modelos — `tiny.v3.orcamentos.ListarModelosOrcamentoAction`

Listar modelos de orçamentos

- Consome: —
- Produz: `assinatura`, `assinatura.responsavel`, `assinatura.saudacao`, `condicoesComerciais`, `condicoesComerciais.parcelas`, `condicoesComerciais.parcelas.condicao`, `condicoesComerciais.parcelas.dias`, `condicoesComerciais.parcelas.obs`, `condicoesComerciais.textoLivre`, `condicoesComerciais.tipo`, `condicoesGerais`, `condicoesGerais.dataPrevistaEntrega`, `condicoesGerais.descricaoPrazoEntrega`, `condicoesGerais.validade`, `contato.id`, `data`, `dataProximoContato`, `enderecoAlternativo`, `enderecoAlternativo.bairro`, `enderecoAlternativo.cep`, `enderecoAlternativo.complemento`, `enderecoAlternativo.cpfCnpj`, `enderecoAlternativo.endereco`, `enderecoAlternativo.enderecoNro`, `enderecoAlternativo.fone`, `enderecoAlternativo.idOrigem`, `enderecoAlternativo.ie`, `enderecoAlternativo.municipio`, `enderecoAlternativo.nomeDestinatario`, `enderecoAlternativo.tipo`, `enderecoAlternativo.tipoPessoa`, `enderecoAlternativo.uf`, `extras`, `extras.desconto`, `extras.descricao`, `extras.frete`, `extras.pesoBruto`, `extras.pesoLiq`, `extras.total`, `id`, `introducao`, `itens`, `itens.descrComplementarOrc`, `itens.prazoDisponibilidade`, `itens.produto`, `itens.produto.descricao`, `itens.produto.id`, `itens.produto.sku`, `itens.produto.tipo`, `itens.quantidade`, `itens.valorUnitario`, `listaPreco`, `listaPreco.id`, `naturezaOperacao`, `naturezaOperacao.id`, `nomeModelo`, `numeroProposta`, `observacao`, `situacao`, `transportador`, `transportador.id`, `transportador.idFormaEnvio`, `transportador.idFormaFrete`, `valorSubtotal`, `valorTotal`, `vendedor`, `vendedor.id`

- Arestas (como produtor):

  - Produz: `contato.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.85, schema-match)

  - Produz: `contato.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.AtualizarContatoAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.CriarContatoAction` (0.85, schema-match)

  - Produz: `assinatura.responsavel` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.85, schema-match)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `assinatura.responsavel` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.85, schema-match)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ObterOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.85, schema-match)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.85, schema-match)

  - Produz: `itens.quantidade` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.85, schema-match)

  - Produz: `produtos.produto.tipo` -> `tiny.v3.produtos.AtualizarProdutoFabricadoAction` (0.6, embedding)

  - Produz: `produto.tipo` -> `tiny.v3.produtos.AtualizarProdutoKitAction` (0.6, embedding)





### DELETE /orcamentos/{idOrcamento} — `tiny.v3.orcamentos.ExcluirOrcamentoAction`

Excluir orçamento (proposta comercial)

- Consome: `idOrcamento`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.estoque.AtualizarProdutoEstoqueAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.CriarOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarOrcamentosAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)




### GET /orcamentos/{idOrcamento} — `tiny.v3.orcamentos.ObterOrcamentoAction`

Obter orçamento (proposta comercial)

- Consome: `idOrcamento`
- Produz: `assinatura`, `assinatura.responsavel`, `assinatura.saudacao`, `condicoesComerciais`, `condicoesComerciais.parcelas`, `condicoesComerciais.parcelas.condicao`, `condicoesComerciais.parcelas.dias`, `condicoesComerciais.parcelas.obs`, `condicoesComerciais.textoLivre`, `condicoesComerciais.tipo`, `condicoesGerais`, `condicoesGerais.dataPrevistaEntrega`, `condicoesGerais.descricaoPrazoEntrega`, `condicoesGerais.validade`, `contato.id`, `data`, `dataProximoContato`, `enderecoAlternativo`, `enderecoAlternativo.bairro`, `enderecoAlternativo.cep`, `enderecoAlternativo.complemento`, `enderecoAlternativo.cpfCnpj`, `enderecoAlternativo.endereco`, `enderecoAlternativo.enderecoNro`, `enderecoAlternativo.fone`, `enderecoAlternativo.idOrigem`, `enderecoAlternativo.ie`, `enderecoAlternativo.municipio`, `enderecoAlternativo.nomeDestinatario`, `enderecoAlternativo.tipo`, `enderecoAlternativo.tipoPessoa`, `enderecoAlternativo.uf`, `extras`, `extras.desconto`, `extras.descricao`, `extras.frete`, `extras.pesoBruto`, `extras.pesoLiq`, `extras.total`, `id`, `introducao`, `itens`, `itens.descrComplementarOrc`, `itens.prazoDisponibilidade`, `itens.produto.descricao`, `itens.produto.id`, `itens.produto.sku`, `itens.produto.tipo`, `itens.quantidade`, `itens.valorUnitario`, `listaPreco`, `listaPreco.id`, `naturezaOperacao`, `naturezaOperacao.id`, `nomeModelo`, `numeroProposta`, `observacao`, `situacao`, `transportador`, `transportador.id`, `transportador.idFormaEnvio`, `transportador.idFormaFrete`, `valorSubtotal`, `valorTotal`, `vendedor`, `vendedor.id`

- Arestas (como produtor):

  - Produz: `contato.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.85, schema-match)

  - Produz: `contato.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.AtualizarContatoAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.CriarContatoAction` (0.85, schema-match)

  - Produz: `assinatura.responsavel` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.85, schema-match)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `assinatura.responsavel` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.85, schema-match)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `listaPreco.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.85, schema-match)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.85, schema-match)

  - Produz: `itens.quantidade` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.85, schema-match)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.estoque.AtualizarProdutoEstoqueAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.CriarOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarOrcamentosAction` via `idOrcamento` (0.7, naming-heuristic)




### PUT /orcamentos/{idOrcamento} — `tiny.v3.orcamentos.AtualizarOrcamentoAction`

Atualizar orçamento (proposta comercial)

- Consome: `anexo.url`, `assinatura`, `assinatura.responsavel`, `assinatura.saudacao`, `condicoesComerciais`, `condicoesComerciais.parcelas`, `condicoesComerciais.parcelas.condicao`, `condicoesComerciais.parcelas.dias`, `condicoesComerciais.parcelas.obs`, `condicoesComerciais.textoLivre`, `condicoesComerciais.tipo`, `condicoesGerais`, `condicoesGerais.dataPrevistaEntrega`, `condicoesGerais.descricaoPrazoEntrega`, `condicoesGerais.validade`, `contato.id`, `data`, `dataProximoContato`, `enderecoAlternativo`, `enderecoAlternativo.bairro`, `enderecoAlternativo.cep`, `enderecoAlternativo.complemento`, `enderecoAlternativo.cpfCnpj`, `enderecoAlternativo.endereco`, `enderecoAlternativo.enderecoNro`, `enderecoAlternativo.fone`, `enderecoAlternativo.idOrigem`, `enderecoAlternativo.ie`, `enderecoAlternativo.municipio`, `enderecoAlternativo.nomeDestinatario`, `enderecoAlternativo.tipo`, `enderecoAlternativo.tipoPessoa`, `enderecoAlternativo.uf`, `extras`, `extras.desconto`, `extras.descricao`, `extras.frete`, `extras.pesoBruto`, `extras.pesoLiq`, `extras.total`, `idOrcamento`, `introducao`, `itens`, `itens.descrComplementarOrc`, `itens.prazoDisponibilidade`, `itens.produto`, `itens.produto.id`, `itens.quantidade`, `itens.valorUnitario`, `listaPreco`, `listaPreco.id`, `naturezaOperacao`, `naturezaOperacao.id`, `observacao`, `transportador`, `transportador.codigoRastreamento`, `transportador.formaEnvio`, `transportador.formaEnvio.id`, `transportador.formaFrete`, `transportador.formaFrete.id`, `transportador.fretePorConta`, `transportador.id`, `transportador.urlRastreamento`, `vendedor`, `vendedor.id`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `transportador.formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ObterFormaEnvioAction` via `transportador.formaEnvio.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.CriarListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `itens.quantidade` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.CriarOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` via `vendedor` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `assinatura.responsavel` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarOrcamentosAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `assinatura.responsavel` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `transportador.fretePorConta` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `transportador.fretePorConta` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `itens.produto.id` (0.85, schema-match)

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

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `itens.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `vendedor.id` (0.7, naming-heuristic)




### DELETE /orcamentos/{idOrcamento}/marcadores — `tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction`

Excluir marcadores do orçamento

- Consome: `idOrcamento`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.estoque.AtualizarProdutoEstoqueAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.CriarOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarOrcamentosAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)




### GET /orcamentos/{idOrcamento}/marcadores — `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction`

Listar marcadores (tags) do orçamento

- Consome: `idOrcamento`
- Produz: `cor`, `descricao`

- Arestas (como produtor):

  - Produz: `vendedor` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ObterOrcamentoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.estoque.AtualizarProdutoEstoqueAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.CriarOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarOrcamentosAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)




### POST /orcamentos/{idOrcamento}/marcadores — `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction`

Criar marcadores do orçamento

- Consome: `descricao`, `idOrcamento`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.estoque.AtualizarProdutoEstoqueAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.CriarOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarOrcamentosAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `descricao` (0.6, embedding)




### PUT /orcamentos/{idOrcamento}/situacao — `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction`

Atualizar situação do orçamento (proposta comercial)

- Consome: `idOrcamento`, `situacao`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.estoque.AtualizarProdutoEstoqueAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.CriarOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarOrcamentosAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `situacao` (0.6, embedding)




### POST /orcamentos/{idOrcamento}/venda — `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction`

Gerar venda (pedido) a partir de um orçamento (proposta comercial)

- Consome: `idOrcamento`
- Produz: `id`, `numeroPedido`

- Arestas (como produtor):

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ObterOrcamentoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.estoque.AtualizarProdutoEstoqueAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.CriarOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` via `idOrcamento` (0.6, embedding)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarOrcamentosAction` via `idOrcamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `idOrcamento` (0.7, naming-heuristic)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.orcamentos.ListarOrcamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.orcamentos.ListarOrcamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.orcamentos.ListarOrcamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.ExcluirOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.GerarVendaDoOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.ObterOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.orcamentos.CriarOrcamentoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.orcamentos.CriarOrcamentoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.CriarOrcamentoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.CriarOrcamentoAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.CriarOrcamentoAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.CriarOrcamentoAction -> tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.CriarOrcamentoAction -> tiny.v3.orcamentos.ExcluirOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.CriarOrcamentoAction -> tiny.v3.orcamentos.GerarVendaDoOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.CriarOrcamentoAction -> tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.CriarOrcamentoAction -> tiny.v3.orcamentos.ObterOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.GerarVendaDoOrcamentoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.GerarVendaDoOrcamentoAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.GerarVendaDoOrcamentoAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.GerarVendaDoOrcamentoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (vendedor.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.GerarVendaDoOrcamentoAction -> tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.GerarVendaDoOrcamentoAction -> tiny.v3.orcamentos.ExcluirOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.GerarVendaDoOrcamentoAction -> tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.GerarVendaDoOrcamentoAction -> tiny.v3.orcamentos.ObterOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (vendedor; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction -> tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction -> tiny.v3.orcamentos.ExcluirOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction -> tiny.v3.orcamentos.GerarVendaDoOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction -> tiny.v3.orcamentos.ObterOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (assinatura.responsavel; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (assinatura.responsavel; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.orcamentos.ExcluirOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.orcamentos.GerarVendaDoOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.orcamentos.ObterOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.produtos.AtualizarProdutoFabricadoAction (produtos.produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.produtos.AtualizarProdutoKitAction (produto.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarOrcamentosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarOrcamentosAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarOrcamentosAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarOrcamentosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarOrcamentosAction -> tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarOrcamentosAction -> tiny.v3.orcamentos.ExcluirOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarOrcamentosAction -> tiny.v3.orcamentos.GerarVendaDoOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarOrcamentosAction -> tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarOrcamentosAction -> tiny.v3.orcamentos.ObterOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (assinatura.responsavel; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (assinatura.responsavel; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.orcamentos.ExcluirOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.orcamentos.GerarVendaDoOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction (idOrcamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (transportador.fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (transportador.fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (transportador.fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.orcamentos.CriarOrcamentoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.orcamentos.ListarOrcamentosAction (idVendedor; naming-heuristic 0.7) — pendente validacao dinamica



