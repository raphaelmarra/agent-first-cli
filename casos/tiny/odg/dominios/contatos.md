# Dominio: contatos

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contas-pagar.ObterContaPagarAction`, `tiny.v3.crm.ListarCrmAssuntosAction`, `tiny.v3.crm.ObterCrmAssuntoAcaoAction`, `tiny.v3.crm.ObterCrmAssuntoAction`, `tiny.v3.info.ObterInfoContaAction`, `tiny.v3.intermediadores.ListarIntermediadoresAction`, `tiny.v3.notas.ListarNotasFiscaisAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.orcamentos.ListarModelosOrcamentoAction`, `tiny.v3.orcamentos.ObterOrcamentoAction`, `tiny.v3.ordem-compra.ObterOrdemCompraAction`, `tiny.v3.ordem-servico.ObterOrdemServicoAction`, `tiny.v3.pedidos.ObterPedidoAction`, `tiny.v3.separacao.ListarSeparacaoAction`, `tiny.v3.vendedores.ListarVendedoresAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction`, `tiny.v3.contas-pagar.AtualizarContaPagarAction`, `tiny.v3.contas-pagar.CriarContaPagarAction`, `tiny.v3.contas-pagar.ListarContasPagarAction`, `tiny.v3.contas-receber.AtualizarContaReceberAction`, `tiny.v3.contas-receber.CriarContaReceberAction`, `tiny.v3.contas-receber.ListarContasReceberAction`, `tiny.v3.crm.AtualizarCrmAssuntoAction`, `tiny.v3.crm.CriarCrmAssuntoAction`, `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction`, `tiny.v3.crm.ListarCrmAssuntosAction`, `tiny.v3.estoque.AtualizarProdutoEstoqueAction`, `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction`, `tiny.v3.expedicao.ListarAgrupamentosAction`, `tiny.v3.intermediadores.ListarIntermediadoresAction`, `tiny.v3.listas-precos.ListarListasDePrecosAction`, `tiny.v3.marcas.ListarMarcasAction`, `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.orcamentos.ListarOrcamentosAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-compra.ListarOrdensCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.ordem-servico.ListarOrdemServicoAction`, `tiny.v3.pedidos.AtualizarPedidoAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction`, `tiny.v3.produtos.ListaCustosProdutoAction`, `tiny.v3.produtos.ListarProdutosAction`, `tiny.v3.separacao.ListarSeparacaoAction`, `tiny.v3.servicos.AtualizarServicoAction`, `tiny.v3.servicos.CriarServicoAction`, `tiny.v3.servicos.ListarServicosAction`, `tiny.v3.tags.ListarTagsAction`, `tiny.v3.usuarios.ListarUsuariosAction`, `tiny.v3.vendedores.ListarVendedoresAction`.

## Endpoints

### GET /contatos — `tiny.v3.contatos.ListarContatosAction`

Listar contatos

- Consome: `celular`, `codigo`, `cpfCnpj`, `dataAtualizacao`, `dataCriacao`, `idVendedor`, `limit`, `nome`, `offset`, `orderBy`, `situacao`
- Produz: `itens`, `itens.celular`, `itens.codigo`, `itens.cpfCnpj`, `itens.dataAtualizacao`, `itens.dataCriacao`, `itens.email`, `itens.endereco`, `itens.endereco.bairro`, `itens.endereco.cep`, `itens.endereco.complemento`, `itens.endereco.endereco`, `itens.endereco.municipio`, `itens.endereco.numero`, `itens.endereco.pais`, `itens.endereco.uf`, `itens.fantasia`, `itens.id`, `itens.inscricaoEstadual`, `itens.nome`, `itens.rg`, `itens.situacao`, `itens.statusCrm`, `itens.telefone`, `itens.tipoPessoa`, `itens.vendedor`, `itens.vendedor.id`, `itens.vendedor.nome`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `offset` -> `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.contas-receber.ListarContasReceberAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoStatusCrmAction` (0.7, naming-heuristic)

  - Produz: `tipoPessoa` -> `tiny.v3.contatos.CriarContatoAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.CriarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ExcluirContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ListarContatosContatoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.contatos.ListarTiposDeContatosAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.expedicao.ListarAgrupamentosAction` (0.6, embedding)

  - Produz: `offset` -> `tiny.v3.intermediadores.ListarIntermediadoresAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.listas-precos.ListarListasDePrecosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.marcas.ListarMarcasAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.orcamentos.ListarOrcamentosAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `offset` -> `tiny.v3.ordem-compra.ListarOrdensCompraAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `itens` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.produtos.ListarProdutosAction` (0.6, embedding)

  - Produz: `offset` -> `tiny.v3.separacao.ListarSeparacaoAction` (0.6, embedding)

  - Produz: `offset` -> `tiny.v3.servicos.ListarServicosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.tags.ListarTagsAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.usuarios.ListarUsuariosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.vendedores.ListarVendedoresAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `idVendedor` (0.7, naming-heuristic)




### POST /contatos — `tiny.v3.contatos.CriarContatoAction`

Criar contato

- Consome: `celular`, `codigo`, `contatos`, `contatos.email`, `contatos.nome`, `contatos.ramal`, `contatos.setor`, `contatos.telefone`, `cpfCnpj`, `cpfMae`, `cpfPai`, `dataNascimento`, `email`, `emailNfe`, `endereco`, `endereco.bairro`, `endereco.cep`, `endereco.complemento`, `endereco.endereco`, `endereco.municipio`, `endereco.numero`, `endereco.pais`, `endereco.uf`, `enderecoCobranca`, `enderecoCobranca.bairro`, `enderecoCobranca.cep`, `enderecoCobranca.complemento`, `enderecoCobranca.endereco`, `enderecoCobranca.municipio`, `enderecoCobranca.numero`, `enderecoCobranca.pais`, `enderecoCobranca.uf`, `estadoCivil`, `fantasia`, `inscricaoEstadual`, `inscricaoMunicipal`, `limiteCredito`, `naturalidade`, `nome`, `nomeMae`, `nomePai`, `observacoes`, `observacoesDoContato`, `profissao`, `regimeTributario`, `rg`, `sexo`, `site`, `situacao`, `telefone`, `telefoneAdicional`, `tipoPessoa`, `tipos`, `vendedor`, `vendedor.id`
- Produz: `id`

- Arestas (como produtor):

  - Produz: `contato.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoStatusCrmAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.CriarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ExcluirContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ListarContatosContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `tipoPessoa` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `endereco.bairro` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `email` (0.6, embedding)

  - Consumido de: `tiny.v3.info.ObterInfoContaAction` via `regimeTributario` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `vendedor.id` (0.7, naming-heuristic)




### GET /contatos/tipos — `tiny.v3.contatos.ListarTiposDeContatosAction`

Listar tipos de contatos

- Consome: `limit`, `nome`, `offset`
- Produz: `itens`, `itens.id`, `itens.nome`, `itens.perfilContato`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `contato.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.contas-receber.ListarContasReceberAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoStatusCrmAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.CriarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ExcluirContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.contatos.ListarContatosAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.ListarContatosContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.expedicao.ListarAgrupamentosAction` (0.6, embedding)

  - Produz: `offset` -> `tiny.v3.intermediadores.ListarIntermediadoresAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.listas-precos.ListarListasDePrecosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.marcas.ListarMarcasAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.orcamentos.ListarOrcamentosAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.produtos.ListarProdutosAction` (0.6, embedding)

  - Produz: `offset` -> `tiny.v3.separacao.ListarSeparacaoAction` (0.6, embedding)

  - Produz: `offset` -> `tiny.v3.servicos.ListarServicosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.tags.ListarTagsAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.usuarios.ListarUsuariosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.vendedores.ListarVendedoresAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.separacao.ListarSeparacaoAction` via `limit` (0.6, embedding)




### GET /contatos/{idContato} — `tiny.v3.contatos.ObterContatoAction`

Obter contato

- Consome: `idContato`
- Produz: `celular`, `codigo`, `contatos`, `contatos.email`, `contatos.id`, `contatos.nome`, `contatos.ramal`, `contatos.setor`, `contatos.telefone`, `cpfCnpj`, `cpfMae`, `cpfPai`, `dataAtualizacao`, `dataCriacao`, `dataNascimento`, `email`, `emailNfe`, `endereco`, `endereco.bairro`, `endereco.cep`, `endereco.complemento`, `endereco.endereco`, `endereco.municipio`, `endereco.numero`, `endereco.pais`, `endereco.uf`, `enderecoCobranca`, `enderecoCobranca.bairro`, `enderecoCobranca.cep`, `enderecoCobranca.complemento`, `enderecoCobranca.endereco`, `enderecoCobranca.municipio`, `enderecoCobranca.numero`, `enderecoCobranca.pais`, `enderecoCobranca.uf`, `estadoCivil`, `fantasia`, `id`, `inscricaoEstadual`, `inscricaoMunicipal`, `limiteCredito`, `naturalidade`, `nome`, `nomeMae`, `nomePai`, `observacoes`, `observacoesDoContato`, `profissao`, `regimeTributario`, `rg`, `sexo`, `site`, `situacao`, `statusCrm`, `telefone`, `telefoneAdicional`, `tipoPessoa`, `tipos`, `tipos.descricao`, `tipos.id`, `vendedor`, `vendedor.id`, `vendedor.nome`

- Arestas (como produtor):

  - Produz: `dataVencimento` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.7, naming-heuristic)

  - Produz: `dataVencimento` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `endereco.bairro` -> `tiny.v3.contatos.AtualizarContatoAction` (0.85, schema-match)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoStatusCrmAction` (0.7, naming-heuristic)

  - Produz: `endereco.bairro` -> `tiny.v3.contatos.CriarContatoAction` (0.85, schema-match)

  - Produz: `idContato` -> `tiny.v3.contatos.CriarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ExcluirContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.contatos.ListarContatosAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.ListarContatosContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.7, naming-heuristic)

  - Produz: `observacoes` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.6, embedding)

  - Produz: `codigoRastreamento` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.6, embedding)

  - Produz: `vendedor.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.85, schema-match)

  - Produz: `contato.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `vendedor.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `idContato` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `observacoes` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.6, embedding)

  - Produz: `vendedor.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.85, schema-match)

  - Produz: `situacao` -> `tiny.v3.servicos.AtualizarServicoAction` (0.6, embedding)

  - Produz: `situacao` -> `tiny.v3.servicos.CriarServicoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idContato` (0.6, embedding)




### PUT /contatos/{idContato} — `tiny.v3.contatos.AtualizarContatoAction`

Atualizar contato

- Consome: `celular`, `codigo`, `contatos`, `contatos.email`, `contatos.nome`, `contatos.ramal`, `contatos.setor`, `contatos.telefone`, `cpfCnpj`, `cpfMae`, `cpfPai`, `dataNascimento`, `email`, `emailNfe`, `endereco`, `endereco.bairro`, `endereco.cep`, `endereco.complemento`, `endereco.endereco`, `endereco.municipio`, `endereco.numero`, `endereco.pais`, `endereco.uf`, `enderecoCobranca`, `enderecoCobranca.bairro`, `enderecoCobranca.cep`, `enderecoCobranca.complemento`, `enderecoCobranca.endereco`, `enderecoCobranca.municipio`, `enderecoCobranca.numero`, `enderecoCobranca.pais`, `enderecoCobranca.uf`, `estadoCivil`, `fantasia`, `idContato`, `inscricaoEstadual`, `inscricaoMunicipal`, `limiteCredito`, `naturalidade`, `nome`, `nomeMae`, `nomePai`, `observacoes`, `observacoesDoContato`, `profissao`, `regimeTributario`, `rg`, `sexo`, `site`, `situacao`, `telefone`, `telefoneAdicional`, `tipoPessoa`, `tipos`, `vendedor`, `vendedor.id`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `tipoPessoa` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `endereco.bairro` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.info.ObterInfoContaAction` via `regimeTributario` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `tipoPessoa` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `vendedor.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `vendedor.id` (0.7, naming-heuristic)




### GET /contatos/{idContato}/pessoas — `tiny.v3.contatos.ListarContatosContatoAction`

Listar pessoas de contato

- Consome: `idContato`, `limit`, `offset`
- Produz: `itens`, `itens.email`, `itens.id`, `itens.nome`, `itens.ramal`, `itens.setor`, `itens.telefone`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `contato.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.contas-receber.ListarContasReceberAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoStatusCrmAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.CriarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ExcluirContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.contatos.ListarContatosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.contatos.ListarTiposDeContatosAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.expedicao.ListarAgrupamentosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.listas-precos.ListarListasDePrecosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.marcas.ListarMarcasAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.orcamentos.ListarOrcamentosAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.produtos.ListaCustosProdutoAction` (0.6, embedding)

  - Produz: `offset` -> `tiny.v3.servicos.ListarServicosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.tags.ListarTagsAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.usuarios.ListarUsuariosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.vendedores.ListarVendedoresAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.intermediadores.ListarIntermediadoresAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.separacao.ListarSeparacaoAction` via `limit` (0.6, embedding)




### POST /contatos/{idContato}/pessoas — `tiny.v3.contatos.CriarContatoContatoAction`

Criar pessoa de contato

- Consome: `email`, `idContato`, `nome`, `ramal`, `setor`, `telefone`
- Produz: `id`

- Arestas (como produtor):

  - Produz: `contato.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoStatusCrmAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ExcluirContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ListarContatosContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `telefone` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `telefone` (0.6, embedding)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `telefone` (0.6, embedding)




### DELETE /contatos/{idContato}/pessoas/{idPessoa} — `tiny.v3.contatos.ExcluirContatoContatoAction`

Excluir pessoa de contato

- Consome: `idContato`, `idPessoa`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idContato` (0.6, embedding)




### GET /contatos/{idContato}/pessoas/{idPessoa} — `tiny.v3.contatos.ObterContatoContatoAction`

Obter pessoa de contato

- Consome: `idContato`, `idPessoa`
- Produz: `email`, `id`, `nome`, `ramal`, `setor`, `telefone`

- Arestas (como produtor):

  - Produz: `contato.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.AtualizarContatoStatusCrmAction` (0.7, naming-heuristic)

  - Produz: `email` -> `tiny.v3.contatos.CriarContatoAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.CriarContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ExcluirContatoContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ListarContatosContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `contato.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idContato` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idContato` (0.6, embedding)




### PUT /contatos/{idContato}/pessoas/{idPessoa} — `tiny.v3.contatos.AtualizarContatoContatoAction`

Atualizar pessoa de contato

- Consome: `email`, `idContato`, `idPessoa`, `nome`, `ramal`, `setor`, `telefone`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `telefone` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `telefone` (0.6, embedding)

  - Consumido de: `tiny.v3.vendedores.ListarVendedoresAction` via `telefone` (0.6, embedding)




### PUT /contatos/{idContato}/status-crm — `tiny.v3.contatos.AtualizarContatoStatusCrmAction`

Atualizar status CRM do contato

- Consome: `idContato`, `statusCrm`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `statusCrm` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `statusCrm` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contatos.AtualizarContatoAction (tipoPessoa; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contatos.AtualizarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contatos.CriarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contatos.AtualizarContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contatos.AtualizarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contatos.CriarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contatos.ExcluirContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contatos.ListarContatosContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contatos.ObterContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contatos.ObterContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contatos.AtualizarContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contatos.AtualizarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contatos.ExcluirContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contatos.ListarContatosContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contatos.ObterContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contatos.ObterContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contas-receber.ListarContasReceberAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.AtualizarContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.AtualizarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.CriarContatoAction (tipoPessoa; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.CriarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.ExcluirContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.ListarContatosContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.ListarTiposDeContatosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.ObterContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.ObterContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.crm.ListarCrmAssuntoAnotacoesAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.expedicao.ListarAgrupamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.intermediadores.ListarIntermediadoresAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.listas-precos.ListarListasDePrecosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.marcas.ListarMarcasAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.orcamentos.ListarOrcamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.ordem-compra.ListarOrdensCompraAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.produtos.ListaCustosProdutoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.produtos.ListarProdutosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.separacao.ListarSeparacaoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.servicos.ListarServicosAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.tags.ListarTagsAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.usuarios.ListarUsuariosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.vendedores.ListarVendedoresAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contas-receber.ListarContasReceberAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.AtualizarContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.AtualizarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.CriarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.ExcluirContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.ListarContatosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.ListarTiposDeContatosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.ObterContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.ObterContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.expedicao.ListarAgrupamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.listas-precos.ListarListasDePrecosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.marcas.ListarMarcasAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.orcamentos.ListarOrcamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.produtos.ListaCustosProdutoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.servicos.ListarServicosAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.tags.ListarTagsAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.usuarios.ListarUsuariosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.vendedores.ListarVendedoresAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contas-receber.ListarContasReceberAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.AtualizarContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.AtualizarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.CriarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.ExcluirContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.ListarContatosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.ListarContatosContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.ObterContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.ObterContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.expedicao.ListarAgrupamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.intermediadores.ListarIntermediadoresAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.listas-precos.ListarListasDePrecosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.marcas.ListarMarcasAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.orcamentos.ListarOrcamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.produtos.ListaCustosProdutoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.produtos.ListarProdutosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.separacao.ListarSeparacaoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.servicos.ListarServicosAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.tags.ListarTagsAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.usuarios.ListarUsuariosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.vendedores.ListarVendedoresAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (dataVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (dataVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.AtualizarContatoAction (endereco.bairro; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.AtualizarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.CriarContatoAction (endereco.bairro; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.CriarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.ExcluirContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.ListarContatosAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.ListarContatosContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.ObterContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (codigoRastreamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.pedidos.AtualizarPedidoAction (observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.pedidos.CriarPedidoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.servicos.AtualizarServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.servicos.CriarServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contatos.AtualizarContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contatos.AtualizarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contatos.CriarContatoAction (email; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contatos.CriarContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contatos.ExcluirContatoContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contatos.ListarContatosContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contatos.ObterContatoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.pedidos.CriarPedidoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (statusCrm; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.contatos.ExcluirContatoContatoAction (idContato; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.contatos.ObterContatoAction (idContato; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.contatos.ObterContatoContatoAction (idContato; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (statusCrm; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.info.ObterInfoContaAction -> tiny.v3.contatos.AtualizarContatoAction (regimeTributario; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.info.ObterInfoContaAction -> tiny.v3.contatos.CriarContatoAction (regimeTributario; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.intermediadores.ListarIntermediadoresAction -> tiny.v3.contatos.ListarContatosContatoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.contatos.ListarContatosContatoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contatos.AtualizarContatoAction (tipoPessoa; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contatos.AtualizarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contatos.CriarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.contatos.ListarContatosContatoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.contatos.ListarTiposDeContatosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.AtualizarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.CriarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.ListarContatosAction (idVendedor; naming-heuristic 0.7) — pendente validacao dinamica



