# Dominio: usuarios

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.crm.CriarCrmAssuntoAnotacaoAction`, `tiny.v3.crm.ListarCrmAssuntoAcoesAction`, `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction`, `tiny.v3.crm.ListarCrmAssuntosAction`.

## Endpoints

### GET /usuarios — `tiny.v3.usuarios.ListarUsuariosAction`

Listar usuários

- Consome: `id`, `limit`, `nome`, `offset`, `tipo`
- Produz: `itens.email`, `itens.emailComunicacao`, `itens.id`, `itens.nome`, `itens.tipo`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `idUsuario` -> `tiny.v3.crm.CriarCrmAssuntoAnotacaoAction` (0.7, naming-heuristic)

  - Produz: `idUsuario` -> `tiny.v3.crm.ListarCrmAssuntoAcoesAction` (0.7, naming-heuristic)

  - Produz: `idUsuario` -> `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction` (0.7, naming-heuristic)

  - Produz: `idUsuario` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.usuarios.ListarUsuariosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.usuarios.ListarUsuariosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.usuarios.ListarUsuariosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.usuarios.ListarUsuariosAction -> tiny.v3.crm.CriarCrmAssuntoAnotacaoAction (idUsuario; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.usuarios.ListarUsuariosAction -> tiny.v3.crm.ListarCrmAssuntoAcoesAction (idUsuario; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.usuarios.ListarUsuariosAction -> tiny.v3.crm.ListarCrmAssuntoAnotacoesAction (idUsuario; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.usuarios.ListarUsuariosAction -> tiny.v3.crm.ListarCrmAssuntosAction (idUsuario; naming-heuristic 0.7) — pendente validacao dinamica



