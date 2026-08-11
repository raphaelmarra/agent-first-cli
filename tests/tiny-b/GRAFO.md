# GRAFO — dependências do workflow "criar pedido" (Tiny v2, braço B)

> Consolidação das arestas dos 16 modelos (`modelos/*.md`). Fonte das evidências: `tests/tiny/fontes/` (congelada). Toda aresta com `confidence < 1` gera entrada automática em LACUNAS.md até validação dinâmica. Auditoria adversarial: **pendente externa**.

## Nós (16 em escopo)

| id | método/path | domínio | risk |
|---|---|---|---|
| tiny.v2.pedidos.incluir | POST /api2/pedido.incluir.php | pedidos | write |
| tiny.v2.pedidos.obter | POST /api2/pedido.obter.php | pedidos | read |
| tiny.v2.pedidos.pesquisar | POST /api2/pedidos.pesquisa.php | pedidos | read |
| tiny.v2.pedidos.alterar | POST /api2/pedido.alterar.php | pedidos | write |
| tiny.v2.pedidos.lancar-estoque | POST /api2/pedido.lancar.estoque.php | pedidos | write |
| tiny.v2.pedidos.lancar-contas | POST /api2/pedido.lancar.contas.php | pedidos | write |
| tiny.v2.contatos.pesquisar | POST /api2/contatos.pesquisa.php | contatos | read |
| tiny.v2.contatos.obter | POST /api2/contato.obter.php | contatos | read |
| tiny.v2.contatos.incluir | POST /api2/contato.incluir.php | contatos | write |
| tiny.v2.produtos.pesquisar | POST /api2/produtos.pesquisa.php | produtos | read |
| tiny.v2.produtos.obter | POST /api2/produto.obter.php | produtos | read |
| tiny.v2.produtos.obter-estoque | POST /api2/produto.obter.estoque.php | produtos | read |
| tiny.v2.listas-precos.pesquisar | POST /api2/listas.precos.pesquisa.php | listas-precos | read |
| tiny.v2.vendedores.pesquisar | POST /api2/vendedores.pesquisa.php | vendedores | read |
| tiny.v2.tabelas.formas-pagamento | POST /api2/tabelas.formas.pagamento.php | tabelas | read |
| tiny.v2.tabelas.pedido | POST /api2/tabelas.pedido.php | tabelas | read |

## Stubs externos (`external: true` — existência por link na fonte congelada, nunca comportamento)

| stub | evidência de existência | referenciado por |
|---|---|---|
| tiny.v2.contatos.alterar | nav-v2.txt `/api-v2/contatos/alterar-contato` | incluir-pedido (writes: atualizar_cliente) |
| tiny.v2.pedidos.incluir-marcadores | nav-v2.txt `/api-v2/pedidos/incluir-marcadores` | incluir-pedido (writes: marcador fantasma) |
| tiny.v2.pedidos.estornar-estoque | nav-v2.txt `/api-v2/pedidos/estornar-estoque` | lancar-estoque (sequence) |
| tiny.v2.pedidos.estornar-contas | nav-v2.txt `/api-v2/pedidos/estornar-contas` | lancar-contas (sequence) |
| tiny.v2.pedidos.atualizar-situacao | nav-v2.txt `/api-v2/pedidos/atualizar-situacao` | alterar-pedido (when_not_to_use) |
| tiny.v2.contas-receber.incluir | nav-v2.txt `/api-v2/contas-receber/incluir-conta-receber` | lancar-contas (writes) |
| tiny.v2.tabelas.lista-municipios | nav-v2.txt + link em pesquisar-contatos.md | incluir-pedido, contatos.* (cidade) |
| tiny.v2.tabelas.lista-paises | nav-v2.txt `/api-v2/tabelas/lista-paises` | incluir-pedido, incluir-contato (país) |
| tiny.v2.tabelas.codigos-erros | nav-v2.txt + links em pesquisar-contatos/obter-contato/incluir-contato | codigo_erro |
| tiny.v2.tabelas.tabelas-produto | nav-v2.txt `/api-v2/tabelas/tabelas-produto` | obter-produto (origem, lista serviços) |
| tiny.v2.tags.pesquisar | nav-v2.txt `/api-v2/tags/pesquisar-tags` | pesquisar-produtos (idTag) |
| tiny.v2.notas-fiscais.obter-nota | nav-v2.txt `/api-v2/notas-fiscais/obter-nota` | obter-pedido (id_nota_fiscal) |
| tiny.v2.produtos.atualizar-estoque | nav-v2.txt `/api-v2/produtos/atualizar-estoque` | lancar-estoque (when_not_to_use) |

> `id_deposito` (lancar-estoque) NÃO gerou stub: nenhum endpoint de depósitos na nav v2 congelada → sem evidência de existência; registrado como lacuna (regra v3.2).

## Arestas (deduplicadas)

| # | from → to | type | field | confidence | evidence.kind |
|---|---|---|---|---|---|
| 1 | pedidos.incluir → pedidos.obter | produces→consumes | registro.id → id | 0.85 | schema-match (nome+tipo) |
| 2 | pedidos.incluir → pedidos.pesquisar | produces→consumes | numero_pedido_ecommerce → numeroEcommerce | 0.7 | naming-heuristic |
| 3 | contatos.pesquisar → pedidos.incluir | consumes | contato.codigo/nome/cpf_cnpj → cliente.* | 0.7 | naming-heuristic + doc-note |
| 4 | produtos.pesquisar → pedidos.incluir | consumes | produto.id/codigo → item.* | 0.7 | naming-heuristic + doc-note |
| 5 | vendedores.pesquisar → pedidos.incluir | consumes | vendedor.id → id_vendedor | 0.7 | naming-heuristic + doc-note |
| 6 | listas-precos.pesquisar → pedidos.incluir | consumes | registro.id → id_lista_preco | 0.7 | naming-heuristic |
| 7 | tabelas.formas-pagamento → pedidos.incluir | consumes | forma_pagamento (vocab) | 0.5 | doc-note |
| 8 | tabelas.pedido → pedidos.incluir | consumes | situacao (vocab) | 0.5 | doc-note |
| 9 | pedidos.incluir → contatos.alterar (stub) | writes | dados do cliente (atualizar_cliente="S" default) | 0.5 | doc-note |
| 10 | pedidos.incluir → pedidos.incluir-marcadores (stub) | writes | marcador (cria se inexistente) | 0.5 | doc-note |
| 11 | pedidos.incluir → tabelas.lista-municipios (stub) | consumes | cliente.cidade | 0.5 | doc-note |
| 12 | pedidos.incluir → tabelas.lista-paises (stub) | consumes | cliente.pais | 0.5 | doc-note |
| 13 | pedidos.obter → pedidos.alterar | produces→consumes | pedido.id → id | 0.85 | schema-match |
| 14 | pedidos.obter → pedidos.lancar-estoque | produces→consumes | pedido.id → id | 0.85 | schema-match |
| 15 | pedidos.obter → pedidos.lancar-contas | produces→consumes | pedido.id → id | 0.85 | schema-match |
| 16 | pedidos.pesquisar → pedidos.obter | produces→consumes | pedido.id → id | 0.85 | schema-match |
| 17 | pedidos.pesquisar → pedidos.alterar | produces→consumes | pedido.id → id | 0.85 | schema-match |
| 18 | pedidos.pesquisar → pedidos.lancar-estoque | produces→consumes | pedido.id → id | 0.85 | schema-match |
| 19 | pedidos.pesquisar → pedidos.lancar-contas | produces→consumes | pedido.id → id | 0.85 | schema-match |
| 20 | vendedores.pesquisar → pedidos.pesquisar | consumes | vendedor.id/nome → idVendedor/nomeVendedor | 0.7 | naming-heuristic |
| 21 | tabelas.pedido → pedidos.pesquisar | consumes | situacao (vocab filtro) | 0.5 | doc-note |
| 22 | pedidos.alterar → pedidos.obter | produces→consumes | registro.id → id | 0.85 | schema-match |
| 23 | pedidos.incluir → pedidos.alterar | sequence | estrutura do payload | 0.5 | doc-note ("mesma estrutura XML do serviço de inclusão") |
| 24 | pedidos.lancar-estoque → produtos.obter-estoque | writes | produto.saldo | 0.5 | doc-note ("baixa automática no estoque") |
| 25 | pedidos.lancar-estoque → pedidos.estornar-estoque (stub) | sequence | pedido.id | 0.7 | naming-heuristic |
| 26 | pedidos.lancar-contas → contas-receber.incluir (stub) | writes | conta a receber | 0.5 | doc-note ("gera automaticamente contas a receber") |
| 27 | pedidos.lancar-contas → pedidos.estornar-contas (stub) | sequence | pedido.id | 0.7 | naming-heuristic |
| 28 | pedidos.incluir → pedidos.lancar-contas | consumes | parcelas[] configuradas | 0.5 | doc-note ("baseadas nas parcelas configuradas no pedido") |
| 29 | produtos.obter-estoque → pedidos.incluir | sequence | produto.saldo (pré-checagem) | 0.5 | doc-note (erro "sem estoque disponível") |
| 30 | contatos.pesquisar → contatos.obter | produces→consumes | contato.id → id | 0.85 | schema-match + doc-note |
| 31 | contatos.incluir → contatos.obter | produces→consumes | registro.id → id | 0.85 | schema-match |
| 32 | contatos.obter → pedidos.incluir | produces | contato.codigo/nome/cpf_cnpj → cliente.* | 0.7 | naming-heuristic + doc-note |
| 33 | contatos.incluir → pedidos.incluir | produces | contato.codigo/nome → cliente.* | 0.7 | naming-heuristic + doc-note |
| 34 | vendedores.pesquisar → contatos.pesquisar | consumes | vendedor.id/nome → idVendedor/nomeVendedor | 0.7 | naming-heuristic + doc-note |
| 35 | vendedores.pesquisar → contatos.incluir | consumes | vendedor.id → id_vendedor | 0.7 | naming-heuristic + doc-note |
| 36 | contatos.pesquisar → tabelas.lista-municipios (stub) | consumes | contato.cidade | 0.5 | doc-note (link na página) |
| 37 | contatos.incluir → tabelas.lista-municipios (stub) | consumes | cidade | 0.5 | doc-note (nota 3) |
| 38 | contatos.incluir → tabelas.lista-paises (stub) | consumes | pais | 0.5 | doc-note (nota 3) |
| 39 | contatos.* → tabelas.codigos-erros (stub) | consumes | codigo_erro | 0.5 | doc-note (links nas 3 páginas) |
| 40 | tabelas.pedido → pedidos.obter | consumes | pedido.situacao (vocab) | 0.5 | doc-note |
| 41 | tabelas.formas-pagamento → pedidos.obter | consumes | pedido.forma_pagamento (vocab) | 0.5 | doc-note |
| 42 | pedidos.obter → notas-fiscais.obter-nota (stub) | produces | pedido.id_nota_fiscal | 0.7 | naming-heuristic |
| 43 | produtos.pesquisar → produtos.obter | produces→consumes | produto.id → id | 0.85 | schema-match |
| 44 | produtos.pesquisar → produtos.obter-estoque | produces→consumes | produto.id → id | 0.85 | schema-match |
| 45 | listas-precos.pesquisar → produtos.pesquisar | consumes | registro.id → idListaPreco | 0.7 | naming-heuristic |
| 46 | tags.pesquisar (stub) → produtos.pesquisar | consumes | idTag | 0.7 | naming-heuristic |
| 47 | produtos.obter → produtos.obter (self) | sequence | kit[].item.id_produto → id | 0.7 | naming-heuristic |
| 48 | produtos.obter → produtos.obter (self) | sequence | idProdutoPai → id | 0.7 | naming-heuristic |
| 49 | produtos.obter → contatos.obter | sequence | id_fornecedor → contato | 0.7 | naming-heuristic |
| 50 | produtos.obter → pedidos.incluir | produces | produto.codigo/nome/unidade/preco → item.* | 0.7 | naming-heuristic + doc-note |
| 51 | produtos.obter → tabelas.tabelas-produto (stub) | consumes | origem, cod_lista_servicos | 0.5 | doc-note |
| 52 | listas-precos.pesquisar → pedidos.incluir | produces | registro.id → id_lista_preco | 0.7 | (duplicata de 6 — ver nota) |
| 53 | contatos.pesquisar/obter → listas-precos.pesquisar | sequence | contato.id_lista_preco → registro.id | 0.7 | naming-heuristic |

> Nota: 52 é a mesma relação de 6 vista do lado produtor — mantida uma vez no contador final (dedup = 52 arestas únicas).

## Estatísticas

- Arestas únicas: **52** (consumes/produces 39 · writes 4 · sequence 9)
- Por evidence.kind: schema-match 13 (0.85) · naming-heuristic 21 (0.7) · doc-note 18 (0.5)
- Por confidence: 0.85 → 13 · 0.7 → 21 · 0.5 → 18 · 1.0 (validated) → 0
- Toda aresta < 1.0 → 52 entradas candidatas em LACUNAS.md (consolidadas por tema, não por aresta).
- Passada 4 (prosa) executada em **todos os 6 endpoints de escrita** (normativo) + notas de todos os demais.
- Passada 3 (embeddings) não executada: sem runtime de embeddings no ambiente; pares não resolvidos por 1–2 foram para a 4 (LLM na prosa). Registrado no RELATORIO.md.

## Visão do workflow "criar pedido" (leitura do grafo — não é orquestração, que é Etapa 2)

1. `contatos.pesquisar`/`produtos.pesquisar`/`vendedores.pesquisar`/`listas-precos.pesquisar` resolvem entidades →
2. `produtos.obter-estoque` pré-checa saldo →
3. `pedidos.incluir` cria (com writes fantasmas em contato e marcador) →
4. `pedidos.obter` confirma →
5. `pedidos.lancar-estoque` (writes em saldo) e `pedidos.lancar-contas` (writes em contas a receber) →
6. `tabelas.pedido`/`tabelas.formas-pagamento` fornecem vocabs (hoje `tabela-indocumentada`).
