# Dominio: info

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio produz dados consumidos fora dele: `tiny.v3.contatos.AtualizarContatoAction`, `tiny.v3.contatos.CriarContatoAction`.

## Endpoints

### GET /info — `tiny.v3.info.ObterInfoContaAction`

Obter informações da conta da empresa

- Consome: —
- Produz: `cpfCnpj`, `email`, `enderecoEmpresa`, `enderecoEmpresa.bairro`, `enderecoEmpresa.cep`, `enderecoEmpresa.complemento`, `enderecoEmpresa.endereco`, `enderecoEmpresa.municipio`, `enderecoEmpresa.numero`, `enderecoEmpresa.pais`, `enderecoEmpresa.uf`, `fantasia`, `fone`, `inscricaoEstadual`, `razaoSocial`, `regimeTributario`

- Arestas (como produtor):

  - Produz: `regimeTributario` -> `tiny.v3.contatos.AtualizarContatoAction` (0.6, embedding)

  - Produz: `regimeTributario` -> `tiny.v3.contatos.CriarContatoAction` (0.6, embedding)





## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Dominio divergente em GET /info: inventario='dadoempresa' vs grafo='info'

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (codigoRastreamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ListarAgrupamentosAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.expedicao.ObterAgrupamentoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ListarFormasEnvioAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-envio.ObterFormaEnvioAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.formas-recebimento.ListarFormasRecebimentoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.info.ObterInfoContaAction -> tiny.v3.contatos.AtualizarContatoAction (regimeTributario; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.info.ObterInfoContaAction -> tiny.v3.contatos.CriarContatoAction (regimeTributario; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (pesoBruto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (codigoRastreamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.CriarPedidoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.GerarNotaFiscalPedidoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ListarPedidosAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterMarcadoresPedidoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (pesoLiquido; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (idPedido; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.pedidos.ObterPedidoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.infoAdicional; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.notas.AtualizarInfoRastreamentoNotaFiscalAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.AtualizarInfoRastreamentoPedidoAction (formaEnvio.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ObterSeparacaoAction -> tiny.v3.pedidos.AtualizarItensPedidoAction (itens.infoAdicional; schema-match 0.85) — pendente validacao dinamica



