# Dominio: estoque

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.depositos.ListarDepositosAction`, `tiny.v3.depositos.ObterDepositoAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.pedidos.ObterPedidoAction`, `tiny.v3.produtos.AdicionarAnexosProdutoAction`, `tiny.v3.produtos.AtualizarAnexosProdutoAction`, `tiny.v3.produtos.CriarProdutoAction`, `tiny.v3.produtos.CriarProdutoVariacaoAction`, `tiny.v3.produtos.ListarProdutosAction`, `tiny.v3.produtos.ObterAnexosProdutoAction`, `tiny.v3.produtos.ObterProdutoAction`, `tiny.v3.produtos.ObterProdutoFabricadoAction`, `tiny.v3.produtos.ObterProdutoKitAction`, `tiny.v3.produtos.ObterTagsProdutoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.depositos.ObterDepositoAction`, `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction`, `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction`, `tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction`, `tiny.v3.orcamentos.ExcluirOrcamentoAction`, `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction`, `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction`, `tiny.v3.orcamentos.ObterOrcamentoAction`, `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction`, `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction`, `tiny.v3.produtos.AtualizarProdutoAction`, `tiny.v3.produtos.AtualizarProdutoVariacaoAction`, `tiny.v3.produtos.CriarProdutoAction`.

## Endpoints

### GET /estoque/{idProduto} — `tiny.v3.estoque.ObterProdutoEstoqueAction`

Obter o estoque de um produto

- Consome: `idProduto`
- Produz: `codigo`, `depositos`, `depositos.desconsiderar`, `depositos.disponivel`, `depositos.empresa`, `depositos.id`, `depositos.nome`, `depositos.reservado`, `depositos.saldo`, `disponivel`, `id`, `localizacao`, `nome`, `reservado`, `saldo`, `unidade`

- Arestas (como produtor):

  - Produz: `idDeposito` -> `tiny.v3.depositos.ObterDepositoAction` (0.6, embedding)

  - Produz: `deposito.id` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.6, embedding)

  - Produz: `deposito.id` -> `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction` (0.6, embedding)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.6, embedding)

  - Produz: `estoque.localizacao` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.6, embedding)

  - Produz: `estoque.localizacao` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.6, embedding)

  - Produz: `estoque.localizacao` -> `tiny.v3.produtos.CriarProdutoAction` (0.6, embedding)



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




### POST /estoque/{idProduto} — `tiny.v3.estoque.AtualizarProdutoEstoqueAction`

Atualizar o estoque de um produto

- Consome: `data`, `deposito`, `deposito.id`, `idProduto`, `observacoes`, `precoUnitario`, `quantidade`, `tipo`
- Produz: `idLancamento`

- Arestas (como produtor):

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ExcluirOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.GerarVendaDoOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction` (0.6, embedding)

  - Produz: `idOrcamento` -> `tiny.v3.orcamentos.ObterOrcamentoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `observacoes` (0.6, embedding)

  - Consumido de: `tiny.v3.depositos.ListarDepositosAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.depositos.ObterDepositoAction` via `deposito.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.estoque.ObterProdutoEstoqueAction` via `deposito.id` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `deposito.id` (0.85, schema-match)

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




### GET /estoque/{idProduto}/logs-movimentacao — `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction`

Listar logs de movimentação de estoque (autoria e origem)

- Consome: `dataFim`, `dataInicio`, `idDeposito`, `idProduto`, `limit`, `offset`, `tipo`
- Produz: `limit`, `offset`, `total`


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.depositos.ListarDepositosAction` via `idDeposito` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.depositos.ObterDepositoAction` via `idDeposito` (0.7, naming-heuristic)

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




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idDeposito; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idDeposito; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.AtualizarSituacaoOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.CriarMarcadoresOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.ExcluirMarcadoresOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.ExcluirOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.GerarVendaDoOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.ListarMarcadoresOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.AtualizarProdutoEstoqueAction -> tiny.v3.orcamentos.ObterOrcamentoAction (idOrcamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.depositos.ObterDepositoAction (idDeposito; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (deposito.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.produtos.AtualizarProdutoAction (estoque.localizacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (estoque.localizacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.produtos.CriarProdutoAction (estoque.localizacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.LancarEstoqueNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.LancarEstoqueNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.LancarEstoqueNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.LancarEstoqueNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.CriarOrdemCompraAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ListarOrdensCompraAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterMarcadoresOrdemCompraAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (idOrdemCompra; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (idOrdemCompra; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.CriarOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ListarOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.EstornarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.LancarEstoquePedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AdicionarAnexosProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.AtualizarAnexosProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.CriarProdutoVariacaoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ListarProdutosAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterAnexosProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoFabricadoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoKitAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterTagsProdutoAction -> tiny.v3.estoque.ObterProdutoEstoqueAction (idProduto; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica



