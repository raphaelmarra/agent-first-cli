# Dominio: categorias

> Artefato GERADO a partir de `odg.yaml` pelo pipeline da Etapa 1. Nao editar a mao.

## Instructions

- Consulte as arestas inline de cada endpoint antes de encadear chamadas.

- Arestas com confidence < 1 sao heuristicas nao validadas — confirme com chamada real antes de depender delas.

- Este dominio consome dados produzidos fora dele: `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction`, `tiny.v3.contas-pagar.ObterContaPagarAction`, `tiny.v3.contas-receber.ObterContaReceberAction`, `tiny.v3.produtos.ObterProdutoAction`.

- Este dominio produz dados consumidos fora dele: `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction`, `tiny.v3.contas-pagar.AtualizarContaPagarAction`, `tiny.v3.contas-pagar.BaixarContaPagarAction`, `tiny.v3.contas-pagar.CriarContaPagarAction`, `tiny.v3.contas-receber.AtualizarContaReceberAction`, `tiny.v3.contas-receber.BaixarContaReceberAction`, `tiny.v3.contas-receber.CriarContaReceberAction`, `tiny.v3.ordem-compra.CriarOrdemCompraAction`, `tiny.v3.ordem-servico.AtualizarOrdemServicoAction`, `tiny.v3.ordem-servico.CriarOrdemServicoAction`, `tiny.v3.produtos.AtualizarProdutoAction`, `tiny.v3.produtos.AtualizarProdutoVariacaoAction`, `tiny.v3.produtos.CriarProdutoAction`.

## Endpoints

### POST /categorias — `tiny.v3.categorias.CriarCategoriaAction`

Criar categoria de produto

- Consome: `descricao`, `filhas`, `filhas.descricao`, `idCategoriaPai`
- Produz: `id`

- Arestas (como produtor):

  - Produz: `idCategoria` -> `tiny.v3.categorias.AtualizarCategoriaAction` (0.7, naming-heuristic)

  - Produz: `idCategoria` -> `tiny.v3.categorias.ExcluirCategoriaAction` (0.7, naming-heuristic)

  - Produz: `idCategoria` -> `tiny.v3.categorias.ObterCategoriaAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `pagamento.categoria.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.categoria.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `filhas.descricao` (0.85, schema-match)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `descricao` (0.6, embedding)




### GET /categorias/todas — `tiny.v3.categorias.ListarArvoreCategoriasAction`

Listar árvore de categorias

- Consome: —
- Produz: `descricao`, `id`

- Arestas (como produtor):

  - Produz: `idCategoria` -> `tiny.v3.categorias.AtualizarCategoriaAction` (0.7, naming-heuristic)

  - Produz: `descricao` -> `tiny.v3.categorias.CriarCategoriaAction` (0.6, embedding)

  - Produz: `idCategoria` -> `tiny.v3.categorias.ExcluirCategoriaAction` (0.7, naming-heuristic)

  - Produz: `idCategoria` -> `tiny.v3.categorias.ObterCategoriaAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `pagamento.categoria.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.categoria.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)





### DELETE /categorias/{idCategoria} — `tiny.v3.categorias.ExcluirCategoriaAction`

Excluir categoria de produto

- Consome: `idCategoria`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction` via `idCategoria` (0.6, embedding)

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `idCategoria` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `idCategoria` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `idCategoria` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idCategoria` (0.6, embedding)




### GET /categorias/{idCategoria} — `tiny.v3.categorias.ObterCategoriaAction`

Obter categoria por identificador

- Consome: `idCategoria`
- Produz: `categoriaPai`, `categoriaPai.descricao`, `categoriaPai.id`, `descricao`, `filhas`, `filhas.descricao`, `filhas.id`, `id`

- Arestas (como produtor):

  - Produz: `descricao` -> `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction` (0.6, embedding)

  - Produz: `idCategoria` -> `tiny.v3.categorias.AtualizarCategoriaAction` (0.7, naming-heuristic)

  - Produz: `filhas.descricao` -> `tiny.v3.categorias.CriarCategoriaAction` (0.85, schema-match)

  - Produz: `idCategoria` -> `tiny.v3.categorias.ExcluirCategoriaAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.AtualizarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.BaixarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-pagar.CriarContaPagarAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.AtualizarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.BaixarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.contas-receber.CriarContaReceberAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.ordem-compra.CriarOrdemCompraAction` (0.7, naming-heuristic)

  - Produz: `pagamento.categoria.id` -> `tiny.v3.ordem-servico.AtualizarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `pagamento.categoria.id` -> `tiny.v3.ordem-servico.CriarOrdemServicoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.AtualizarProdutoVariacaoAction` (0.7, naming-heuristic)

  - Produz: `categoria.id` -> `tiny.v3.produtos.CriarProdutoAction` (0.7, naming-heuristic)



- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction` via `idCategoria` (0.6, embedding)

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `idCategoria` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `idCategoria` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.produtos.ObterProdutoAction` via `idCategoria` (0.6, embedding)




### PUT /categorias/{idCategoria} — `tiny.v3.categorias.AtualizarCategoriaAction`

Editar categoria de produto

- Consome: `descricao`, `idCategoria`, `idCategoriaPai`
- Produz: —


- Arestas (como consumidor):

  - Consumido de: `tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.categorias.CriarCategoriaAction` via `idCategoria` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ListarArvoreCategoriasAction` via `idCategoria` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.categorias.ObterCategoriaAction` via `idCategoria` (0.7, naming-heuristic)

  - Consumido de: `tiny.v3.contas-pagar.ObterContaPagarAction` via `descricao` (0.6, embedding)

  - Consumido de: `tiny.v3.contas-receber.ObterContaReceberAction` via `descricao` (0.6, embedding)




## Optional


Lacunas do dominio (registradas, nunca inventadas):

- [ ] Validar aresta tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction -> tiny.v3.categorias.AtualizarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction -> tiny.v3.categorias.CriarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction -> tiny.v3.categorias.ExcluirCategoriaAction (idCategoria; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction -> tiny.v3.categorias.ObterCategoriaAction (idCategoria; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.categorias.AtualizarCategoriaAction (idCategoria; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.categorias.ExcluirCategoriaAction (idCategoria; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.categorias.ObterCategoriaAction (idCategoria; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.CriarCategoriaAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.categorias.AtualizarCategoriaAction (idCategoria; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.categorias.CriarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.categorias.ExcluirCategoriaAction (idCategoria; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.categorias.ObterCategoriaAction (idCategoria; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ListarArvoreCategoriasAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.categorias.AtualizarCategoriaAction (idCategoria; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.categorias.CriarCategoriaAction (filhas.descricao; schema-match 0.85) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.categorias.ExcluirCategoriaAction (idCategoria; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-pagar.AtualizarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-pagar.BaixarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-pagar.CriarContaPagarAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-receber.AtualizarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-receber.BaixarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.contas-receber.CriarContaReceberAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.ordem-compra.CriarOrdemCompraAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.ordem-servico.AtualizarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.ordem-servico.CriarOrdemServicoAction (pagamento.categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.produtos.AtualizarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.produtos.AtualizarProdutoVariacaoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.categorias.ObterCategoriaAction -> tiny.v3.produtos.CriarProdutoAction (categoria.id; naming-heuristic 0.7) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-pagar.ObterContaPagarAction -> tiny.v3.categorias.AtualizarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.categorias.AtualizarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contas-receber.ObterContaReceberAction -> tiny.v3.categorias.CriarCategoriaAction (descricao; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.contatos.ListarContatosAction -> tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction (offset; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.categorias.ExcluirCategoriaAction (idCategoria; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.produtos.ObterProdutoAction -> tiny.v3.categorias.ObterCategoriaAction (idCategoria; embedding 0.6) — pendente validacao dinamica

- [ ] Validar aresta tiny.v3.separacao.ListarSeparacaoAction -> tiny.v3.categorias-receita-despesa.ListarCategoriasReceitaDespesaAction (offset; embedding 0.6) — pendente validacao dinamica



