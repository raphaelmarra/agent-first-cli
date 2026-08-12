# Dominio: formas-envio

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.formas-pagamento.ListarFormasPagamentoAction`, `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.expedicao.ListarAgrupamentosAction`, `tiny.v3.formas-pagamento.ListarFormasPagamentoAction`, `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction`, `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction`, `tiny.v3.notas.ListarNotasFiscaisAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.separacao.ListarSeparacaoAction`.

## Endpoints

### GET /formas-envio — `tiny.v3.formas-envio.ListarFormasEnvioAction`

Listar formas de envio

- Consome: `limit`, `nome`, `offset`, `situacao`, `tipo`
- Produz: `itens`, `itens.gatewayLogistico`, `itens.gatewayLogistico.id`, `itens.gatewayLogistico.nome`, `itens.id`, `itens.nome`, `itens.situacao`, `itens.tipo`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `idFormaEnvio` -> `tiny.v3.expedicao.ListarAgrupamentosAction` (0.7, naming-heuristic)

  - Produz: `idFormaEnvio` -> `tiny.v3.formas-envio.ObterFormaEnvioAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.formas-pagamento.ListarFormasPagamentoAction` (0.6, embedding)

  - Produz: `offset` -> `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` (0.6, embedding)

  - Produz: `formaEnvio.id` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idFormaEnvio` -> `tiny.v3.notas.ListarNotasFiscaisAction` (0.7, naming-heuristic)

  - Produz: `transportador.formaEnvio.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `transportador.formaEnvio.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `formaEnvio.id` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.7, naming-heuristic)

  - Produz: `transportador.formaEnvio.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `idFormaEnvio` -> `tiny.v3.separacao.ListarSeparacaoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.formas-envio.ObterFormaEnvioAction` via `tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-pagamento.ListarFormasPagamentoAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `offset` (0.6, embedding)




### GET /formas-envio/{idFormaEnvio} — `tiny.v3.formas-envio.ObterFormaEnvioAction`

Obter forma de envio

- Consome: `idFormaEnvio`
- Produz: `formasFrete`, `formasFrete.codigo`, `formasFrete.codigoExterno`, `formasFrete.id`, `formasFrete.nome`, `formasFrete.tipoEntrega`, `gatewayLogistico`, `gatewayLogistico.id`, `gatewayLogistico.nome`, `id`, `nome`, `situacao`, `tipo`

- Arestas (como produtor):

  - Produz: `idFormaEnvio` -> `tiny.v3.expedicao.ListarAgrupamentosAction` (0.7, naming-heuristic)

  - Produz: `tipo` -> `tiny.v3.formas-envio.ListarFormasEnvioAction` (0.6, embedding)

  - Produz: `formaEnvio.id` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.7, naming-heuristic)

  - Produz: `idFormaEnvio` -> `tiny.v3.notas.ListarNotasFiscaisAction` (0.7, naming-heuristic)

  - Produz: `transportador.formaEnvio.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `transportador.formaEnvio.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `formaEnvio.id` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.7, naming-heuristic)

  - Produz: `transportador.formaEnvio.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `idFormaEnvio` -> `tiny.v3.separacao.ListarSeparacaoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `idFormaEnvio` (0.7, naming-heuristic)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Dominio divergente em GET /formas-envio/{idFormaEnvio}: inventario='logistica' vs grafo='formaenvio'

- [ ] Dominio divergente em GET /formas-envio: inventario='logistica' vs grafo='formaenvio'

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.expedicao.ListarAgrupamentosAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.formas-envio.ObterFormaEnvioAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.formas-pagamento.ListarFormasPagamentoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.formas-recebimento.ListarFormasRecebimentoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.notas.ListarNotasFiscaisAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.orcamentos.CriarOrcamentoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.pedidos.CriarPedidoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.separacao.ListarSeparacaoAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.expedicao.ListarAgrupamentosAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.formas-envio.ListarFormasEnvioAction (tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.notas.ListarNotasFiscaisAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.orcamentos.CriarOrcamentoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.pedidos.CriarPedidoAction (transportador.formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.separacao.ListarSeparacaoAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-pagamento.ListarFormasPagamentoAction -> tiny.v3.formas-envio.ListarFormasEnvioAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.formas-envio.ListarFormasEnvioAction (offset; embedding 0.6) — pendente validacao dinamica



