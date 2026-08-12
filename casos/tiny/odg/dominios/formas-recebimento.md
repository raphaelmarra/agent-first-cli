# Dominio: formas-recebimento

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contas-receber.ObterContaReceberAction`, `tiny.v3.formas-envio.ListarFormasEnvioAction`, `tiny.v3.formas-pagamento.ListarFormasPagamentoAction`, `tiny.v3.pedidos.ObterPedidoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.formas-envio.ListarFormasEnvioAction`, `tiny.v3.formas-pagamento.ListarFormasPagamentoAction`, `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.pedidos.AtualizarPedidoAction`, `tiny.v3.pedidos.CriarPedidoAction`.

## Endpoints

### GET /formas-recebimento — `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction`

Listar formas de recebimento

- Consome: `limit`, `nome`, `offset`, `situacao`
- Produz: `itens`, `itens.id`, `itens.nome`, `itens.situacao`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `offset` -> `tiny.v3.formas-envio.ListarFormasEnvioAction` (0.6, embedding)

  - Produz: `offset` -> `tiny.v3.formas-pagamento.ListarFormasPagamentoAction` (0.6, embedding)

  - Produz: `idFormaRecebimento` -> `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` (0.7, naming-heuristic)

  - Produz: `formaEnvio.id` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.6, embedding)

  - Produz: `pagamento.formaRecebimento.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.parcelas.formaRecebimento.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.formaRecebimento.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.parcelas.formaRecebimento.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.parcelas.formaRecebimento.id` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.formaRecebimento.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.parcelas.formaRecebimento.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-pagamento.ListarFormasPagamentoAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` via `situacao` (0.6, embedding)




### GET /formas-recebimento/{idFormaRecebimento} — `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction`

Obter forma de recebimento

- Consome: `idFormaRecebimento`
- Produz: `id`, `nome`, `situacao`

- Arestas (como produtor):

  - Produz: `situacao` -> `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` (0.6, embedding)

  - Produz: `pagamento.formaRecebimento.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.parcelas.formaRecebimento.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.formaRecebimento.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.parcelas.formaRecebimento.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.parcelas.formaRecebimento.id` -> `tiny.v3.pedidos.AtualizarPedidoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.formaRecebimento.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.parcelas.formaRecebimento.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `idFormaRecebimento` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-recebimento.ListarFormasRecebimentoAction` via `idFormaRecebimento` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idFormaRecebimento` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.formas-recebimento.ObterFormaRecebimentoAction (idFormaRecebimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.formas-recebimento.ListarFormasRecebimentoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-pagamento.ListarFormasPagamentoAction -> tiny.v3.formas-recebimento.ListarFormasRecebimentoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.formas-envio.ListarFormasEnvioAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.formas-pagamento.ListarFormasPagamentoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.formas-recebimento.ObterFormaRecebimentoAction (idFormaRecebimento; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.pedidos.AtualizarPedidoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.pedidos.CriarPedidoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.pedidos.CriarPedidoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.formas-recebimento.ListarFormasRecebimentoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.pedidos.AtualizarPedidoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.pedidos.CriarPedidoAction (pagamento.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ObterFormaRecebimentoAction -> tiny.v3.pedidos.CriarPedidoAction (pagamento.parcelas.formaRecebimento.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.formas-recebimento.ObterFormaRecebimentoAction (idFormaRecebimento; embedding 0.6) — pendente validacao dinamica



