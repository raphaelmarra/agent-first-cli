# Dominio: separacao

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.formas-envio.ListarFormasEnvioAction`, `tiny.v3.formas-envio.ObterFormaEnvioAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.crm.ListarCrmAssuntosAction`, `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction`, `tiny.v3.notas.ListarNotasFiscaisAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction`, `tiny.v3.pedidos.AtualizarItensPedidoAction`, `tiny.v3.pedidos.AtualizarSituacaoPedidoAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction`, `tiny.v3.pedidos.ListarPedidosAction`.

## Endpoints

### GET /separacao — `tiny.v3.separacao.ListarSeparacaoAction`

Listar separações

- Consome: `dataFinal`, `dataInicial`, `idFormaEnvio`, `limit`, `offset`, `orderBy`, `situacao`
- Produz: `itens`, `itens.cliente`, `itens.cliente.celular`, `itens.cliente.codigo`, `itens.cliente.cpfCnpj`, `itens.cliente.email`, `itens.cliente.endereco`, `itens.cliente.endereco.bairro`, `itens.cliente.endereco.cep`, `itens.cliente.endereco.complemento`, `itens.cliente.endereco.endereco`, `itens.cliente.endereco.municipio`, `itens.cliente.endereco.numero`, `itens.cliente.endereco.pais`, `itens.cliente.endereco.uf`, `itens.cliente.fantasia`, `itens.cliente.id`, `itens.cliente.inscricaoEstadual`, `itens.cliente.nome`, `itens.cliente.rg`, `itens.cliente.telefone`, `itens.cliente.tipoPessoa`, `itens.dataCheckout`, `itens.dataCriacao`, `itens.dataEmissao`, `itens.dataSeparacao`, `itens.ecommerce`, `itens.ecommerce.canalVenda`, `itens.ecommerce.id`, `itens.ecommerce.nome`, `itens.ecommerce.numeroPedidoCanalVenda`, `itens.ecommerce.numeroPedidoEcommerce`, `itens.formaEnvio`, `itens.formaEnvio.id`, `itens.formaEnvio.nome`, `itens.id`, `itens.idOrigemVinc`, `itens.notaFiscal`, `itens.notaFiscal.dataEmissao`, `itens.notaFiscal.id`, `itens.notaFiscal.numero`, `itens.notaFiscal.situacao`, `itens.objOrigemVinc`, `itens.situacao`, `itens.venda`, `itens.venda.data`, `itens.venda.id`, `itens.venda.numero`, `itens.venda.situacao`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `offset` -> `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.contatos.ListarContatosContatoAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.contatos.ListarTiposDeContatosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.6, embedding)

  - Produz: `situacao` -> `tiny.v3.pedidos.AtualizarSituacaoPedidoAction` (0.6, embedding)

  - Produz: `situacao` -> `tiny.v3.pedidos.CriarPedidoAction` (0.6, embedding)

  - Produz: `situacao` -> `tiny.v3.pedidos.ListarPedidosAction` (0.6, embedding)

  - Produz: `idSeparacao` -> `tiny.v3.separacao.AlterarSituacaoSeparacaoAction` (0.7, naming-heuristic)

  - Produz: `idSeparacao` -> `tiny.v3.separacao.ObterSeparacaoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `idFormaEnvio` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ObterFormaEnvioAction` via `idFormaEnvio` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `situacao` (0.6, embedding)




### GET /separacao/{idSeparacao} — `tiny.v3.separacao.ObterSeparacaoAction`

Obter separação

- Consome: `idSeparacao`
- Produz: `cliente`, `cliente.celular`, `cliente.codigo`, `cliente.cpfCnpj`, `cliente.email`, `cliente.endereco`, `cliente.endereco.bairro`, `cliente.endereco.cep`, `cliente.endereco.complemento`, `cliente.endereco.endereco`, `cliente.endereco.municipio`, `cliente.endereco.numero`, `cliente.endereco.pais`, `cliente.endereco.uf`, `cliente.fantasia`, `cliente.id`, `cliente.inscricaoEstadual`, `cliente.nome`, `cliente.rg`, `cliente.telefone`, `cliente.tipoPessoa`, `dataCheckout`, `dataCriacao`, `dataSeparacao`, `ecommerce`, `ecommerce.canalVenda`, `ecommerce.id`, `ecommerce.nome`, `ecommerce.numeroPedidoCanalVenda`, `ecommerce.numeroPedidoEcommerce`, `formaEnvio`, `formaEnvio.id`, `formaEnvio.nome`, `formaFrete`, `id`, `idUsuarioEmbalador`, `itens`, `itens.infoAdicional`, `itens.localizacao`, `itens.produto.descricao`, `itens.produto.id`, `itens.produto.sku`, `itens.produto.tipo`, `itens.quantidade`, `itens.unidade`, `notaFiscal`, `notaFiscal.dataEmissao`, `notaFiscal.id`, `notaFiscal.numero`, `notaFiscal.situacao`, `objOrigem`, `situacao`, `situacaoCheckout`, `situacaoOrigem`, `venda`, `venda.data`, `venda.id`, `venda.numero`, `venda.situacao`, `volumes`

- Arestas (como produtor):

  - Produz: `formaEnvio.id` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.85, schema-match)

  - Produz: `situacao` -> `tiny.v3.notas.ListarNotasFiscaisAction` (0.6, embedding)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.85, schema-match)

  - Produz: `itens.produto.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.85, schema-match)

  - Produz: `itens.produto.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `formaEnvio.id` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.85, schema-match)

  - Produz: `itens.infoAdicional` -> `tiny.v3.pedidos.AtualizarItensPedidoAction` (0.85, schema-match)

  - Produz: `situacao` -> `tiny.v3.pedidos.AtualizarSituacaoPedidoAction` (0.6, embedding)

  - Produz: `ecommerce.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.85, schema-match)

  - Produz: `itens.quantidade` -> `tiny.v3.pedidos.GerarOrdemProducaoPedidoAction` (0.85, schema-match)

  - Produz: `situacao` -> `tiny.v3.pedidos.ListarPedidosAction` (0.6, embedding)

  - Produz: `idSeparacao` -> `tiny.v3.separacao.AlterarSituacaoSeparacaoAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.separacao.ListarSeparacaoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.separacao.ListarSeparacaoAction` via `idSeparacao` (0.7, naming-heuristic)




### PUT /separacao/{idSeparacao}/situacao — `tiny.v3.separacao.AlterarSituacaoSeparacaoAction`

Alterar situação da separação

- Consome: `idSeparacao`, `situacao`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.separacao.ListarSeparacaoAction` via `idSeparacao` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.separacao.ObterSeparacaoAction` via `idSeparacao` (0.7, naming-heuristic)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.separacao.ListarSeparacaoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.separacao.ListarSeparacaoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.separacao.ListarSeparacaoAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.separacao.ListarSeparacaoAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.contatos.ListarContatosContatoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.contatos.ListarTiposDeContatosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.crm.ListarCrmAssuntosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.pedidos.CriarPedidoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.pedidos.ListarPedidosAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.separacao.AlterarSituacaoSeparacaoAction (idSeparacao; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.separacao.ObterSeparacaoAction (idSeparacao; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.notas.ListarNotasFiscaisAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.orcamentos.CriarOrcamentoAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.produto.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.infoAdicional; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.CriarPedidoAction (ecommerce.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.GerarOrdemProducaoPedidoAction (itens.quantidade; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.ListarPedidosAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.separacao.AlterarSituacaoSeparacaoAction (idSeparacao; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.separacao.ListarSeparacaoAction (situacao; embedding 0.6) — pendente validacao dinamica



