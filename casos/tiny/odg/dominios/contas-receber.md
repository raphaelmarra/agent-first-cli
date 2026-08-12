# Dominio: contas-receber

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.categorias.CriarCategoriaAction`, `tiny.v3.categorias.ListarArvoreCategoriasAction`, `tiny.v3.categorias.ObterCategoriaAction`, `tiny.v3.contas-pagar.ListarContasPagarAction`, `tiny.v3.contas-pagar.ObterContaPagarAction`, `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction`, `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.contatos.ObterContatoContatoAction`, `tiny.v3.notas.AutorizarNotaFiscalAction`, `tiny.v3.notas.ListarNotasFiscaisAction`, `tiny.v3.notas.ObterItemNotaFiscalAction`, `tiny.v3.notas.ObterNotaFiscalAction`, `tiny.v3.orcamentos.ListarModelosOrcamentoAction`, `tiny.v3.orcamentos.ObterOrcamentoAction`, `tiny.v3.ordem-compra.ObterOrdemCompraAction`, `tiny.v3.ordem-servico.ObterOrdemServicoAction`, `tiny.v3.produtos.ObterProdutoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.categorias.AtualizarCategoriaAction`, `tiny.v3.categorias.CriarCategoriaAction`, `tiny.v3.contas-pagar.AtualizarContaPagarAction`, `tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction`, `tiny.v3.contas-pagar.BaixarContaPagarAction`, `tiny.v3.contas-pagar.CriarContaPagarAction`, `tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction`, `tiny.v3.contas-pagar.ListarContasPagarAction`, `tiny.v3.contas-pagar.ObterContaPagarAction`, `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.produtos.AtualizarProdutoAction`, `tiny.v3.produtos.AtualizarProdutoVariacaoAction`, `tiny.v3.produtos.CriarProdutoAction`.

## Endpoints

### GET /contas-receber — `tiny.v3.contas-receber.ListarContasReceberAction`

Listar contas a receber

- Consome: `dataFinalEmissao`, `dataFinalVencimento`, `dataInicialEmissao`, `dataInicialVencimento`, `idNota`, `idVenda`, `limit`, `marcadores`, `nomeCliente`, `numeroBanco`, `numeroDocumento`, `offset`, `orderBy`, `situacao`
- Produz: `itens`, `itens.cliente`, `itens.cliente.celular`, `itens.cliente.codigo`, `itens.cliente.cpfCnpj`, `itens.cliente.email`, `itens.cliente.endereco`, `itens.cliente.endereco.bairro`, `itens.cliente.endereco.cep`, `itens.cliente.endereco.complemento`, `itens.cliente.endereco.endereco`, `itens.cliente.endereco.municipio`, `itens.cliente.endereco.numero`, `itens.cliente.endereco.pais`, `itens.cliente.endereco.uf`, `itens.cliente.fantasia`, `itens.cliente.id`, `itens.cliente.inscricaoEstadual`, `itens.cliente.nome`, `itens.cliente.rg`, `itens.cliente.telefone`, `itens.cliente.tipoPessoa`, `itens.data`, `itens.dataVencimento`, `itens.historico`, `itens.id`, `itens.numeroBanco`, `itens.numeroDocumento`, `itens.quantidadeParcelasAntecipadas`, `itens.saldo`, `itens.serieDocumento`, `itens.situacao`, `itens.valor`, `paginacao`, `paginacao.limit`, `paginacao.offset`, `paginacao.total`

- Arestas (como produtor):

  - Produz: `dataVencimento` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.6, embedding)

  - Produz: `historico` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.6, embedding)

  - Produz: `situacao` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.6, embedding)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `numeroDocumento` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.6, embedding)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.CriarMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` (0.7, naming-heuristic)

  - Produz: `itens.valor` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `limit` (0.6, embedding)

  - Consumido de: `tiny.v3.notas.AutorizarNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ListarNotasFiscaisAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterItemNotaFiscalAction` via `idNota` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.notas.ObterNotaFiscalAction` via `idNota` (0.7, naming-heuristic)




### POST /contas-receber — `tiny.v3.contas-receber.CriarContaReceberAction`

Criar conta a receber

- Consome: `categoria`, `categoria.id`, `contato.id`, `data`, `dataCompetencia`, `dataVencimento`, `diaSemanaVencimento`, `diaVencimento`, `formaRecebimento`, `historico`, `numeroDocumento`, `ocorrencia`, `quantidadeParcelas`, `valor`
- Produz: `id`

- Arestas (como produtor):

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.CriarMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `numeroDocumento` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `diaVencimento` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `data` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `contato.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.orcamentos.ListarModelosOrcamentoAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.orcamentos.ObterOrcamentoAction` via `contato.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `categoria.id` (0.85, schema-match)




### GET /contas-receber/{idContaReceber} — `tiny.v3.contas-receber.ObterContaReceberAction`

Obter conta a receber

- Consome: `idContaReceber`
- Produz: `categoria.descricao`, `categoria.id`, `cliente`, `cliente.celular`, `cliente.codigo`, `cliente.cpfCnpj`, `cliente.email`, `cliente.endereco`, `cliente.endereco.bairro`, `cliente.endereco.cep`, `cliente.endereco.complemento`, `cliente.endereco.endereco`, `cliente.endereco.municipio`, `cliente.endereco.numero`, `cliente.endereco.pais`, `cliente.endereco.uf`, `cliente.fantasia`, `cliente.id`, `cliente.inscricaoEstadual`, `cliente.nome`, `cliente.rg`, `cliente.telefone`, `cliente.tipoPessoa`, `data`, `dataCompetencia`, `dataLiquidacao`, `dataVencimento`, `diaSemanaVencimento`, `diaVencimento`, `formaRecebimento`, `formaRecebimento.id`, `formaRecebimento.nome`, `historico`, `id`, `juros`, `linkBoleto`, `multa`, `numeroBanco`, `numeroDocumento`, `ocorrencia`, `quantidadeParcelas`, `quantidadeParcelasAntecipadas`, `saldo`, `serieDocumento`, `situacao`, `taxa`, `valor`, `valorPago`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.categorias.AtualizarCategoriaAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.categorias.CriarCategoriaAction` (0.6, embedding)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.85, schema-match)

  - Produz: `descricao` -> `tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction` (0.6, embedding)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.85, schema-match)

  - Produz: `descricao` -> `tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction` (0.6, embedding)

  - Produz: `situacao` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.6, embedding)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.85, schema-match)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.85, schema-match)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.CriarMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idFormaRecebimento` -> `tiny.v3.formas-recebimento.ObterFormaRecebimentoAction` (0.6, embedding)

  - Produz: `categoria.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.85, schema-match)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-receber.CriarContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `idContaReceber` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)




### PUT /contas-receber/{idContaReceber} — `tiny.v3.contas-receber.AtualizarContaReceberAction`

Atualizar conta a receber

- Consome: `atualizarContaRecorrente`, `categoria`, `categoria.id`, `dataCompetencia`, `dataVencimento`, `idContaReceber`, `taxa`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `dataVencimento` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.CriarContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `categoria` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `dataVencimento` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `categoria.id` (0.85, schema-match)




### POST /contas-receber/{idContaReceber}/baixar — `tiny.v3.contas-receber.BaixarContaReceberAction`

Baixar uma conta a receber

- Consome: `acrescimo`, `categoria`, `categoria.id`, `contaDestino`, `contaDestino.id`, `data`, `desconto`, `historico`, `idContaReceber`, `juros`, `taxa`, `valorPago`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `historico` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` via `valorPago` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.CriarContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `desconto` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `categoria.id` (0.85, schema-match)




### DELETE /contas-receber/{idContaReceber}/marcadores — `tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction`

Excluir marcadores da conta a receber

- Consome: `idContaReceber`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-receber.CriarContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `idContaReceber` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)




### GET /contas-receber/{idContaReceber}/marcadores — `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction`

Obter marcadores da conta a receber

- Consome: `idContaReceber`
- Produz: `descricao`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction` (0.6, embedding)

  - Produz: `categoria` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction` (0.6, embedding)

  - Produz: `desconto` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.6, embedding)

  - Produz: `diaVencimento` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.contas-receber.CriarMarcadoresContaReceberAction` (0.6, embedding)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction` (0.6, embedding)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterContaReceberAction` (0.6, embedding)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-receber.CriarContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)




### POST /contas-receber/{idContaReceber}/marcadores — `tiny.v3.contas-receber.CriarMarcadoresContaReceberAction`

Criar marcadores da conta a receber

- Consome: `descricao`, `idContaReceber`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.CriarContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)




### PUT /contas-receber/{idContaReceber}/marcadores — `tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction`

Atualizar marcadores da conta a receber

- Consome: `descricao`, `idContaReceber`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.CriarContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)




### GET /contas-receber/{idContaReceber}/recebimentos — `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction`

Obter recebimentos da conta a receber

- Consome: `idContaReceber`
- Produz: `data`, `id`, `idConta`, `tipo`, `valorAcrescimo`, `valorDesconto`, `valorJuro`, `valorPago`, `valorTaxa`

- Arestas (como produtor):

  - Produz: `valorPago` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.6, embedding)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterContaPagarAction` (0.6, embedding)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `data` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.6, embedding)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.CriarMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterContaReceberAction` (0.7, naming-heuristic)

  - Produz: `idContaReceber` -> `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-receber.CriarContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `idContaReceber` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `idContaReceber` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (dataVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-receber.BaixarContaReceberAction (historico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.CriarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-receber.CriarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-receber.BaixarContaReceberAction (valorPago; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.CriarContaReceberAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.CriarContaReceberAction -> tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.CriarContaReceberAction -> tiny.v3.contas-receber.BaixarContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.CriarContaReceberAction -> tiny.v3.contas-receber.CriarMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.CriarContaReceberAction -> tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.CriarContaReceberAction -> tiny.v3.contas-receber.ObterContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.CriarContaReceberAction -> tiny.v3.contas-receber.ObterMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.CriarContaReceberAction -> tiny.v3.contas-receber.ObterRecebimentosContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (dataVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (historico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-pagar.ListarContasPagarAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-receber.BaixarContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-receber.CriarContaReceberAction (numeroDocumento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-receber.CriarMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-receber.ObterContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-receber.ObterMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-receber.ObterRecebimentosContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (itens.valor; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.categorias.AtualizarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.categorias.CriarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.ListarContasPagarAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-receber.CriarMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-receber.ObterMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-receber.ObterRecebimentosContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.formas-recebimento.ObterFormaRecebimentoAction (idFormaRecebimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-receber.BaixarContaReceberAction (desconto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-receber.CriarContaReceberAction (diaVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-receber.CriarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction (idContaReceber; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-receber.ObterContaReceberAction (idContaReceber; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-receber.ObterRecebimentosContaReceberAction (idContaReceber; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (valorPago; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-pagar.ObterContaPagarAction (idContaPagar; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-receber.BaixarContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-receber.CriarContaReceberAction (data; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-receber.CriarMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-receber.ExcluirMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-receber.ObterContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-receber.ObterMarcadoresContaReceberAction (idContaReceber; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contas-receber.ListarContasReceberAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contas-receber.ListarContasReceberAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contas-receber.ListarContasReceberAction (limit; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (dataVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.AutorizarNotaFiscalAction -> tiny.v3.contas-receber.ListarContasReceberAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ListarNotasFiscaisAction -> tiny.v3.contas-receber.ListarContasReceberAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterItemNotaFiscalAction -> tiny.v3.contas-receber.ListarContasReceberAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.notas.ObterNotaFiscalAction -> tiny.v3.contas-receber.ListarContasReceberAction (idNota; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.contas-receber.CriarContaReceberAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica



