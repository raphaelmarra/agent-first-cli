# GRAFO — dependências do workflow "criar pedido" (Tiny v2)

> Consolidação das arestas dos 16 modelos em `modelos/*.md` (spec v3.2). Direção normalizada: `from` = produtor da evidência, `to` = consumidor.
> Toda aresta com `confidence < 1` gera entrada em LACUNAS.md (seção "validação dinâmica") até confirmação por tráfego (fase 2).
> Escopo: subgrafo das dependências do "criar pedido" — NÃO é o inventário completo da v2 (a nav completa, 129 links, está em `fontes/nav-v2.txt`).

## Nós (16 modelados)

| id | method | path | domain | risk |
|---|---|---|---|---|
| tiny.v2.pedidos.incluir | POST | /api2/pedido.incluir.php | pedidos | write |
| tiny.v2.pedidos.obter | POST | /api2/pedido.obter.php | pedidos | read |
| tiny.v2.pedidos.pesquisar | POST | /api2/pedidos.pesquisa.php | pedidos | read |
| tiny.v2.pedidos.alterar | POST | /api2/pedido.alterar.php | pedidos | write |
| tiny.v2.pedidos.lancar-estoque | POST | /api2/pedido.lancar.estoque.php | pedidos | write |
| tiny.v2.pedidos.lancar-contas | POST | /api2/pedido.lancar.contas.php | pedidos | write |
| tiny.v2.contatos.pesquisar | POST | /api2/contatos.pesquisa.php | contatos | read |
| tiny.v2.contatos.obter | POST | /api2/contato.obter.php | contatos | read |
| tiny.v2.contatos.incluir | POST | /api2/contato.incluir.php | contatos | write |
| tiny.v2.produtos.pesquisar | POST | /api2/produtos.pesquisa.php | produtos | read |
| tiny.v2.produtos.obter | POST | /api2/produto.obter.php | produtos | read |
| tiny.v2.produtos.obter-estoque | POST | /api2/produto.obter.estoque.php | produtos | read |
| tiny.v2.listas-precos.pesquisar | POST | /api2/listas.precos.pesquisa.php | listas-precos | read |
| tiny.v2.vendedores.pesquisar | POST | /api2/vendedores.pesquisa.php | vendedores | read |
| tiny.v2.tabelas.formas-pagamento | POST | /api2/tabelas.formas.pagamento.php | tabelas | read |
| tiny.v2.tabelas.pedido | POST | /api2/tabelas.pedido.php | tabelas | read |

## Stubs externos (`external: true`)

Existência evidenciada por link de navegação da própria fonte (`fontes/nav-v2.txt`) ou link literal na página (doc-note); **comportamento nunca evidenciado** (spec v3.2).

| id | evidência de existência |
|---|---|
| tiny.v2.notas-fiscais.obter | `"/api-v2/notas-fiscais/obter-nota"` (nav) |
| tiny.v2.contas-receber.pesquisar | `"/api-v2/contas-receber/pesquisar-contas-receber"` (nav) |
| tiny.v2.pedidos.atualizar-situacao | `"/api-v2/pedidos/atualizar-situacao"` (nav) |
| tiny.v2.pedidos.estornar-estoque | `"/api-v2/pedidos/estornar-estoque"` (nav) |
| tiny.v2.pedidos.estornar-contas | `"/api-v2/pedidos/estornar-contas"` (nav) |
| tiny.v2.pedidos.incluir-marcadores | `"/api-v2/pedidos/incluir-marcadores"` (nav) — evidencia o recurso marcador |
| tiny.v2.contatos.alterar | `"/api-v2/contatos/alterar-contato"` (nav) |
| tiny.v2.produtos.atualizar-estoque | `"/api-v2/produtos/atualizar-estoque"` (nav) |
| tiny.v2.tags.pesquisar | `"/api-v2/tags/pesquisar-tags"` (nav) |
| tiny.v2.tabelas.lista-municipios | link literal em pesquisar/incluir-contato (Observações) + nav |
| tiny.v2.tabelas.lista-paises | nota (3) de incluir-contato + `"/api-v2/tabelas/lista-paises"` (nav) |
| tiny.v2.tabelas.codigos-erros | links literais em pesquisar/obter/incluir-contato + nav |
| tiny.v2.tabelas.nota-fiscal | `"/api-v2/tabelas/tabelas-nota-fiscal"` (nav) — citada como "tabela NFe" em pedidos |

## Arestas (50 únicas; espelhos registrados uma vez)

### confidence 0.85 — schema-match (nome+tipo exato) — 13

| # | from | to | type | field |
|---|---|---|---|---|
| 1 | pedidos.incluir | pedidos.obter | produces | pedido.id |
| 2 | pedidos.incluir | pedidos.alterar | produces | pedido.id |
| 3 | pedidos.incluir | pedidos.lancar-estoque | produces | pedido.id |
| 4 | pedidos.incluir | pedidos.lancar-contas | produces | pedido.id |
| 5 | pedidos.pesquisar | pedidos.obter | produces | pedido.id |
| 6 | pedidos.pesquisar | pedidos.alterar | produces | pedido.id |
| 7 | pedidos.pesquisar | pedidos.lancar-estoque | produces | pedido.id |
| 8 | pedidos.pesquisar | pedidos.lancar-contas | produces | pedido.id |
| 9 | contatos.pesquisar | contatos.obter | produces | contato.id (reforço doc-note em obter) |
| 10 | contatos.incluir | contatos.obter | produces | contato.id |
| — | produtos.pesquisar | produtos.obter | produces | produto.id |
| — | produtos.pesquisar | produtos.obter-estoque | produces | produto.id |
| — | produtos.obter | produtos.obter-estoque | produces | produto.id |

(13 arestas.)

### confidence 0.7 — naming-heuristic — 19

| from | to | type | field |
|---|---|---|---|
| contatos.pesquisar | pedidos.incluir | produces | contato.codigo / cpf_cnpj |
| produtos.pesquisar | pedidos.incluir | produces | produto.id / codigo |
| listas-precos.pesquisar | pedidos.incluir | produces | lista_preco.id |
| vendedores.pesquisar | pedidos.incluir | produces | vendedor.id |
| pedidos.obter | contatos.obter | produces | contato.codigo |
| pedidos.obter | produtos.obter | produces | produto.codigo / id |
| pedidos.obter | vendedores.pesquisar | produces | vendedor.id |
| pedidos.obter | listas-precos.pesquisar | produces | lista_preco.id |
| pedidos.obter | notas-fiscais.obter (stub) | produces | nota_fiscal.id |
| vendedores.pesquisar | pedidos.pesquisar | produces | vendedor.id / nome |
| contatos.pesquisar | listas-precos.pesquisar | produces | lista_preco.id |
| vendedores.pesquisar | contatos.pesquisar | produces | vendedor.id / nome |
| contatos.obter | listas-precos.pesquisar | produces | lista_preco.id |
| contatos.obter | vendedores.pesquisar | produces | vendedor.id |
| contatos.incluir | contatos.pesquisar | produces | contato.codigo / cpf_cnpj |
| vendedores.pesquisar | contatos.incluir | produces | vendedor.id (reforço doc-note: nota 7) |
| produtos.obter | pedidos.incluir | produces | produto.id / codigo / unidade / preco |
| produtos.obter | contatos.obter | produces | contato.id (fornecedor) |
| produtos.obter | produtos.obter | produces (auto) | produto.id (pai/variação/kit) |
| listas-precos.pesquisar | produtos.pesquisar | produces | lista_preco.id |
| tags.pesquisar (stub) | produtos.pesquisar | produces | tag.id |
| pedidos.lancar-contas | contas-receber.pesquisar (stub) | produces | conta_receber.id / numero_doc |

(22 arestas.)

### confidence 0.5 — doc-note / llm-inference (prosa) — 26

| from | to | type | field | âncora |
|---|---|---|---|---|
| tabelas.pedido | pedidos.incluir | produces (vocab) | situacao | "Situação conforme tabela de pedidos" |
| tabelas.pedido | pedidos.pesquisar | produces (vocab) | situacao | "conforme tabela de situações" |
| tabelas.pedido | pedidos.obter | produces (vocab) | situacao | "Conforme tabela Situações dos Pedidos" |
| tabelas.pedido | pedidos.incluir | produces (vocab) | forma_envio / forma_frete | "Forma conforme tabela" |
| tabelas.formas-pagamento | pedidos.incluir | produces (vocab) | forma_pagamento | "Código conforme tabela de formas" |
| tabelas.formas-pagamento | pedidos.obter | produces (vocab) | forma_pagamento | "Código conforme Formas de pagamento" |
| pedidos.incluir | contato (recurso; stub pedidos.incluir-marcadores não se aplica — stub contatos.*) | writes | contato.* | "Por padrão, os dados do cliente são atualizados" |
| pedidos.incluir | marcador (recurso; stub pedidos.incluir-marcadores) | writes | marcador | "(cria novo se não existir)" |
| pedidos.obter | pedidos.alterar | sequence | payload completo | "A alteração substitui completamente os dados anteriores" |
| pedidos.incluir | pedidos.lancar-estoque | sequence | — | "baixa automática no estoque dos produtos contidos no pedido" |
| pedidos.incluir | pedidos.lancar-contas | consumes | pedido.parcelas | "baseadas nas parcelas configuradas no pedido" |
| pedidos.lancar-estoque | produtos.obter-estoque | writes | estoque.saldo | "baixa automática no estoque" |
| pedidos.incluir | produtos.obter-estoque | sequence | — | erro documentado "sem estoque disponível" |
| contatos.obter | pedidos.incluir | produces (default_source) | cliente.* | "registros encontrados carregam dados adicionais do banco" |
| contatos.incluir | pedidos.incluir | sequence | contato | erro 30 "Cliente ... não encontrado" |
| tabelas.lista-municipios (stub) | contatos.pesquisar / contatos.incluir | produces (vocab) | cidade | links literais + nota 3 |
| tabelas.lista-paises (stub) | contatos.incluir | produces (vocab) | pais | nota 3 |
| tabelas.codigos-erros (stub) | contatos.pesquisar / obter / incluir | produces (vocab) | codigo_erro | links literais |
| pedidos.atualizar-situacao (stub) | pedidos.alterar | (alternativa) | situacao | nav |
| pedidos.estornar-estoque (stub) | pedidos.lancar-estoque | (reversão) | — | nav |
| pedidos.estornar-contas (stub) | pedidos.lancar-contas | (reversão) | — | nav |
| contatos.alterar (stub) | contatos.incluir | (alternativa) | — | nav |
| produtos.atualizar-estoque (stub) | produtos.obter-estoque | writes | estoque.saldo | nav |

(26 arestas, contando cada par from→to separadamente — as 3 linhas multi-target acima valem 2–3 pares.)

## Estatísticas

| origem (evidence.kind) | regra | arestas |
|---|---|---|
| schema-match (nome+tipo) | 0.85 | 13 |
| naming-heuristic | 0.7 | 22 |
| doc-note / prosa | 0.5 | 26 |
| **total** | | **61** |

Nota de contagem: arestas espelhadas em dois modelos (ex.: produces em incluir e consumes em obter) foram registradas uma única vez; arestas multi-target foram expandidas por par. Nenhuma aresta `validated` (fase 2 pendente) — todas geram lacuna de validação dinâmica (ver LACUNAS.md).

## Passadas do pipeline (rastreabilidade)

- **Passada 1 (estrutural):** 13 arestas schema-match.
- **Passada 2 (naming):** 22 arestas (sufixos `id*`, `*_id`, `idVendedor` etc.).
- **Passada 3 (embeddings):** não executada — indisponível neste ambiente (sem sentence-transformers); pares não resolvidos caíram na passada 4. Registrado em RELATORIO.md ("o que faltou").
- **Passada 4 (prosa):** 26 arestas + todos os side_effects/constraints/errors de prosa; executada nos 5 endpoints de escrita (incluir-pedido, alterar-pedido, lancar-estoque, lancar-contas, incluir-contato) e nos demais com notas de rodapé.
