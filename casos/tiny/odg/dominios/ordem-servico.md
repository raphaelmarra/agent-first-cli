# Dominio: ordem-servico

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.categorias.CriarCategoriaAction`, `tiny.v3.categorias.ListarArvoreCategoriasAction`, `tiny.v3.categorias.ObterCategoriaAction`, `tiny.v3.contas-pagar.ListarContasPagarAction`, `tiny.v3.contas-receber.ObterContaReceberAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.contatos.ObterContatoContatoAction`, `tiny.v3.crm.ObterCrmAssuntoAction`, `tiny.v3.depositos.ListarDepositosAction`, `tiny.v3.depositos.ObterDepositoAction`, `tiny.v3.estoque.ObterProdutoEstoqueAction`, `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction`, `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction`, `tiny.v3.listas-precos.CriarListaDePrecosAction`, `tiny.v3.listas-precos.ListarListasDePrecosAction`, `tiny.v3.listas-precos.ObterListaDePrecosAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.orcamentos.ListarModelosOrcamentoAction`, `tiny.v3.orcamentos.ObterOrcamentoAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-compra.ListarOrdensCompraAction`, `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction`, `tiny.v3.ordem-compra.ObterOrdemCompraAction`, `tiny.v3.pedidos.ObterPedidoAction`, `tiny.v3.produtos.AdicionarAnexosProdutoAction`, `tiny.v3.produtos.AtualizarAnexosProdutoAction`, `tiny.v3.produtos.CriarProdutoAction`, `tiny.v3.produtos.CriarProdutoVariacaoAction`, `tiny.v3.produtos.ListarProdutosAction`, `tiny.v3.produtos.ObterAnexosProdutoAction`, `tiny.v3.produtos.ObterProdutoAction`, `tiny.v3.produtos.ObterProdutoFabricadoAction`, `tiny.v3.produtos.ObterProdutoKitAction`, `tiny.v3.produtos.ObterTagsProdutoAction`, `tiny.v3.separacao.ObterSeparacaoAction`, `tiny.v3.servicos.CriarServicoAction`, `tiny.v3.servicos.ListarServicosAction`, `tiny.v3.servicos.ObterServicoAction`, `tiny.v3.vendedores.ListarVendedoresAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.contas-pagar.AtualizarContaPagarAction`, `tiny.v3.contas-pagar.BaixarContaPagarAction`, `tiny.v3.contas-pagar.CriarContaPagarAction`, `tiny.v3.contas-receber.AtualizarContaReceberAction`, `tiny.v3.contas-receber.BaixarContaReceberAction`, `tiny.v3.contas-receber.CriarContaReceberAction`, `tiny.v3.contatos.AtualizarContatoAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction`, `tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction`, `tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-compra.ObterOrdemCompraAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.produtos.AtualizarProdutoAction`, `tiny.v3.produtos.AtualizarProdutoVariacaoAction`, `tiny.v3.produtos.CriarProdutoAction`, `tiny.v3.servicos.AtualizarServicoAction`.

## Endpoints

### GET /ordem-servico — `tiny.v3.ordem-servico.ListarOrdemServicoAction`

Listar ordem de serviço

- Consome: `dataFinalEmissao`, `dataInicialEmissao`, `idContato`, `limit`, `marcadores`, `nomeCliente`, `numeroOrdemServico`, `offset`, `orderBy`, `situacao`
- Produz: `cliente`, `cliente.celular`, `cliente.codigo`, `cliente.cpfCnpj`, `cliente.email`, `cliente.endereco`, `cliente.endereco.bairro`, `cliente.endereco.cep`, `cliente.endereco.complemento`, `cliente.endereco.endereco`, `cliente.endereco.municipio`, `cliente.endereco.numero`, `cliente.endereco.pais`, `cliente.endereco.uf`, `cliente.fantasia`, `cliente.id`, `cliente.inscricaoEstadual`, `cliente.nome`, `cliente.rg`, `cliente.telefone`, `cliente.tipoPessoa`, `data`, `dataPrevista`, `id`, `marcadores`, `numeroOrdemServico`, `situacao`, `valor`

- Arestas (como produtor):

  - Produz: `situacao` -> `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction` (0.6, embedding)

  - Produz: `situacao` -> `tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarContasOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ObterOrdemServicoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `limit` (0.6, embedding)




### POST /ordem-servico — `tiny.v3.ordem-servico.CriarOrdemServicoAction`

Criar ordem de serviço

- Consome: `anexos`, `anexos.url`, `assistenciaTecnica.equipamento`, `assistenciaTecnica.numeroSerieEquipamento`, `assistenciaTecnica.pecas`, `assistenciaTecnica.pecas.porcentagemDesconto`, `assistenciaTecnica.pecas.produto`, `assistenciaTecnica.pecas.produto.id`, `assistenciaTecnica.pecas.produto.tipo`, `assistenciaTecnica.pecas.quantidade`, `assistenciaTecnica.pecas.unidade`, `assistenciaTecnica.pecas.valorUnitario`, `cliente.id`, `consideracaoFinal`, `dataConclusao`, `dataInicio`, `dataPrevista`, `deposito`, `deposito.id`, `descricao`, `listaPreco`, `listaPreco.id`, `marcadores`, `marcadores.descricao`, `observacao`, `observacaoInterna`, `pagamento`, `pagamento.categoria`, `pagamento.categoria.id`, `pagamento.formaRecebimento`, `pagamento.formaRecebimento.id`, `pagamento.meioPagamento`, `pagamento.meioPagamento.id`, `pagamento.parcelas`, `pagamento.parcelas.data`, `pagamento.parcelas.dias`, `pagamento.parcelas.formaRecebimento`, `pagamento.parcelas.formaRecebimento.id`, `pagamento.parcelas.meioPagamento`, `pagamento.parcelas.meioPagamento.id`, `pagamento.parcelas.observacoes`, `pagamento.parcelas.valor`, `servicos`, `servicos.orcar`, `servicos.porcentagemDesconto`, `servicos.quantidade`, `servicos.servico`, `servicos.servico.id`, `servicos.valorUnitario`, `tecnico`, `valorDesconto`, `vendedor`, `vendedor.id`, `vendedor.porcentagemComissao`
- Produz: `id`, `numero`

- Arestas (como produtor):

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarContasOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ObterOrdemServicoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `pagamento.categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `pagamento.categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `pagamento.categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.depositos.ListarDepositosAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.depositos.ObterDepositoAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `pagamento.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `pagamento.parcelas.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` via `pagamento.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` via `pagamento.parcelas.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.CriarListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `marcadores.descricao` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `listaPreco.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `listaPreco.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `pagamento.parcelas.observacoes` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `servicos.servico.id` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `deposito.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `anexos.url` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.servicos.CriarServicoAction` via `servicos.servico.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `servicos.servico.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `servicos.servico.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `vendedor.id` (0.7, naming-heuristic)




### GET /ordem-servico/{idOrdemServico} — `tiny.v3.ordem-servico.ObterOrdemServicoAction`

Obter ordem de serviço

- Consome: `idOrdemServico`
- Produz: `alqComissao`, `categoria.descricao`, `categoria.id`, `contato`, `contato.celular`, `contato.codigo`, `contato.cpfCnpj`, `contato.email`, `contato.endereco`, `contato.endereco.bairro`, `contato.endereco.cep`, `contato.endereco.complemento`, `contato.endereco.endereco`, `contato.endereco.municipio`, `contato.endereco.numero`, `contato.endereco.pais`, `contato.endereco.uf`, `contato.fantasia`, `contato.id`, `contato.inscricaoEstadual`, `contato.nome`, `contato.rg`, `contato.telefone`, `contato.tipoPessoa`, `data`, `dataConclusao`, `dataPrevista`, `desconto`, `descricaoProblema`, `equipamento`, `equipamentoSerie`, `formaRecebimento`, `formaRecebimento.id`, `formaRecebimento.nome`, `id`, `idContaContabil`, `idDeposito`, `idForma`, `idListaPreco`, `idLocalPrestacao`, `numeroOrdemServico`, `observacoes`, `observacoesInternas`, `observacoesServico`, `orcado`, `orcar`, `situacao`, `tecnico`, `totalOrdemServico`, `totalPecas`, `totalServicos`, `vendedor`, `vendedor.celular`, `vendedor.codigo`, `vendedor.cpfCnpj`, `vendedor.email`, `vendedor.endereco`, `vendedor.endereco.bairro`, `vendedor.endereco.cep`, `vendedor.endereco.complemento`, `vendedor.endereco.endereco`, `vendedor.endereco.municipio`, `vendedor.endereco.numero`, `vendedor.endereco.pais`, `vendedor.endereco.uf`, `vendedor.fantasia`, `vendedor.id`, `vendedor.inscricaoEstadual`, `vendedor.nome`, `vendedor.rg`, `vendedor.telefone`, `vendedor.tipoPessoa`, `vlrComissao`

- Arestas (como produtor):

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.AtualizarContatoAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.CriarContatoAction` (0.85, schema-match)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.85, schema-match)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.85, schema-match)

  - Produz: `descricao` -> `tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction` (0.6, embedding)

  - Produz: `situacao` -> `tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction` (0.6, embedding)

  - Produz: `categoria.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ObterOrdemCompraAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarContasOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.85, schema-match)

  - Produz: `observacoes` -> `tiny.v3.servicos.AtualizarServicoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `idOrdemServico` (0.6, embedding)




### PUT /ordem-servico/{idOrdemServico} — `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`

Atualizar ordem de serviço

- Consome: `anexos`, `anexos.url`, `assistenciaTecnica.equipamento`, `assistenciaTecnica.numeroSerieEquipamento`, `assistenciaTecnica.pecas`, `assistenciaTecnica.pecas.porcentagemDesconto`, `assistenciaTecnica.pecas.produto`, `assistenciaTecnica.pecas.produto.id`, `assistenciaTecnica.pecas.produto.tipo`, `assistenciaTecnica.pecas.quantidade`, `assistenciaTecnica.pecas.unidade`, `assistenciaTecnica.pecas.valorUnitario`, `cliente.id`, `consideracaoFinal`, `dataConclusao`, `dataInicio`, `dataPrevista`, `deposito`, `deposito.id`, `descricao`, `idOrdemServico`, `listaPreco`, `listaPreco.id`, `marcadores`, `marcadores.descricao`, `observacao`, `observacaoInterna`, `pagamento`, `pagamento.categoria`, `pagamento.categoria.id`, `pagamento.formaRecebimento`, `pagamento.formaRecebimento.id`, `pagamento.meioPagamento`, `pagamento.meioPagamento.id`, `pagamento.parcelas`, `pagamento.parcelas.data`, `pagamento.parcelas.dias`, `pagamento.parcelas.formaRecebimento`, `pagamento.parcelas.formaRecebimento.id`, `pagamento.parcelas.meioPagamento`, `pagamento.parcelas.meioPagamento.id`, `pagamento.parcelas.observacoes`, `pagamento.parcelas.valor`, `servicos`, `servicos.orcar`, `servicos.porcentagemDesconto`, `servicos.quantidade`, `servicos.servico`, `servicos.servico.id`, `servicos.valorUnitario`, `tecnico`, `valorDesconto`, `vendedor`, `vendedor.id`, `vendedor.porcentagemComissao`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `pagamento.categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `pagamento.categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `pagamento.categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.depositos.ListarDepositosAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.depositos.ObterDepositoAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `pagamento.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `pagamento.parcelas.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` via `pagamento.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` via `pagamento.parcelas.formaRecebimento.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.CriarListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ListarListasDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.listas-precos.ObterListaDePrecosAction` via `listaPreco.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `marcadores.descricao` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `listaPreco.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `listaPreco.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `pagamento.parcelas.observacoes` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `deposito.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `anexos.url` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `assistenciaTecnica.pecas.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `cliente.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.servicos.CriarServicoAction` via `servicos.servico.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `servicos.servico.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `servicos.servico.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `vendedor.id` (0.7, naming-heuristic)




### POST /ordem-servico/{idOrdemServico}/gerar-nota-fiscal — `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction`

Gerar nota fiscal para a ordem de serviço

- Consome: `idOrdemServico`
- Produz: `id`, `numero`, `serie`

- Arestas (como produtor):

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `servicos.servico.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarContasOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ObterOrdemServicoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `idOrdemServico` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `idOrdemServico` (0.6, embedding)




### POST /ordem-servico/{idOrdemServico}/lancar-contas — `tiny.v3.ordem-servico.LancarContasOrdemServicoAction`

Lançar contas da ordem de serviço

- Consome: `idOrdemServico`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `idOrdemServico` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `idOrdemServico` (0.6, embedding)




### POST /ordem-servico/{idOrdemServico}/lancar-estoque — `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction`

Lançar estoque da ordem de serviço

- Consome: `deposito`, `deposito.id`, `idOrdemServico`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.depositos.ListarDepositosAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.depositos.ObterDepositoAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.estoque.ObterProdutoEstoqueAction` via `deposito.id` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `deposito` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `deposito.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `idOrdemServico` (0.6, embedding)




### DELETE /ordem-servico/{idOrdemServico}/marcadores — `tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction`

Excluir marcadores da ordem de serviço

- Consome: `idOrdemServico`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `idOrdemServico` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `idOrdemServico` (0.6, embedding)




### GET /ordem-servico/{idOrdemServico}/marcadores — `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction`

Obter marcadores da ordem de serviço

- Consome: `idOrdemServico`
- Produz: `descricao`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarContasOrdemServicoAction` (0.6, embedding)

  - Produz: `deposito` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ObterOrdemServicoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `idOrdemServico` (0.6, embedding)




### POST /ordem-servico/{idOrdemServico}/marcadores — `tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction`

Criar marcadores da ordem de serviço

- Consome: `descricao`, `idOrdemServico`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)




### PUT /ordem-servico/{idOrdemServico}/marcadores — `tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction`

Atualizar marcadores da ordem de serviço

- Consome: `descricao`, `idOrdemServico`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)




### PUT /ordem-servico/{idOrdemServico}/situacao — `tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction`

Atualizar situação da ordem de serviço

- Consome: `idOrdemServico`, `situacao`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.CriarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `idOrdemServico` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `idOrdemServico` (0.7, naming-heuristic)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.CriarListaDePrecosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ListarListasDePrecosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.listas-precos.ObterListaDePrecosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (marcadores.descricao; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (marcadores.descricao; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (listaPreco.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (listaPreco.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.parcelas.observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.parcelas.observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.LancarContasOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.ObterOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (servicos.servico.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.LancarContasOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.ObterOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.LancarContasOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.ObterOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.LancarContasOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.ObterOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.ObterOrdemCompraAction (idOrdemCompra; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.LancarContasOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.pedidos.CriarPedidoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.servicos.AtualizarServicoAction (observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (anexos.url; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (anexos.url; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (assistenciaTecnica.pecas.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.CriarServicoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.CriarServicoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.LancarContasOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica



