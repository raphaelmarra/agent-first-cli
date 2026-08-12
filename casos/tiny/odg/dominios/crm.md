# Dominio: crm

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.contatos.ObterContatoContatoAction`, `tiny.v3.separacao.ListarSeparacaoAction`, `tiny.v3.usuarios.ListarUsuariosAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.contatos.AtualizarContatoStatusCrmAction`, `tiny.v3.contatos.ExcluirContatoContatoAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.contatos.ObterContatoContatoAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`.

## Endpoints

### GET /crm/assuntos — `tiny.v3.crm.ListarCrmAssuntosAction`

Listar assuntos

- Consome: `arquivado`, `assunto`, `dataFinal`, `dataInicial`, `descricaoAcao`, `estrela`, `filtrarPor`, `idContato`, `idEstagio`, `idPessoaContato`, `idUsuario`, `idUsuarioResponsavel`, `limit`, `marcadores`, `nomeCliente`, `offset`, `situacao`, `statusCrm`
- Produz: `itens`, `itens.arquivado`, `itens.assunto`, `itens.cliente`, `itens.cliente.celular`, `itens.cliente.codigo`, `itens.cliente.cpfCnpj`, `itens.cliente.email`, `itens.cliente.endereco`, `itens.cliente.endereco.bairro`, `itens.cliente.endereco.cep`, `itens.cliente.endereco.complemento`, `itens.cliente.endereco.endereco`, `itens.cliente.endereco.municipio`, `itens.cliente.endereco.numero`, `itens.cliente.endereco.pais`, `itens.cliente.endereco.uf`, `itens.cliente.fantasia`, `itens.cliente.id`, `itens.cliente.inscricaoEstadual`, `itens.cliente.nome`, `itens.cliente.pessoaContato`, `itens.cliente.pessoaContato.departamento`, `itens.cliente.pessoaContato.email`, `itens.cliente.pessoaContato.nome`, `itens.cliente.pessoaContato.ramal`, `itens.cliente.pessoaContato.telefone`, `itens.cliente.rg`, `itens.cliente.statusCrm`, `itens.cliente.telefone`, `itens.cliente.tipoPessoa`, `itens.data`, `itens.dataAtualizacao`, `itens.estagio`, `itens.estagio.descricao`, `itens.estagio.id`, `itens.estrela`, `itens.id`, `itens.proximaAcao`, `itens.proximaAcao.data`, `itens.proximaAcao.descricao`, `itens.proximaAcao.tipo`, `itens.totalAcoes`, `itens.totalAnotacoes`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `statusCrm` -> `tiny.v3.contatos.AtualizarContatoStatusCrmAction` (0.6, embedding)

  - Produz: `arquivado` -> `tiny.v3.crm.ArquivarCrmAssuntoAction` (0.6, embedding)

  - Produz: `estrela` -> `tiny.v3.crm.AtualizarCrmAssuntoEstrelaAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarCrmEstagioAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarCrmEstagioAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.DeletarCrmAssuntoAction` (0.6, embedding)

  - Produz: `idEstagio` -> `tiny.v3.crm.DeletarCrmEstagioAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmAssuntoAcoesAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmEstagiosAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.ObterCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.ObterCrmAssuntoAction` (0.6, embedding)

  - Produz: `idEstagio` -> `tiny.v3.crm.ObterCrmEstagioAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.RemoverMarcadoresAssuntoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoAcoesAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.separacao.ListarSeparacaoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.usuarios.ListarUsuariosAction` via `idUsuario` (0.7, naming-heuristic)




### POST /crm/assuntos — `tiny.v3.crm.CriarCrmAssuntoAction`

Criar assunto

- Consome: `data`, `descricao`, `idContato`, `idEstagio`, `idPessoaContato`
- Produz: `id`


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmEstagiosAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `descricao` (0.6, embedding)




### DELETE /crm/assuntos/{idAssunto} — `tiny.v3.crm.DeletarCrmAssuntoAction`

Deletar assunto

- Consome: `idAssunto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `idAssunto` (0.6, embedding)




### GET /crm/assuntos/{idAssunto} — `tiny.v3.crm.ObterCrmAssuntoAction`

Obter assunto

- Consome: `idAssunto`
- Produz: `acoesRecentes`, `acoesRecentes.itens`, `acoesRecentes.itens.acaoConcluida`, `acoesRecentes.itens.data`, `acoesRecentes.itens.dataConcluida`, `acoesRecentes.itens.dataCriacao`, `acoesRecentes.itens.descricao`, `acoesRecentes.itens.id`, `acoesRecentes.itens.idUsuario`, `acoesRecentes.itens.idUsuario.id`, `acoesRecentes.itens.idUsuario.nome`, `acoesRecentes.itens.idUsuarioResponsavel`, `acoesRecentes.itens.idUsuarioResponsavel.id`, `acoesRecentes.itens.idUsuarioResponsavel.nome`, `acoesRecentes.itens.tipoData`, `acoesRecentes.limit`, `acoesRecentes.total`, `anotacoesRecentes`, `anotacoesRecentes.itens`, `anotacoesRecentes.itens.anotacao`, `anotacoesRecentes.itens.data`, `anotacoesRecentes.itens.id`, `anotacoesRecentes.itens.usuario`, `anotacoesRecentes.itens.usuario.id`, `anotacoesRecentes.itens.usuario.nome`, `anotacoesRecentes.limit`, `anotacoesRecentes.total`, `arquivado`, `assunto`, `cliente`, `cliente.celular`, `cliente.codigo`, `cliente.cpfCnpj`, `cliente.email`, `cliente.endereco`, `cliente.endereco.bairro`, `cliente.endereco.cep`, `cliente.endereco.complemento`, `cliente.endereco.endereco`, `cliente.endereco.municipio`, `cliente.endereco.numero`, `cliente.endereco.pais`, `cliente.endereco.uf`, `cliente.fantasia`, `cliente.id`, `cliente.inscricaoEstadual`, `cliente.nome`, `cliente.pessoaContato`, `cliente.pessoaContato.departamento`, `cliente.pessoaContato.email`, `cliente.pessoaContato.nome`, `cliente.pessoaContato.ramal`, `cliente.pessoaContato.telefone`, `cliente.rg`, `cliente.statusCrm`, `cliente.telefone`, `cliente.tipoPessoa`, `data`, `dataAtualizacao`, `estagio`, `estagio.descricao`, `estagio.id`, `estrela`, `id`

- Arestas (como produtor):

  - Produz: `statusCrm` -> `tiny.v3.contatos.AtualizarContatoStatusCrmAction` (0.6, embedding)

  - Produz: `arquivado` -> `tiny.v3.crm.ArquivarCrmAssuntoAction` (0.6, embedding)

  - Produz: `anotacao` -> `tiny.v3.crm.AtualizarCrmAssuntoAnotacaoAction` (0.6, embedding)

  - Produz: `estrela` -> `tiny.v3.crm.AtualizarCrmAssuntoEstrelaAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarCrmEstagioAction` (0.6, embedding)

  - Produz: `data` -> `tiny.v3.crm.CriarCrmAssuntoAnotacaoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarCrmEstagioAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.DeletarCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.DeletarCrmAssuntoAction` (0.6, embedding)

  - Produz: `idAnotacao` -> `tiny.v3.crm.DeletarCrmAssuntoAnotacaoAction` (0.6, embedding)

  - Produz: `idEstagio` -> `tiny.v3.crm.DeletarCrmEstagioAction` (0.6, embedding)

  - Produz: `dataInicial` -> `tiny.v3.crm.ListarCrmAssuntoAcoesAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.ObterCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `idEstagio` -> `tiny.v3.crm.ObterCrmEstagioAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.RemoverMarcadoresAssuntoAction` (0.6, embedding)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.CriarCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)




### PUT /crm/assuntos/{idAssunto} — `tiny.v3.crm.AtualizarCrmAssuntoAction`

Atualizar assunto

- Consome: `descricao`, `idAssunto`, `idContato`, `idEstagio`, `idPessoaContato`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmEstagiosAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `descricao` (0.6, embedding)




### GET /crm/assuntos/{idAssunto}/acoes — `tiny.v3.crm.ListarCrmAssuntoAcoesAction`

Listar ações de um assunto

- Consome: `acaoConcluida`, `dataConcluidaFinal`, `dataConcluidaInicial`, `dataFinal`, `dataInicial`, `idAssunto`, `idUsuario`, `idUsuarioResponsavel`, `limit`, `offset`, `tipoData`
- Produz: `itens`, `itens.acaoConcluida`, `itens.data`, `itens.dataConcluida`, `itens.dataCriacao`, `itens.descricao`, `itens.id`, `itens.idUsuario`, `itens.idUsuario.id`, `itens.idUsuario.nome`, `itens.idUsuarioResponsavel`, `itens.idUsuarioResponsavel.id`, `itens.idUsuarioResponsavel.nome`, `itens.tipoData`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmEstagiosAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `dataInicial` (0.6, embedding)

  - Consumido de: `tiny.v3.usuarios.ListarUsuariosAction` via `idUsuario` (0.7, naming-heuristic)




### POST /crm/assuntos/{idAssunto}/acoes — `tiny.v3.crm.CriarCrmAssuntoAcaoAction`

Criar ação de assunto

- Consome: `data`, `dataCriacao`, `descricao`, `idAssunto`, `idUsuarioResponsavel`, `tipoData`
- Produz: `idAcao`

- Arestas (como produtor):

  - Produz: `idAcao` -> `tiny.v3.crm.DeletarCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `idAnotacao` -> `tiny.v3.crm.DeletarCrmAssuntoAnotacaoAction` (0.6, embedding)

  - Produz: `idAcao` -> `tiny.v3.crm.ObterCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.ObterCrmAssuntoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmEstagiosAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `tipoData` (0.6, embedding)




### DELETE /crm/assuntos/{idAssunto}/acoes/{idAcao} — `tiny.v3.crm.DeletarCrmAssuntoAcaoAction`

Deletar ação de um assunto

- Consome: `idAcao`, `idAssunto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.CriarCrmAssuntoAcaoAction` via `idAcao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `idAssunto` (0.6, embedding)




### GET /crm/assuntos/{idAssunto}/acoes/{idAcao} — `tiny.v3.crm.ObterCrmAssuntoAcaoAction`

Obter ação de um assunto

- Consome: `idAcao`, `idAssunto`
- Produz: `acaoConcluida`, `data`, `dataConcluida`, `dataCriacao`, `descricao`, `id`, `idAssunto`, `idContato`, `idUsuario`, `idUsuario.id`, `idUsuario.nome`, `idUsuarioResponsavel`, `idUsuarioResponsavel.id`, `idUsuarioResponsavel.nome`, `tipoData`

- Arestas (como produtor):

  - Produz: `idContato` -> `tiny.v3.contatos.ExcluirContatoContatoAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoAction` (0.6, embedding)

  - Produz: `idContato` -> `tiny.v3.contatos.ObterContatoContatoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.ArquivarCrmAssuntoAction` (0.6, embedding)

  - Produz: `tipoData` -> `tiny.v3.crm.AtualizarCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.AtualizarCrmAssuntoAnotacaoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.AtualizarCrmAssuntoEstrelaAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarCrmEstagioAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarMarcadoresAssuntoAction` (0.6, embedding)

  - Produz: `tipoData` -> `tiny.v3.crm.CriarCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.6, embedding)

  - Produz: `data` -> `tiny.v3.crm.CriarCrmAssuntoAnotacaoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarCrmEstagioAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarMarcadoresAssuntoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.DeletarCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.DeletarCrmAssuntoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.DeletarCrmAssuntoAnotacaoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.ObterCrmAssuntoAction` (0.6, embedding)

  - Produz: `idAssunto` -> `tiny.v3.crm.RemoverMarcadoresAssuntoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.CriarCrmAssuntoAcaoAction` via `idAcao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `idAssunto` (0.6, embedding)




### PUT /crm/assuntos/{idAssunto}/acoes/{idAcao} — `tiny.v3.crm.AtualizarCrmAssuntoAcaoAction`

Atualizar ação de assunto

- Consome: `acaoConcluida`, `data`, `descricao`, `idAcao`, `idAssunto`, `idUsuarioResponsavel`, `tipoData`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmEstagiosAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `tipoData` (0.6, embedding)




### GET /crm/assuntos/{idAssunto}/anotacoes — `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction`

Listar anotações de um assunto

- Consome: `dataFinal`, `dataInicial`, `idAssunto`, `idUsuario`, `limit`, `offset`, `orderBy`
- Produz: `itens`, `itens.anotacao`, `itens.data`, `itens.id`, `itens.usuario`, `itens.usuario.id`, `itens.usuario.nome`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `anotacao` -> `tiny.v3.crm.AtualizarCrmAssuntoAnotacaoAction` (0.6, embedding)

  - Produz: `anotacao` -> `tiny.v3.crm.CriarCrmAssuntoAnotacaoAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmAssuntoAcoesAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmAssuntosAction` (0.6, embedding)

  - Produz: `limit` -> `tiny.v3.crm.ListarCrmEstagiosAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoAcoesAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.usuarios.ListarUsuariosAction` via `idUsuario` (0.7, naming-heuristic)




### POST /crm/assuntos/{idAssunto}/anotacoes — `tiny.v3.crm.CriarCrmAssuntoAnotacaoAction`

Criar anotação de assunto

- Consome: `anotacao`, `data`, `idAssunto`, `idUsuario`
- Produz: `id`


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction` via `anotacao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `data` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `data` (0.6, embedding)

  - Consumido de: `tiny.v3.usuarios.ListarUsuariosAction` via `idUsuario` (0.7, naming-heuristic)




### DELETE /crm/assuntos/{idAssunto}/anotacoes/{idAnotacao} — `tiny.v3.crm.DeletarCrmAssuntoAnotacaoAction`

Deletar anotação de assunto

- Consome: `idAnotacao`, `idAssunto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.CriarCrmAssuntoAcaoAction` via `idAnotacao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `idAnotacao` (0.6, embedding)




### PUT /crm/assuntos/{idAssunto}/anotacoes/{idAnotacao} — `tiny.v3.crm.AtualizarCrmAssuntoAnotacaoAction`

Atualizar anotação de assunto

- Consome: `anotacao`, `idAnotacao`, `idAssunto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction` via `anotacao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `anotacao` (0.6, embedding)




### PUT /crm/assuntos/{idAssunto}/arquivar — `tiny.v3.crm.ArquivarCrmAssuntoAction`

Arquivar ou desarquivar assunto

- Consome: `arquivado`, `idAssunto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `arquivado` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `arquivado` (0.6, embedding)




### PUT /crm/assuntos/{idAssunto}/estrela — `tiny.v3.crm.AtualizarCrmAssuntoEstrelaAction`

Atualizar estrela do assunto

- Consome: `estrela`, `idAssunto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `estrela` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `estrela` (0.6, embedding)




### DELETE /crm/assuntos/{idAssunto}/marcadores — `tiny.v3.crm.RemoverMarcadoresAssuntoAction`

Remover marcadores de um assunto

- Consome: `idAssunto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `idAssunto` (0.6, embedding)




### GET /crm/assuntos/{idAssunto}/marcadores — `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction`

Listar marcadores de um assunto

- Consome: `idAssunto`
- Produz: `cor`, `descricao`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarMarcadoresAssuntoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarMarcadoresAssuntoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `idAssunto` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `idAssunto` (0.6, embedding)




### POST /crm/assuntos/{idAssunto}/marcadores — `tiny.v3.crm.CriarMarcadoresAssuntoAction`

Criar marcadores do assunto

- Consome: `cor`, `descricao`, `idAssunto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmEstagiosAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `descricao` (0.6, embedding)




### PUT /crm/assuntos/{idAssunto}/marcadores — `tiny.v3.crm.AtualizarMarcadoresAssuntoAction`

Atualizar marcadores do assunto

- Consome: `cor`, `descricao`, `idAssunto`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoMarcadoresAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmEstagiosAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `descricao` (0.6, embedding)




### GET /crm/estagios — `tiny.v3.crm.ListarCrmEstagiosAction`

Listar estágios

- Consome: `descricao`, `limit`, `offset`
- Produz: `descricao`, `id`, `ordem`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarCrmAssuntoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.AtualizarMarcadoresAssuntoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarCrmAssuntoAcaoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarCrmAssuntoAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.crm.CriarMarcadoresAssuntoAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoAcoesAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntoAnotacoesAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `limit` (0.6, embedding)




### POST /crm/estagios — `tiny.v3.crm.CriarCrmEstagioAction`

Criar estágio

- Consome: `descricao`, `ordem`
- Produz: `id`


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `descricao` (0.6, embedding)




### DELETE /crm/estagios/{idEstagio} — `tiny.v3.crm.DeletarCrmEstagioAction`

Deletar estágio

- Consome: `idEstagio`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `idEstagio` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `idEstagio` (0.6, embedding)




### GET /crm/estagios/{idEstagio} — `tiny.v3.crm.ObterCrmEstagioAction`

Obter estágio

- Consome: `idEstagio`
- Produz: `descricao`, `id`, `ordem`


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `idEstagio` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `idEstagio` (0.6, embedding)




### PUT /crm/estagios/{idEstagio} — `tiny.v3.crm.AtualizarCrmEstagioAction`

Atualizar estágio

- Consome: `descricao`, `idEstagio`, `ordem`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.crm.ListarCrmAssuntosAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAcaoAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.crm.ObterCrmAssuntoAction` via `descricao` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.crm.ListarCrmAssuntoAnotacoesAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.crm.CriarCrmAssuntoAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.crm.ListarCrmAssuntosAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.CriarCrmAssuntoAcaoAction -> tiny.v3.crm.DeletarCrmAssuntoAcaoAction (idAcao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.CriarCrmAssuntoAcaoAction -> tiny.v3.crm.DeletarCrmAssuntoAnotacaoAction (idAnotacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.CriarCrmAssuntoAcaoAction -> tiny.v3.crm.ObterCrmAssuntoAcaoAction (idAcao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.CriarCrmAssuntoAcaoAction -> tiny.v3.crm.ObterCrmAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoAcoesAction -> tiny.v3.crm.ListarCrmAssuntoAnotacoesAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoAcoesAction -> tiny.v3.crm.ListarCrmAssuntosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoAcoesAction -> tiny.v3.crm.ListarCrmEstagiosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoAnotacoesAction -> tiny.v3.crm.AtualizarCrmAssuntoAnotacaoAction (anotacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoAnotacoesAction -> tiny.v3.crm.CriarCrmAssuntoAnotacaoAction (anotacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoAnotacoesAction -> tiny.v3.crm.ListarCrmAssuntoAcoesAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoAnotacoesAction -> tiny.v3.crm.ListarCrmAssuntosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoAnotacoesAction -> tiny.v3.crm.ListarCrmEstagiosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoMarcadoresAction -> tiny.v3.crm.AtualizarCrmAssuntoAcaoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoMarcadoresAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoMarcadoresAction -> tiny.v3.crm.AtualizarMarcadoresAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoMarcadoresAction -> tiny.v3.crm.CriarCrmAssuntoAcaoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoMarcadoresAction -> tiny.v3.crm.CriarCrmAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntoMarcadoresAction -> tiny.v3.crm.CriarMarcadoresAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (statusCrm; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.ArquivarCrmAssuntoAction (arquivado; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.AtualizarCrmAssuntoEstrelaAction (estrela; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.AtualizarCrmEstagioAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.CriarCrmEstagioAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.DeletarCrmAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.DeletarCrmEstagioAction (idEstagio; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.ListarCrmAssuntoAcoesAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.ListarCrmAssuntoAnotacoesAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.ListarCrmAssuntoMarcadoresAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.ListarCrmEstagiosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.ObterCrmAssuntoAcaoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.ObterCrmAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.ObterCrmEstagioAction (idEstagio; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmAssuntosAction -> tiny.v3.crm.RemoverMarcadoresAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmEstagiosAction -> tiny.v3.crm.AtualizarCrmAssuntoAcaoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmEstagiosAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmEstagiosAction -> tiny.v3.crm.AtualizarMarcadoresAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmEstagiosAction -> tiny.v3.crm.CriarCrmAssuntoAcaoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmEstagiosAction -> tiny.v3.crm.CriarCrmAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ListarCrmEstagiosAction -> tiny.v3.crm.CriarMarcadoresAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.contatos.ExcluirContatoContatoAction (idContato; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.contatos.ObterContatoAction (idContato; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.contatos.ObterContatoContatoAction (idContato; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.ArquivarCrmAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.AtualizarCrmAssuntoAcaoAction (tipoData; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.AtualizarCrmAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.AtualizarCrmAssuntoAnotacaoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.AtualizarCrmAssuntoEstrelaAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.AtualizarCrmEstagioAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.AtualizarMarcadoresAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.CriarCrmAssuntoAcaoAction (tipoData; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.CriarCrmAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.CriarCrmAssuntoAnotacaoAction (data; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.CriarCrmEstagioAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.CriarMarcadoresAssuntoAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.DeletarCrmAssuntoAcaoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.DeletarCrmAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.DeletarCrmAssuntoAnotacaoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.ListarCrmAssuntoMarcadoresAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.ObterCrmAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAcaoAction -> tiny.v3.crm.RemoverMarcadoresAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.contatos.AtualizarContatoStatusCrmAction (statusCrm; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.ArquivarCrmAssuntoAction (arquivado; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.AtualizarCrmAssuntoAnotacaoAction (anotacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.AtualizarCrmAssuntoEstrelaAction (estrela; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.AtualizarCrmEstagioAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.CriarCrmAssuntoAnotacaoAction (data; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.CriarCrmEstagioAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.DeletarCrmAssuntoAcaoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.DeletarCrmAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.DeletarCrmAssuntoAnotacaoAction (idAnotacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.DeletarCrmEstagioAction (idEstagio; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.ListarCrmAssuntoAcoesAction (dataInicial; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.ListarCrmAssuntoMarcadoresAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.ObterCrmAssuntoAcaoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.ObterCrmEstagioAction (idEstagio; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.crm.RemoverMarcadoresAssuntoAction (idAssunto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.crm.ObterCrmAssuntoAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.crm.ListarCrmAssuntosAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.usuarios.ListarUsuariosAction -> tiny.v3.crm.CriarCrmAssuntoAnotacaoAction (idUsuario; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.usuarios.ListarUsuariosAction -> tiny.v3.crm.ListarCrmAssuntoAcoesAction (idUsuario; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.usuarios.ListarUsuariosAction -> tiny.v3.crm.ListarCrmAssuntoAnotacoesAction (idUsuario; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.usuarios.ListarUsuariosAction -> tiny.v3.crm.ListarCrmAssuntosAction (idUsuario; naming-heuristic 0.7) — pendente validacao dinamica



