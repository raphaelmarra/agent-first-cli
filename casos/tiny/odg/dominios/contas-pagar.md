# Dominio: contas-pagar

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.categorias.CriarCategoriaAction`, `tiny.v3.categorias.ListarArvoreCategoriasAction`, `tiny.v3.categorias.ObterCategoriaAction`, `tiny.v3.contas-receber.ListarContasReceberAction`, `tiny.v3.contas-receber.ObterContaReceberAction`, `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction`, `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction`, `tiny.v3.contatos.CriarContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.contatos.ListarContatosAction`, `tiny.v3.contatos.ListarContatosContatoAction`, `tiny.v3.contatos.ListarTiposDeContatosAction`, `tiny.v3.contatos.ObterContatoAction`, `tiny.v3.contatos.ObterContatoContatoAction`, `tiny.v3.orcamentos.ListarModelosOrcamentoAction`, `tiny.v3.orcamentos.ObterOrcamentoAction`, `tiny.v3.ordem-compra.ObterOrdemCompraAction`, `tiny.v3.ordem-servico.ObterOrdemServicoAction`, `tiny.v3.produtos.ObterProdutoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.categorias.AtualizarCategoriaAction`, `tiny.v3.contas-receber.AtualizarContaReceberAction`, `tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction`, `tiny.v3.contas-receber.BaixarContaReceberAction`, `tiny.v3.contas-receber.CriarContaReceberAction`, `tiny.v3.contas-receber.CriarMarcadoresContaReceberAction`, `tiny.v3.contatos.AtualizarContatoAction`, `tiny.v3.contatos.AtualizarContatoContatoAction`, `tiny.v3.contatos.CriarContatoContatoAction`, `tiny.v3.formas-pagamento.ObterFormaPagamentoAction`, `tiny.v3.orcamentos.AtualizarOrcamentoAction`, `tiny.v3.orcamentos.CriarOrcamentoAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.produtos.AtualizarProdutoAction`, `tiny.v3.produtos.AtualizarProdutoVariacaoAction`, `tiny.v3.produtos.CriarProdutoAction`.

## Endpoints

### GET /contas-pagar — `tiny.v3.contas-pagar.ListarContasPagarAction`

Listar contas a pagar

- Consome: `dataFinalEmissao`, `dataFinalVencimento`, `dataInicialEmissao`, `dataInicialVencimento`, `idContato`, `limit`, `marcadores`, `nomeCliente`, `numeroDocumento`, `offset`, `orderBy`, `situacao`
- Produz: `cliente`, `cliente.celular`, `cliente.codigo`, `cliente.cpfCnpj`, `cliente.email`, `cliente.endereco`, `cliente.endereco.bairro`, `cliente.endereco.cep`, `cliente.endereco.complemento`, `cliente.endereco.endereco`, `cliente.endereco.municipio`, `cliente.endereco.numero`, `cliente.endereco.pais`, `cliente.endereco.uf`, `cliente.fantasia`, `cliente.id`, `cliente.inscricaoEstadual`, `cliente.nome`, `cliente.rg`, `cliente.telefone`, `cliente.tipoPessoa`, `data`, `dataVencimento`, `historico`, `id`, `marcadores`, `numeroDocumento`, `saldo`, `serieDocumento`, `situacao`, `valor`

- Arestas (como produtor):

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `numeroDocumento` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.6, embedding)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` (0.7, naming-heuristic)

  - Produz: `dataVencimento` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.6, embedding)

  - Produz: `historico` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.6, embedding)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.85, schema-match)

  - Produz: `cliente.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.85, schema-match)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `situacao` (0.6, embedding)

  - Consumido de: `tiny.v3.contatos.CriarContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.CriarContatoContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarContatosContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ListarTiposDeContatosAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `idContato` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contatos.ObterContatoContatoAction` via `idContato` (0.7, naming-heuristic)




### POST /contas-pagar — `tiny.v3.contas-pagar.CriarContaPagarAction`

Criar conta a pagar

- Consome: `categoria`, `categoria.id`, `contato.id`, `data`, `dataCompetencia`, `dataVencimento`, `diaSemanaVencimento`, `diaVencimento`, `formaPagamento`, `historico`, `numeroDocumento`, `ocorrencia`, `quantidadeParcelas`, `valor`
- Produz: `id`

- Arestas (como produtor):

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `numeroDocumento` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `diaVencimento` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` via `data` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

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




### GET /contas-pagar/{idContaPagar} — `tiny.v3.contas-pagar.ObterContaPagarAction`

Obter conta a pagar

- Consome: `idContaPagar`
- Produz: `categoria.descricao`, `categoria.id`, `contato`, `contato.celular`, `contato.codigo`, `contato.cpfCnpj`, `contato.email`, `contato.endereco`, `contato.endereco.bairro`, `contato.endereco.cep`, `contato.endereco.complemento`, `contato.endereco.endereco`, `contato.endereco.municipio`, `contato.endereco.numero`, `contato.endereco.pais`, `contato.endereco.uf`, `contato.fantasia`, `contato.id`, `contato.inscricaoEstadual`, `contato.nome`, `contato.rg`, `contato.telefone`, `contato.tipoPessoa`, `data`, `dataCompetencia`, `dataLiquidacao`, `dataVencimento`, `diaSemanaVencimento`, `diaVencimento`, `formaPagamento`, `formaPagamento.id`, `formaPagamento.nome`, `historico`, `id`, `juros`, `marcadores`, `multa`, `numeroDocumento`, `ocorrencia`, `quantidadeParcelas`, `saldo`, `serieDocumento`, `situacao`, `valor`, `valorPago`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.categorias.AtualizarCategoriaAction` (0.6, embedding)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.85, schema-match)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.85, schema-match)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `situacao` -> `tiny.v3.contas-pagar.ListarContasPagarAction` (0.6, embedding)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.85, schema-match)

  - Produz: `descricao` -> `tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction` (0.6, embedding)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.85, schema-match)

  - Produz: `descricao` -> `tiny.v3.contas-receber.CriarMarcadoresContaReceberAction` (0.6, embedding)

  - Produz: `tipoPessoa` -> `tiny.v3.contatos.AtualizarContatoAction` (0.6, embedding)

  - Produz: `telefone` -> `tiny.v3.contatos.AtualizarContatoContatoAction` (0.6, embedding)

  - Produz: `telefone` -> `tiny.v3.contatos.CriarContatoContatoAction` (0.6, embedding)

  - Produz: `idFormaPagamento` -> `tiny.v3.formas-pagamento.ObterFormaPagamentoAction` (0.6, embedding)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.AtualizarOrcamentoAction` (0.85, schema-match)

  - Produz: `contato.id` -> `tiny.v3.orcamentos.CriarOrcamentoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.85, schema-match)

  - Produz: `categoria.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.85, schema-match)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.CriarContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `idContaPagar` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `idContaPagar` (0.6, embedding)




### PUT /contas-pagar/{idContaPagar} — `tiny.v3.contas-pagar.AtualizarContaPagarAction`

Atualizar conta a pagar

- Consome: `atualizarContaRecorrente`, `categoria`, `categoria.id`, `dataCompetencia`, `dataVencimento`, `idContaPagar`, `valor`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.CriarContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `atualizarContaRecorrente` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `dataVencimento` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contatos.ObterContatoAction` via `dataVencimento` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `categoria.id` (0.85, schema-match)




### POST /contas-pagar/{idContaPagar}/baixar — `tiny.v3.contas-pagar.BaixarContaPagarAction`

Baixar uma conta a pagar

- Consome: `acrescimo`, `categoria`, `categoria.id`, `contaOrigem`, `contaOrigem.id`, `data`, `desconto`, `historico`, `idContaPagar`, `juros`, `taxa`, `valorPago`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `categoria.id` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.CriarContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `desconto` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ListarContasReceberAction` via `historico` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterRecebimentosContaReceberAction` via `valorPago` (0.6, embedding)

  - Consumido de: `tiny.v3.ordem-compra.ObterOrdemCompraAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.ordem-servico.ObterOrdemServicoAction` via `categoria.id` (0.85, schema-match)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `categoria.id` (0.85, schema-match)




### DELETE /contas-pagar/{idContaPagar}/marcadores — `tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction`

Excluir marcadores da conta a pagar

- Consome: `idContaPagar`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.CriarContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `idContaPagar` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)




### GET /contas-pagar/{idContaPagar}/marcadores — `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction`

Obter marcadores da conta a pagar

- Consome: `idContaPagar`
- Produz: `descricao`

- Arestas (como produtor):

  - Produz: `atualizarContaRecorrente` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction` (0.6, embedding)

  - Produz: `desconto` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.6, embedding)

  - Produz: `diaVencimento` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction` (0.6, embedding)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction` (0.6, embedding)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterContaPagarAction` (0.6, embedding)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction` (0.6, embedding)

  - Produz: `descricao` -> `tiny.v3.contas-receber.CriarMarcadoresContaReceberAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.CriarContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)




### POST /contas-pagar/{idContaPagar}/marcadores — `tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction`

Criar marcadores da conta a pagar

- Consome: `descricao`, `idContaPagar`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.CriarContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `descricao` (0.6, embedding)




### PUT /contas-pagar/{idContaPagar}/marcadores — `tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction`

Atualizar marcadores da conta a pagar

- Consome: `descricao`, `idContaPagar`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.CriarContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterMarcadoresContaReceberAction` via `descricao` (0.6, embedding)




### GET /contas-pagar/{idContaPagar}/recebimentos — `tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction`

Obter recebimentos da conta a pagar

- Consome: `idContaPagar`
- Produz: `data`, `id`, `idConta`, `tipo`, `valorAcrescimo`, `valorDesconto`, `valorJuro`, `valorPago`, `valorTaxa`

- Arestas (como produtor):

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `data` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.6, embedding)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterContaPagarAction` (0.7, naming-heuristic)

  - Produz: `idContaPagar` -> `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` (0.7, naming-heuristic)

  - Produz: `valorPago` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.6, embedding)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.contas-pagar.CriarContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ListarContasPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `idContaPagar` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction` via `idContaPagar` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.CriarContaPagarAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.CriarContaPagarAction -> tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.CriarContaPagarAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.CriarContaPagarAction -> tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.CriarContaPagarAction -> tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.CriarContaPagarAction -> tiny.v3.contas-pagar.ObterContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.CriarContaPagarAction -> tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.CriarContaPagarAction -> tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-pagar.CriarContaPagarAction (numeroDocumento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-pagar.ObterContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (dataVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.contas-receber.BaixarContaReceberAction (historico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ListarContasPagarAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (cliente.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.categorias.AtualizarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-pagar.ListarContasPagarAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contas-receber.CriarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contatos.AtualizarContatoAction (tipoPessoa; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contatos.AtualizarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.contatos.CriarContatoContatoAction (telefone; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.formas-pagamento.ObterFormaPagamentoAction (idFormaPagamento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.orcamentos.AtualizarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.orcamentos.CriarOrcamentoAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (atualizarContaRecorrente; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (desconto; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-pagar.CriarContaPagarAction (diaVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction (idContaPagar; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-pagar.ObterContaPagarAction (idContaPagar; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction (idContaPagar; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-receber.AtualizarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction -> tiny.v3.contas-receber.CriarMarcadoresContaReceberAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-pagar.CriarContaPagarAction (data; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-pagar.ExcluirMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-pagar.ObterContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-pagar.ObterMarcadoresContaPagarAction (idContaPagar; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterRecebimentosContaPagarAction -> tiny.v3.contas-receber.BaixarContaReceberAction (valorPago; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (dataVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (historico; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ListarContasReceberAction -> tiny.v3.contas-pagar.ListarContasPagarAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.contas-pagar.ListarContasPagarAction (situacao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-pagar.AtualizarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterMarcadoresContaReceberAction -> tiny.v3.contas-pagar.CriarMarcadoresContaPagarAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (valorPago; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterRecebimentosContaReceberAction -> tiny.v3.contas-pagar.ObterContaPagarAction (idContaPagar; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.CriarContatoContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarTiposDeContatosAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (dataVencimento; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ObterContatoContatoAction -> tiny.v3.contas-pagar.ListarContasPagarAction (idContato; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ListarModelosOrcamentoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.orcamentos.ObterOrcamentoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (contato.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-compra.ObterOrdemCompraAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.ordem-servico.ObterOrdemServicoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; schema-match 0.85) — pendente validacao dinamica



