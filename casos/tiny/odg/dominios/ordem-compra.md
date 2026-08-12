# Dominio: ordem-compra

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.categorias.CriarCategoriaAction`, `tiny.v3.categorias.ListarArvoreCategoriasAction`, `tiny.v3.categorias.ObterCategoriaAction`, `tiny.v3.contas-pagar.ObterContaPagarAction`, `tiny.v3.contas-receber.ListarContasReceberAction`, `tiny.v3.contas-receber.ObterContaReceberAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.contatos.ObterContatoContatoAction`, `tiny.v3.depositos.ListarDepositosAction`, `tiny.v3.depositos.ObterDepositoAction`, `tiny.v3.estoque.ObterProdutoEstoqueAction`, `tiny.v3.notas.ListarNotasFiscaisAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.orcamentos.ListarModelosOrcamentoAction`, `tiny.v3.orcamentos.ObterOrcamentoAction`, `tiny.v3.ordem-servico.ListarOrdemServicoAction`, `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction`, `tiny.v3.ordem-servico.ObterOrdemServicoAction`, `tiny.v3.pedidos.ListarPedidosAction`, `tiny.v3.pedidos.ObterPedidoAction`, `tiny.v3.produtos.AdicionarAnexosProdutoAction`, `tiny.v3.produtos.AtualizarAnexosProdutoAction`, `tiny.v3.produtos.CriarProdutoAction`, `tiny.v3.produtos.CriarProdutoVariacaoAction`, `tiny.v3.produtos.ListarProdutosAction`, `tiny.v3.produtos.ObterAnexosProdutoAction`, `tiny.v3.produtos.ObterProdutoAction`, `tiny.v3.produtos.ObterProdutoFabricadoAction`, `tiny.v3.produtos.ObterProdutoKitAction`, `tiny.v3.produtos.ObterTagsProdutoAction`, `tiny.v3.separacao.ObterSeparacaoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.contas-pagar.AtualizarContaPagarAction`, `tiny.v3.contas-pagar.BaixarContaPagarAction`, `tiny.v3.contas-pagar.CriarContaPagarAction`, `tiny.v3.contas-receber.AtualizarContaReceberAction`, `tiny.v3.contas-receber.BaixarContaReceberAction`, `tiny.v3.contas-receber.CriarContaReceberAction`, `tiny.v3.contatos.AtualizarContatoAction`, `tiny.v3.contatos.AtualizarContatoContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.listas-precos.AtualizarListaDePrecosAction`, `tiny.v3.listas-precos.CriarListaDePrecosAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction`, `tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.ordem-servico.ListarOrdemServicoAction`, `tiny.v3.pedidos.AtualizarItensPedidoAction`, `tiny.v3.pedidos.AtualizarPedidoAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction`, `tiny.v3.produtos.AtualizarProdutoAction`, `tiny.v3.produtos.AtualizarProdutoVariacaoAction`, `tiny.v3.produtos.CriarProdutoAction`.

## Endpoints

### GET /ordem-compra — `tiny.v3.ordem-compra.ListarOrdensCompraAction`

Listar ordens de compra

- Consome: `codigoFornecedor`, `dataFinal`, `dataInicial`, `limit`, `marcadores`, `nomeFornecedor`, `numero`, `offset`, `orderBy`, `situacao`
- Produz: `itens`, `itens.categoria`, `itens.categoria.caminhoCompleto`, `itens.categoria.id`, `itens.categoria.nome`, `itens.contato`, `itens.contato.celular`, `itens.contato.codigo`, `itens.contato.cpfCnpj`, `itens.contato.email`, `itens.contato.endereco`, `itens.contato.endereco.bairro`, `itens.contato.endereco.cep`, `itens.contato.endereco.complemento`, `itens.contato.endereco.endereco`, `itens.contato.endereco.municipio`, `itens.contato.endereco.numero`, `itens.contato.endereco.pais`, `itens.contato.endereco.uf`, `itens.contato.fantasia`, `itens.contato.id`, `itens.contato.inscricaoEstadual`, `itens.contato.nome`, `itens.contato.rg`, `itens.contato.telefone`, `itens.contato.tipoPessoa`, `itens.data`, `itens.dataPrevista`, `itens.desconto`, `itens.frete`, `itens.fretePorConta`, `itens.id`, `itens.notaFiscal.dataEmissao`, `itens.notaFiscal.id`, `itens.notaFiscal.natureza`, `itens.notaFiscal.numero`, `itens.notaFiscal.valor`, `itens.numero`, `itens.observacoes`, `itens.observacoesInternas`, `itens.situacao`, `itens.totalPedidoCompra`, `itens.totalProdutos`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `transportador.fretePorConta` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.6, embedding)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.AtualizarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `itens` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.6, embedding)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ExcluirMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.LancarContasOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ObterOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `offset` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `situacao` (0.6, embedding)




### POST /ordem-compra — `tiny.v3.ordem-compra.CriarOrdemCompraAction`

Criar ordem de compra

- Consome: `categoria`, `categoria.id`, `condicao`, `contato.id`, `data`, `dataPrevista`, `desconto`, `frete`, `fretePorConta`, `itens`, `itens.aliquotaIPI`, `itens.informacoesAdicionais`, `itens.produto`, `itens.produto.id`, `itens.produto.tipo`, `itens.quantidade`, `itens.valor`, `itens.valorICMS`, `observacoes`, `observacoesInternas`, `parcelas.contaContabil`, `parcelas.contaContabil.id`, `parcelas.dataVencimento`, `parcelas.dias`, `parcelas.meioPagamento`, `parcelas.observacoes`, `parcelas.valor`, `transportador`
- Produz: `data`, `id`, `numeroPedido`, `situacao`

- Arestas (como produtor):

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.AtualizarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ExcluirMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.LancarContasOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.ordem-compra.ListarOrdensCompraAction` (0.6, embedding)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ObterOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `itens.valor` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `itens.valor` (0.85, schema-match)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `parcelas.dias` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `itens` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `desconto` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `parcelas.contaContabil.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `fretePorConta` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `itens.produto.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.AdicionarAnexosProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.AtualizarAnexosProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.CriarProdutoVariacaoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ListarProdutosAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterAnexosProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoFabricadoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoKitAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterTagsProdutoAction` via `itens.produto.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `itens.produto.id` (0.85, schema-match)




### GET /ordem-compra/{idOrdemCompra} — `tiny.v3.ordem-compra.ObterOrdemCompraAction`

Obter ordem de compra

- Consome: `idOrdemCompra`
- Produz: `categoria`, `categoria.caminhoCompleto`, `categoria.id`, `categoria.nome`, `contato`, `contato.celular`, `contato.codigo`, `contato.cpfCnpj`, `contato.email`, `contato.endereco`, `contato.endereco.bairro`, `contato.endereco.cep`, `contato.endereco.complemento`, `contato.endereco.endereco`, `contato.endereco.municipio`, `contato.endereco.numero`, `contato.endereco.pais`, `contato.endereco.uf`, `contato.fantasia`, `contato.id`, `contato.inscricaoEstadual`, `contato.nome`, `contato.rg`, `contato.telefone`, `contato.tipoPessoa`, `data`, `dataPrevista`, `desconto`, `frete`, `fretePorConta`, `id`, `itens.gtin`, `itens.ipi`, `itens.preco`, `itens.produto.descricao`, `itens.produto.id`, `itens.produto.sku`, `itens.produto.tipo`, `itens.quantidade`, `notaFiscal.dataEmissao`, `notaFiscal.id`, `notaFiscal.natureza`, `notaFiscal.numero`, `notaFiscal.valor`, `numeroPedido`, `observacoes`, `observacoesInternas`, `parcelas.contaContabil`, `parcelas.contaContabil.id`, `parcelas.dataVencimento`, `parcelas.dias`, `parcelas.id`, `parcelas.meioPagamento`, `parcelas.numero`, `parcelas.observacoes`, `parcelas.valor`, `pvFrete`, `situacao`, `totalPedidoCompra`, `totalProdutos`

- Arestas (como produtor):

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.85, schema-match)

  - Produz: `tipoPessoa` -> `tiny.v3.contatos.AtualizarContatoAction` (0.6, embedding)

  - Produz: `telefone` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.6, embedding)

  - Produz: `telefone` -> `tiny.v3.contatos.CriarContatoContatoAction` (0.6, embedding)

  - Produz: `itens.preco` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.85, schema-match)

  - Produz: `itens.preco` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.85, schema-match)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.85, schema-match)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.85, schema-match)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `parcelas.contaContabil.id` -> `tiny.v3.ordem-compra.AtualizarOrdemCompraAction` (0.85, schema-match)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `parcelas.contaContabil.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ExcluirMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.LancarContasOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.ordem-compra.ListarOrdensCompraAction` (0.6, embedding)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `descricao` -> `tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction` (0.6, embedding)

  - Produz: `pagamento.parcelas.observacoes` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.6, embedding)

  - Produz: `situacao` -> `tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction` (0.6, embedding)

  - Produz: `pagamento.parcelas.observacoes` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.6, embedding)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.85, schema-match)

  - Produz: `pagamento.parcelas.observacoes` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.6, embedding)

  - Produz: `itens.produto.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.85, schema-match)

  - Produz: `itens.quantidade` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.85, schema-match)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `idOrdemCompra` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `idOrdemCompra` (0.6, embedding)




### PUT /ordem-compra/{idOrdemCompra} — `tiny.v3.ordem-compra.AtualizarOrdemCompraAction`

Atualizar ordem de compra

- Consome: `condicao`, `data`, `dataPrevista`, `desconto`, `fretePorConta`, `idOrdemCompra`, `observacoes`, `observacoesInternas`, `parcelas.contaContabil`, `parcelas.contaContabil.id`, `parcelas.dataVencimento`, `parcelas.dias`, `parcelas.meioPagamento`, `parcelas.observacoes`, `parcelas.valor`, `transportador`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `parcelas.dias` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `desconto` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `parcelas.contaContabil.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.ListarPedidosAction` via `fretePorConta` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `fretePorConta` (0.6, embedding)




### POST /ordem-compra/{idOrdemCompra}/lancar-contas — `tiny.v3.ordem-compra.LancarContasOrdemCompraAction`

Lançar contas da ordem de compra

- Consome: `idOrdemCompra`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `idOrdemCompra` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)




### POST /ordem-compra/{idOrdemCompra}/lancar-estoque — `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction`

Lançar estoque da ordem de compra

- Consome: `deposito`, `deposito.id`, `idOrdemCompra`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.depositos.ListarDepositosAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.depositos.ObterDepositoAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.estoque.ObterProdutoEstoqueAction` via `deposito.id` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `idOrdemCompra` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `deposito.id` (0.85, schema-match)




### DELETE /ordem-compra/{idOrdemCompra}/marcadores — `tiny.v3.ordem-compra.ExcluirMarcadoresOrdemCompraAction`

Excluir marcadores da ordem de compra

- Consome: `idOrdemCompra`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `idOrdemCompra` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)




### GET /ordem-compra/{idOrdemCompra}/marcadores — `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction`

Obter marcadores da ordem de compra

- Consome: `idOrdemCompra`
- Produz: `descricao`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction` (0.6, embedding)

  - Produz: `desconto` -> `tiny.v3.ordem-compra.AtualizarOrdemCompraAction` (0.6, embedding)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction` (0.6, embedding)

  - Produz: `desconto` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.6, embedding)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ExcluirMarcadoresOrdemCompraAction` (0.6, embedding)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.LancarContasOrdemCompraAction` (0.6, embedding)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction` (0.6, embedding)

  - Produz: `idOrdemCompra` -> `tiny.v3.ordem-compra.ObterOrdemCompraAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)




### POST /ordem-compra/{idOrdemCompra}/marcadores — `tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction`

Criar marcadores da ordem de compra

- Consome: `descricao`, `idOrdemCompra`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `descricao` (0.6, embedding)




### PUT /ordem-compra/{idOrdemCompra}/marcadores — `tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction`

Atualizar marcadores da ordem de compra

- Consome: `descricao`, `idOrdemCompra`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `descricao` (0.6, embedding)




### PUT /ordem-compra/{idOrdemCompra}/situacao — `tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction`

Atualizar situação da ordem de compra

- Consome: `idOrdemCompra`, `situacao`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.ordem-compra.CriarOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ListarOrdensCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction` via `idOrdemCompra` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `idOrdemCompra` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-servico.ListarOrdemServicoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `situacao` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.valor; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.ordem-compra.ListarOrdensCompraAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.valor; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (parcelas.dias; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (parcelas.dias; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.ExcluirMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.LancarContasOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.ListarOrdensCompraAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.ObterOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (transportador.fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.ExcluirMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.LancarContasOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.ObterOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (desconto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction (idOrdemCompra; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (desconto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.ExcluirMarcadoresOrdemCompraAction (idOrdemCompra; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.LancarContasOrdemCompraAction (idOrdemCompra; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (idOrdemCompra; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.ObterOrdemCompraAction (idOrdemCompra; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contatos.AtualizarContatoAction (tipoPessoa; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contatos.AtualizarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contatos.CriarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.preco; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (parcelas.contaContabil.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (parcelas.contaContabil.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.ExcluirMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.LancarContasOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.ListarOrdensCompraAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.parcelas.observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.AtualizarSituacaoOrdemServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.CriarMarcadoresOrdemServicoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.parcelas.observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.pedidos.AtualizarPedidoAction (pagamento.parcelas.observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.pedidos.CriarPedidoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.AtualizarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.AtualizarSituacaoOrdemCompraAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.CriarMarcadoresOrdemCompraAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-compra.ObterOrdemCompraAction (idOrdemCompra; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-compra.AtualizarOrdemCompraAction (fretePorConta; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica



