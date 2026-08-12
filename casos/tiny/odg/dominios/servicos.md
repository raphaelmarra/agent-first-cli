# Dominio: servicos

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.ordem-servico.ObterOrdemServicoAction`, `tiny.v3.produtos.ObterProdutoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.listas-precos.AtualizarListaDePrecosAction`, `tiny.v3.listas-precos.CriarListaDePrecosAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction`, `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction`, `tiny.v3.ordem-servico.LancarContasOrdemServicoAction`, `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction`, `tiny.v3.ordem-servico.ListarOrdemServicoAction`, `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction`.

## Endpoints

### GET /servicos — `tiny.v3.servicos.ListarServicosAction`

Listar serviços

- Consome: `codigo`, `limit`, `nome`, `offset`, `orderBy`, `situacao`
- Produz: `itens.codigo`, `itens.codigoListaServicos`, `itens.descricaoComplementar`, `itens.id`, `itens.nbs`, `itens.nome`, `itens.observacoes`, `itens.preco`, `itens.situacao`, `itens.tipoItemSped`, `itens.unidade`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `itens.preco` -> `tiny.v3.listas-precos.AtualizarListaDePrecosAction` (0.85, schema-match)

  - Produz: `itens.preco` -> `tiny.v3.listas-precos.CriarListaDePrecosAction` (0.85, schema-match)

  - Produz: `servicos.servico.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `servicos.servico.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `limit` -> `tiny.v3.ordem-servico.ListarOrdemServicoAction` (0.6, embedding)

  - Produz: `idServico` -> `tiny.v3.servicos.AtualizarServicoAction` (0.7, naming-heuristic)

  - Produz: `codigoListaServicos` -> `tiny.v3.servicos.CriarServicoAction` (0.6, embedding)

  - Produz: `idServico` -> `tiny.v3.servicos.ExcluirServicoAction` (0.7, naming-heuristic)

  - Produz: `idServico` -> `tiny.v3.servicos.ObterServicoAction` (0.7, naming-heuristic)

  - Produz: `idServico` -> `tiny.v3.servicos.TransformarServicoEmProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `offset` (0.6, embedding)




### POST /servicos — `tiny.v3.servicos.CriarServicoAction`

Criar serviço

- Consome: `codigo`, `codigoListaServicos`, `descricaoComplementar`, `nbs`, `nome`, `observacoes`, `preco`, `situacao`, `tipoItemSped`, `unidade`
- Produz: `codigo`, `descricao`, `id`

- Arestas (como produtor):

  - Produz: `servicos.servico.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `servicos.servico.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idServico` -> `tiny.v3.servicos.AtualizarServicoAction` (0.7, naming-heuristic)

  - Produz: `idServico` -> `tiny.v3.servicos.ExcluirServicoAction` (0.7, naming-heuristic)

  - Produz: `idServico` -> `tiny.v3.servicos.ObterServicoAction` (0.7, naming-heuristic)

  - Produz: `idServico` -> `tiny.v3.servicos.TransformarServicoEmProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `codigoListaServicos` (0.6, embedding)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `codigo` (0.6, embedding)




### DELETE /servicos/{idServico} — `tiny.v3.servicos.ExcluirServicoAction`

Excluir serviço

- Consome: `idServico`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.servicos.CriarServicoAction` via `idServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `idServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `idServico` (0.7, naming-heuristic)




### GET /servicos/{idServico} — `tiny.v3.servicos.ObterServicoAction`

Obter serviço

- Consome: `idServico`
- Produz: `codigo`, `codigoListaServicos`, `descricaoComplementar`, `id`, `nbs`, `nome`, `observacoes`, `preco`, `situacao`, `tipoItemSped`, `unidade`

- Arestas (como produtor):

  - Produz: `servicos.servico.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `servicos.servico.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarContasOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction` (0.6, embedding)

  - Produz: `idOrdemServico` -> `tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction` (0.6, embedding)

  - Produz: `idServico` -> `tiny.v3.servicos.AtualizarServicoAction` (0.7, naming-heuristic)

  - Produz: `codigo` -> `tiny.v3.servicos.CriarServicoAction` (0.6, embedding)

  - Produz: `idServico` -> `tiny.v3.servicos.ExcluirServicoAction` (0.7, naming-heuristic)

  - Produz: `idServico` -> `tiny.v3.servicos.TransformarServicoEmProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.servicos.CriarServicoAction` via `idServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `idServico` (0.7, naming-heuristic)




### PUT /servicos/{idServico} — `tiny.v3.servicos.AtualizarServicoAction`

Atualizar serviço

- Consome: `codigo`, `codigoListaServicos`, `descricaoComplementar`, `idServico`, `nbs`, `nome`, `observacoes`, `preco`, `situacao`, `tipoItemSped`, `unidade`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `observacoes` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.servicos.CriarServicoAction` via `idServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `idServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `idServico` (0.7, naming-heuristic)




### POST /servicos/{idServico}/transformar-produto — `tiny.v3.servicos.TransformarServicoEmProdutoAction`

Transformar serviço em produto

- Consome: `idServico`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.servicos.CriarServicoAction` via `idServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ListarServicosAction` via `idServico` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.servicos.ObterServicoAction` via `idServico` (0.7, naming-heuristic)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.servicos.ListarServicosAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.servicos.ListarServicosAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.servicos.ListarServicosAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.servicos.AtualizarServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.servicos.CriarServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (servicos.servico.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.servicos.AtualizarServicoAction (observacoes; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.servicos.AtualizarServicoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.CriarServicoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.CriarServicoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.CriarServicoAction -> tiny.v3.servicos.AtualizarServicoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.CriarServicoAction -> tiny.v3.servicos.ExcluirServicoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.CriarServicoAction -> tiny.v3.servicos.ObterServicoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.CriarServicoAction -> tiny.v3.servicos.TransformarServicoEmProdutoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.listas-precos.AtualizarListaDePrecosAction (itens.preco; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.listas-precos.CriarListaDePrecosAction (itens.preco; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.ordem-servico.ListarOrdemServicoAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.servicos.AtualizarServicoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.servicos.CriarServicoAction (codigoListaServicos; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.servicos.ExcluirServicoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.servicos.ObterServicoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ListarServicosAction -> tiny.v3.servicos.TransformarServicoEmProdutoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (servicos.servico.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.ExcluirMarcadoresOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.GerarNotaFiscalOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.LancarContasOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.LancarEstoqueOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.ordem-servico.ObterMarcadoresOrdemServicoAction (idOrdemServico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.servicos.AtualizarServicoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.servicos.CriarServicoAction (codigo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.servicos.ExcluirServicoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.servicos.ObterServicoAction -> tiny.v3.servicos.TransformarServicoEmProdutoAction (idServico; naming-heuristic 0.7) — pendente validacao dinamica



