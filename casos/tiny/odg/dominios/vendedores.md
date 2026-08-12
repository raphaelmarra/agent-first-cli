# Dominio: vendedores

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.contatos.AtualizarContatoAction`, `tiny.v3.contatos.AtualizarContatoContatoAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.notas.ListarNotasFiscaisAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.orcamentos.ListarOrcamentosAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.pedidos.CriarPedidoAction`, `tiny.v3.pedidos.ListarPedidosAction`.

## Endpoints

### GET /vendedores — `tiny.v3.vendedores.ListarVendedoresAction`

Listar vendedores

- Consome: `codigo`, `limit`, `nome`, `offset`
- Produz: `itens`, `itens.contato`, `itens.contato.celular`, `itens.contato.codigo`, `itens.contato.cpfCnpj`, `itens.contato.email`, `itens.contato.endereco`, `itens.contato.endereco.bairro`, `itens.contato.endereco.cep`, `itens.contato.endereco.complemento`, `itens.contato.endereco.endereco`, `itens.contato.endereco.municipio`, `itens.contato.endereco.numero`, `itens.contato.endereco.pais`, `itens.contato.endereco.uf`, `itens.contato.fantasia`, `itens.contato.id`, `itens.contato.inscricaoEstadual`, `itens.contato.nome`, `itens.contato.rg`, `itens.contato.telefone`, `itens.contato.tipoPessoa`, `itens.id`, `itens.situacao`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `vendedor.id` -> `tiny.v3.contatos.AtualizarContatoAction` (0.7, naming-heuristic)

  - Produz: `telefone` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.6, embedding)

  - Produz: `vendedor.id` -> `tiny.v3.contatos.CriarContatoAction` (0.7, naming-heuristic)

  - Produz: `telefone` -> `tiny.v3.contatos.CriarContatoContatoAction` (0.6, embedding)

  - Produz: `idVendedor` -> `tiny.v3.contatos.ListarContatosAction` (0.7, naming-heuristic)

  - Produz: `idVendedor` -> `tiny.v3.notas.ListarNotasFiscaisAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.7, naming-heuristic)

  - Produz: `idVendedor` -> `tiny.v3.orcamentos.ListarOrcamentosAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `vendedor.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)

  - Produz: `idVendedor` -> `tiny.v3.pedidos.ListarPedidosAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.vendedores.ListarVendedoresAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.vendedores.ListarVendedoresAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.vendedores.ListarVendedoresAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.AtualizarContatoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.AtualizarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.CriarContatoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.CriarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.contatos.ListarContatosAction (idVendedor; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.notas.ListarNotasFiscaisAction (idVendedor; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.orcamentos.CriarOrcamentoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.orcamentos.ListarOrcamentosAction (idVendedor; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.pedidos.CriarPedidoAction (vendedor.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.vendedores.ListarVendedoresAction -> tiny.v3.pedidos.ListarPedidosAction (idVendedor; naming-heuristic 0.7) — pendente validacao dinamica



