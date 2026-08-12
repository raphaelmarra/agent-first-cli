# Dominio: intermediadores

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.notas.ObterNotaFiscalAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.pedidos.CriarPedidoAction`.

## Endpoints

### GET /intermediadores — `tiny.v3.intermediadores.ListarIntermediadoresAction`

Listar intermediadores

- Consome: `cnpj`, `limit`, `nome`, `offset`
- Produz: `itens`, `itens.canalVenda`, `itens.cnpj`, `itens.id`, `itens.nome`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `offset` -> `tiny.v3.contatos.ListarContatosContatoAction` (0.6, embedding)

  - Produz: `idIntermediador` -> `tiny.v3.intermediadores.ObterIntermediadorAction` (0.7, naming-heuristic)

  - Produz: `intermediador.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `offset` (0.6, embedding)

  - Consumido de: `tiny.v3.intermediadores.ObterIntermediadorAction` via `cnpj` (0.6, embedding)




### GET /intermediadores/{idIntermediador} — `tiny.v3.intermediadores.ObterIntermediadorAction`

Obter intermediador

- Consome: `idIntermediador`
- Produz: `canalVenda`, `cnpj`, `id`, `nome`

- Arestas (como produtor):

  - Produz: `cnpj` -> `tiny.v3.intermediadores.ListarIntermediadoresAction` (0.6, embedding)

  - Produz: `intermediador.id` -> `tiny.v3.pedidos.CriarPedidoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.intermediadores.ListarIntermediadoresAction` via `idIntermediador` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idIntermediador` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.intermediadores.ListarIntermediadoresAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.intermediadores.ListarIntermediadoresAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.intermediadores.ListarIntermediadoresAction -> tiny.v3.contatos.ListarContatosContatoAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.intermediadores.ListarIntermediadoresAction -> tiny.v3.intermediadores.ObterIntermediadorAction (idIntermediador; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.intermediadores.ListarIntermediadoresAction -> tiny.v3.pedidos.CriarPedidoAction (intermediador.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.intermediadores.ObterIntermediadorAction -> tiny.v3.intermediadores.ListarIntermediadoresAction (cnpj; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.intermediadores.ObterIntermediadorAction -> tiny.v3.pedidos.CriarPedidoAction (intermediador.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.intermediadores.ObterIntermediadorAction (idIntermediador; embedding 0.6) — pendente validacao dinamica



