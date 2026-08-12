# Dominio: expedicao

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.formas-envio.ListarFormasEnvioAction`, `tiny.v3.formas-envio.ObterFormaEnvioAction`, `tiny.v3.notas.ObterItemNotaFiscalAction`, `tiny.v3.pedidos.ObterMarcadoresPedidoAction`, `tiny.v3.produtos.ObterProdutoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction`, `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction`, `tiny.v3.pedidos.AtualizarSituacaoPedidoAction`.

## Endpoints

### GET /expedicao — `tiny.v3.expedicao.ListarAgrupamentosAction`

Listar agrupamentos de expedição

- Consome: `dataFinal`, `dataInicial`, `idFormaEnvio`, `limit`, `offset`, `orderBy`
- Produz: `itens.data`, `itens.formaEnvio`, `itens.formaEnvio.id`, `itens.formaEnvio.nome`, `itens.id`, `itens.identificacao`, `itens.quantidadeObjetos`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `idsPedidos` -> `tiny.v3.expedicao.AdicionarOrigensAgrupamentoAction` (0.6, embedding)

  - Produz: `idExpedicao` -> `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction` (0.7, naming-heuristic)

  - Produz: `idAgrupamento` -> `tiny.v3.expedicao.ConcluirAgrupamentoAction` (0.6, embedding)

  - Produz: `idsPedidos` -> `tiny.v3.expedicao.CriarAgrupamentoAction` (0.6, embedding)

  - Produz: `idAgrupamento` -> `tiny.v3.expedicao.ObterAgrupamentoAction` (0.6, embedding)

  - Produz: `idAgrupamento` -> `tiny.v3.expedicao.ObterEtiquetasAgrupamentoAction` (0.6, embedding)

  - Produz: `idExpedicao` -> `tiny.v3.expedicao.ObterEtiquetasExpedicaoAgrupamentoAction` (0.7, naming-heuristic)

  - Produz: `formaEnvio.id` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.formas-envio.ListarFormasEnvioAction` via `idFormaEnvio` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.formas-envio.ObterFormaEnvioAction` via `idFormaEnvio` (0.7, naming-heuristic)




### POST /expedicao — `tiny.v3.expedicao.CriarAgrupamentoAction`

Criar agrupamento de expedição

- Consome: `idsNotasFiscais`, `idsPedidos`, `objetosAvulsos.data`, `objetosAvulsos.descricao`, `objetosAvulsos.destinatario.id`, `objetosAvulsos.logistica.codigoRastreio`, `objetosAvulsos.logistica.formaFrete`, `objetosAvulsos.logistica.formaFrete.id`, `objetosAvulsos.logistica.possuiAvisoRecebimento`, `objetosAvulsos.logistica.possuiValorDeclarado`, `objetosAvulsos.logistica.urlRastreio`, `objetosAvulsos.logistica.valorDeclarado`, `objetosAvulsos.volume.altura`, `objetosAvulsos.volume.comprimento`, `objetosAvulsos.volume.diametro`, `objetosAvulsos.volume.embalagem`, `objetosAvulsos.volume.embalagem.id`, `objetosAvulsos.volume.embalagem.tipo`, `objetosAvulsos.volume.largura`, `objetosAvulsos.volume.pesoBruto`
- Produz: `id`

- Arestas (como produtor):

  - Produz: `idsNotasFiscais` -> `tiny.v3.expedicao.AdicionarOrigensAgrupamentoAction` (0.6, embedding)

  - Produz: `idExpedicao` -> `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction` (0.7, naming-heuristic)

  - Produz: `idAgrupamento` -> `tiny.v3.expedicao.ObterAgrupamentoAction` (0.6, embedding)

  - Produz: `idExpedicao` -> `tiny.v3.expedicao.ObterEtiquetasExpedicaoAgrupamentoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.expedicao.ListarAgrupamentosAction` via `idsPedidos` (0.6, embedding)

  - Consumido de: `tiny.v3.expedicao.ObterAgrupamentoAction` via `objetosAvulsos.volume.embalagem.tipo` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `objetosAvulsos.volume.embalagem.tipo` (0.6, embedding)




### GET /expedicao/{idAgrupamento} — `tiny.v3.expedicao.ObterAgrupamentoAction`

Obter agrupamento de expedição

- Consome: `idAgrupamento`
- Produz: `data`, `expedicoes.data`, `expedicoes.dataEmissao`, `expedicoes.destinatario`, `expedicoes.destinatario.celular`, `expedicoes.destinatario.codigo`, `expedicoes.destinatario.cpfCnpj`, `expedicoes.destinatario.email`, `expedicoes.destinatario.endereco`, `expedicoes.destinatario.endereco.bairro`, `expedicoes.destinatario.endereco.cep`, `expedicoes.destinatario.endereco.complemento`, `expedicoes.destinatario.endereco.endereco`, `expedicoes.destinatario.endereco.municipio`, `expedicoes.destinatario.endereco.numero`, `expedicoes.destinatario.endereco.pais`, `expedicoes.destinatario.endereco.uf`, `expedicoes.destinatario.fantasia`, `expedicoes.destinatario.id`, `expedicoes.destinatario.inscricaoEstadual`, `expedicoes.destinatario.nome`, `expedicoes.destinatario.rg`, `expedicoes.destinatario.telefone`, `expedicoes.destinatario.tipoPessoa`, `expedicoes.id`, `expedicoes.idObjeto`, `expedicoes.logistica.codigoRastreio`, `expedicoes.logistica.formaFrete`, `expedicoes.logistica.formaFrete.id`, `expedicoes.logistica.formaFrete.nome`, `expedicoes.logistica.possuiAvisoRecebimento`, `expedicoes.logistica.possuiValorDeclarado`, `expedicoes.logistica.transportador.id`, `expedicoes.logistica.transportador.nome`, `expedicoes.logistica.urlRastreio`, `expedicoes.logistica.valorDeclarado`, `expedicoes.notaFiscal.data`, `expedicoes.notaFiscal.id`, `expedicoes.notaFiscal.numero`, `expedicoes.notaFiscal.situacao`, `expedicoes.situacao`, `expedicoes.tipoObjeto`, `expedicoes.venda.data`, `expedicoes.venda.id`, `expedicoes.venda.numero`, `expedicoes.venda.situacao`, `expedicoes.volume.altura`, `expedicoes.volume.comprimento`, `expedicoes.volume.diametro`, `expedicoes.volume.embalagem`, `expedicoes.volume.embalagem.descricao`, `expedicoes.volume.embalagem.id`, `expedicoes.volume.embalagem.tipo`, `expedicoes.volume.largura`, `expedicoes.volume.pesoBruto`, `expedicoes.volume.quantidadeVolumes`, `formaEnvio`, `formaEnvio.id`, `formaEnvio.nome`, `id`, `identificacao`

- Arestas (como produtor):

  - Produz: `objetosAvulsos.volume.embalagem.tipo` -> `tiny.v3.expedicao.AdicionarOrigensAgrupamentoAction` (0.6, embedding)

  - Produz: `idExpedicao` -> `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction` (0.7, naming-heuristic)

  - Produz: `idAgrupamento` -> `tiny.v3.expedicao.ConcluirAgrupamentoAction` (0.6, embedding)

  - Produz: `objetosAvulsos.volume.embalagem.tipo` -> `tiny.v3.expedicao.CriarAgrupamentoAction` (0.6, embedding)

  - Produz: `idAgrupamento` -> `tiny.v3.expedicao.ObterEtiquetasAgrupamentoAction` (0.6, embedding)

  - Produz: `idExpedicao` -> `tiny.v3.expedicao.ObterEtiquetasExpedicaoAgrupamentoAction` (0.7, naming-heuristic)

  - Produz: `formaEnvio.id` -> `tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction` (0.85, schema-match)

  - Produz: `formaEnvio.id` -> `tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction` (0.85, schema-match)

  - Produz: `situacao` -> `tiny.v3.pedidos.AtualizarSituacaoPedidoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.expedicao.CriarAgrupamentoAction` via `idAgrupamento` (0.6, embedding)

  - Consumido de: `tiny.v3.expedicao.ListarAgrupamentosAction` via `idAgrupamento` (0.6, embedding)




### POST /expedicao/{idAgrupamento}/concluir — `tiny.v3.expedicao.ConcluirAgrupamentoAction`

Concluir um agrupamento de expedição

- Consome: `idAgrupamento`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.expedicao.ListarAgrupamentosAction` via `idAgrupamento` (0.6, embedding)

  - Consumido de: `tiny.v3.expedicao.ObterAgrupamentoAction` via `idAgrupamento` (0.6, embedding)




### GET /expedicao/{idAgrupamento}/etiquetas — `tiny.v3.expedicao.ObterEtiquetasAgrupamentoAction`

Obter etiquetas de um agrupamento de expedição

- Consome: `idAgrupamento`
- Produz: `urls`


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.expedicao.ListarAgrupamentosAction` via `idAgrupamento` (0.6, embedding)

  - Consumido de: `tiny.v3.expedicao.ObterAgrupamentoAction` via `idAgrupamento` (0.6, embedding)




### PUT /expedicao/{idAgrupamento}/expedicao/{idExpedicao} — `tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction`

Alterar uma expedição dentro de um agrupamento

- Consome: `descricao`, `idAgrupamento`, `idExpedicao`, `logistica.codigoRastreio`, `logistica.formaFrete`, `logistica.formaFrete.id`, `logistica.possuiAvisoRecebimento`, `logistica.possuiValorDeclarado`, `logistica.urlRastreio`, `logistica.valorDeclarado`, `volume.altura`, `volume.comprimento`, `volume.diametro`, `volume.embalagem`, `volume.embalagem.id`, `volume.embalagem.tipo`, `volume.largura`, `volume.pesoBruto`, `volume.quantidadeVolumes`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.expedicao.CriarAgrupamentoAction` via `idExpedicao` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.expedicao.ListarAgrupamentosAction` via `idExpedicao` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.expedicao.ObterAgrupamentoAction` via `idExpedicao` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.pedidos.ObterMarcadoresPedidoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `volume.embalagem.tipo` (0.6, embedding)




### GET /expedicao/{idAgrupamento}/expedicao/{idExpedicao}/etiquetas — `tiny.v3.expedicao.ObterEtiquetasExpedicaoAgrupamentoAction`

Obter etiquetas de uma expedição dentro de um agrupamento

- Consome: `idAgrupamento`, `idExpedicao`
- Produz: `urls`


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.expedicao.CriarAgrupamentoAction` via `idExpedicao` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.expedicao.ListarAgrupamentosAction` via `idExpedicao` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.expedicao.ObterAgrupamentoAction` via `idExpedicao` (0.7, naming-heuristic)




### POST /expedicao/{idAgrupamento}/origens — `tiny.v3.expedicao.AdicionarOrigensAgrupamentoAction`

Adicionar origens a um agrupamento de expedição

- Consome: `idAgrupamento`, `idsNotasFiscais`, `idsPedidos`, `objetosAvulsos.data`, `objetosAvulsos.descricao`, `objetosAvulsos.destinatario.id`, `objetosAvulsos.logistica.codigoRastreio`, `objetosAvulsos.logistica.formaFrete`, `objetosAvulsos.logistica.formaFrete.id`, `objetosAvulsos.logistica.possuiAvisoRecebimento`, `objetosAvulsos.logistica.possuiValorDeclarado`, `objetosAvulsos.logistica.urlRastreio`, `objetosAvulsos.logistica.valorDeclarado`, `objetosAvulsos.volume.altura`, `objetosAvulsos.volume.comprimento`, `objetosAvulsos.volume.diametro`, `objetosAvulsos.volume.embalagem`, `objetosAvulsos.volume.embalagem.id`, `objetosAvulsos.volume.embalagem.tipo`, `objetosAvulsos.volume.largura`, `objetosAvulsos.volume.pesoBruto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.expedicao.CriarAgrupamentoAction` via `idsNotasFiscais` (0.6, embedding)

  - Consumido de: `tiny.v3.expedicao.ListarAgrupamentosAction` via `idsPedidos` (0.6, embedding)

  - Consumido de: `tiny.v3.expedicao.ObterAgrupamentoAction` via `objetosAvulsos.volume.embalagem.tipo` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.expedicao.ListarAgrupamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.expedicao.ListarAgrupamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.expedicao.ListarAgrupamentosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.CriarAgrupamentoAction -> tiny.v3.expedicao.AdicionarOrigensAgrupamentoAction (idsNotasFiscais; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.CriarAgrupamentoAction -> tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction (idExpedicao; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.CriarAgrupamentoAction -> tiny.v3.expedicao.ObterAgrupamentoAction (idAgrupamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.CriarAgrupamentoAction -> tiny.v3.expedicao.ObterEtiquetasExpedicaoAgrupamentoAction (idExpedicao; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.expedicao.AdicionarOrigensAgrupamentoAction (idsPedidos; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction (idExpedicao; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.expedicao.ConcluirAgrupamentoAction (idAgrupamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.expedicao.CriarAgrupamentoAction (idsPedidos; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.expedicao.ObterAgrupamentoAction (idAgrupamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.expedicao.ObterEtiquetasAgrupamentoAction (idAgrupamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.expedicao.ObterEtiquetasExpedicaoAgrupamentoAction (idExpedicao; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.expedicao.AdicionarOrigensAgrupamentoAction (objetosAvulsos.volume.embalagem.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction (idExpedicao; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.expedicao.ConcluirAgrupamentoAction (idAgrupamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.expedicao.CriarAgrupamentoAction (objetosAvulsos.volume.embalagem.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.expedicao.ObterEtiquetasAgrupamentoAction (idAgrupamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.expedicao.ObterEtiquetasExpedicaoAgrupamentoAction (idExpedicao; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.pedidos.AtualizarSituacaoPedidoAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.expedicao.ListarAgrupamentosAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.expedicao.ListarAgrupamentosAction (idFormaEnvio; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.expedicao.AlterarExpedicaoAgrupamentoAction (volume.embalagem.tipo; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.expedicao.CriarAgrupamentoAction (objetosAvulsos.volume.embalagem.tipo; embedding 0.6) — pendente validacao dinamica



