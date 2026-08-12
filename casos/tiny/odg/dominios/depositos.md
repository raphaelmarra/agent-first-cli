# Dominio: depositos

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.estoque.ObterProdutoEstoqueAction`, `tiny.v3.pedidos.ObterPedidoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.estoque.AtualizarProdutoEstoqueAction`, `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction`, `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction`, `tiny.v3.pedidos.CriarPedidoAction`.

## Endpoints

### GET /depositos — `tiny.v3.depositos.ListarDepositosAction`

Listar depósitos de estoque

- Consome: —
- Produz: `desconsideraSaldo`, `descricao`, `id`, `padrao`, `possuiReserva`, `tipo`

- Arestas (como produtor):

  - Produz: `idDeposito` -> `tiny.v3.depositos.ObterDepositoAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idDeposito` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)





### GET /depositos/{idDeposito} — `tiny.v3.depositos.ObterDepositoAction`

Obter depósito de estoque por ID

- Consome: `idDeposito`
- Produz: `desconsideraSaldo`, `descricao`, `id`, `padrao`, `possuiReserva`, `tipo`

- Arestas (como produtor):

  - Produz: `deposito.id` -> `tiny.v3.estoque.AtualizarProdutoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `idDeposito` -> `tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `deposito.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.depositos.ListarDepositosAction` via `idDeposito` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.estoque.ObterProdutoEstoqueAction` via `idDeposito` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterPedidoAction` via `idDeposito` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.depositos.ObterDepositoAction (idDeposito; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idDeposito; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ListarDepositosAction -> tiny.v3.pedidos.CriarPedidoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.estoque.AtualizarProdutoEstoqueAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.estoque.ListarLogsMovimentacaoEstoqueAction (idDeposito; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-compra.LancarEstoqueOrdemCompraAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.depositos.ObterDepositoAction -> tiny.v3.pedidos.CriarPedidoAction (deposito.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.estoque.ObterProdutoEstoqueAction -> tiny.v3.depositos.ObterDepositoAction (idDeposito; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.depositos.ObterDepositoAction (idDeposito; embedding 0.6) — pendente validacao dinamica



