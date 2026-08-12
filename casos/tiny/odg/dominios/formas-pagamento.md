# Dominio: formas-pagamento

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contas-pagar.ObterContaPagarAction`, `tiny.v3.formas-envio.ListarFormasEnvioAction`, `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.pedidos.ObterPedidoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.formas-envio.ListarFormasEnvioAction`, `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction`.

## Endpoints

### GET /formas-pagamento — `tiny.v3.formas-pagamento.ListarFormasPagamentoAction`

Listar formas de pagamento

- Consome: `limit`, `nome`, `offset`, `situacao`
- Produz: `itens`, `itens.id`, `itens.nome`, `itens.situacao`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `offset` -> `tiny.v3.formas-envio.ListarFormasEnvioAction` (0.6, embedding)

  - Produz: `idFormaPagamento` -> `tiny.v3.formas-pagamento.ObterFormaPagamentoAction` (0.7, naming-heuristic)

  - Produz: `offset` -> `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-pagamento.ObterFormaPagamentoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `offset` (0.6, embedding)




### GET /formas-pagamento/{idFormaPagamento} — `tiny.v3.formas-pagamento.ObterFormaPagamentoAction`

Obter forma de pagamento

- Consome: `idFormaPagamento`
- Produz: `id`, `nome`, `situacao`

- Arestas (como produtor):

  - Produz: `situacao` -> `tiny.v3.formas-pagamento.ListarFormasPagamentoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `idFormaPagamento` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-pagamento.ListarFormasPagamentoAction` via `idFormaPagamento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idFormaPagamento` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idFormaPagamento` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.formas-pagamento.ObterFormaPagamentoAction (idFormaPagamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.formas-pagamento.ListarFormasPagamentoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-pagamento.ListarFormasPagamentoAction -> tiny.v3.formas-envio.ListarFormasEnvioAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-pagamento.ListarFormasPagamentoAction -> tiny.v3.formas-pagamento.ObterFormaPagamentoAction (idFormaPagamento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-pagamento.ListarFormasPagamentoAction -> tiny.v3.formas-recebimento.ListarFormasRecebimentoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-pagamento.ObterFormaPagamentoAction -> tiny.v3.formas-pagamento.ListarFormasPagamentoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.formas-pagamento.ListarFormasPagamentoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.formas-pagamento.ObterFormaPagamentoAction (idFormaPagamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.formas-pagamento.ObterFormaPagamentoAction (idFormaPagamento; embedding 0.6) — pendente validacao dinamica



