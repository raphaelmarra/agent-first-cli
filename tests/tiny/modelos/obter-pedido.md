# Modelo — obter-pedido

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/obter-pedido.html` + `fontes/obter-pedido.md` (render oficial — base das âncoras).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.obter
method: POST
path: https://api.tiny.com.br/api2/pedido.obter.php
domain: pedidos
source: { kind: scrape, ref: fontes/obter-pedido.md }
summary: "Obtém dados completos de um pedido específico pelo ID interno."
produces: [pedido.id, pedido.numero, pedido.numero_ecommerce, pedido.situacao, pedido.cliente.codigo, pedido.itens[].item.codigo, pedido.itens[].item.id_produto, pedido.id_vendedor, pedido.id_lista_preco, pedido.id_nota_fiscal, pedido.marcadores[].marcador.id]
consumes: [pedido.id]
```

## Parâmetros

| campo | type | required | vocab | slot | match_role | provenance | evidence |
|---|---|---|---|---|---|---|---|
| token | string | sim | free | — (auth) | — | documented | tabela Parâmetros |
| formato | string | sim | enum: [json] | data | none | documented | tabela Parâmetros |
| id | int | sim | free | informable | blocking-key | documented | "ID do pedido no Olist ERP" (tabela Parâmetros) |

## Campos (response)

Proveniência por tabela: documented — tabelas de "Estrutura de Campos de Retorno". Todos slot `requestable`.

- **Raiz:** retorno.status_processamento (int, "Conforme tabela Status de Processamento" → lacuna L-GLOBAL-1), retorno.status (enum [OK, Erro]), retorno.codigo_erro (int, condicional, "Conforme tabela Códigos de erro" → L-GLOBAL-1), retorno.erros[].
- **Dados gerais:** pedido.id (int), pedido.numero (int), pedido.numero_ecommerce (string 50), data_pedido, data_prevista, data_faturamento, data_envio, data_entrega (string 10, dd/mm/aaaa), pedido.situacao (string 15 — vocab enum documentado nas Notas: "Em aberto, Aprovado, Preparando envio, Faturado, Pronto para envio, Enviado, Entregue, Cancelado"), obs, obs_interna, numero_ordem_compra.
- **Lista de preços:** pedido.id_lista_preco, pedido.descricao_lista_preco (tipados `object` na fonte — incoerência de tipo → lacuna L-OBP-1).
- **Cliente** (17 campos, espelha incluir-pedido sem `atualizar_cliente`/`cpfConsumidorFinal`): codigo, nome, nome_fantasia, tipo_pessoa (enum [F,J,E]), cpf_cnpj, ie, rg, endereco, numero, complemento, bairro, cep, cidade ("conforme Tabela de Cidades" → L-GLOBAL-2), uf, pais ("conforme Tabela de Países" → L-GLOBAL-2), fone, email.
- **Endereço de entrega** (12 campos, idem incluir).
- **Itens:** item.id_produto (int), item.codigo (string 20 — diverge do tamanho 60 em incluir → L-OBP-2), descricao, unidade, quantidade, valor_unitario, info_adicional (nome diverge de `informacao_adicional` em incluir → L-OBP-2).
- **Pagamento:** condicao_pagamento, forma_pagamento ("Código conforme Formas de pagamento" → aresta vocab tabelas-formas-pagamento), meio_pagamento.
- **Parcelas:** dias, data, valor, obs, forma_pagamento, meio_pagamento (sem `destino` — diverge de incluir → L-OBP-2).
- **Marcadores:** marcador.id, descricao, cor (hex).
- **Frete:** nome_transportador, frete_por_conta (enum documentado [R, D, T, 3, 4, S] — **mais amplo que os [R, D] da página incluir** → divergência registrada, L-OBP-3), forma_frete, forma_envio, valor_frete, codigo_rastreamento, url_rastreamento.
- **Totais:** valor_desconto, outras_despesas, total_produtos, total_pedido.
- **Vendedor:** id_vendedor (int), nome_vendedor.
- **Outros:** deposito (string), id_nota_fiscal (int → stub externo notas fiscais), ecommerce.{id, numeroPedidoEcommerce, numeroPedidoCanalVenda, nomeEcommerce, canalVenda}, intermediador.{nome, cnpj, cnpjPagamento}, id_natureza_operacao (string), pagamentos_integrados[].pagamento_integrado.{valor, tipo_pagamento ("conforme Meios de pagamento NFe" → L-GLOBAL-2), cnpj_intermediador, codigo_autorizacao, codigo_bandeira}.

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Ler o estado completo e atual de um pedido já identificado (id interno) — confirmação pós-inclusão, checagem de situação, dados para etapas seguintes (estoque, contas)."
  when_not_to_use: "Descobrir qual pedido interessa sem saber o id (usar pedido.pesquisa.php)."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred: endpoint de leitura, sem side effects documentados; estabilidade: OK nas 3 leituras
auth: "token estático form-encoded" — documented (tabela Parâmetros)
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplos de Retorno > Erro - Autenticação)'
  - status: "codigo_erro = 31"
    condition: "parâmetro id ausente"
    action: "informar id; obter via pesquisa se desconhecido"
    evidence: '"O parâmetro id é obrigatório" (Exemplos de Retorno > Erro - ID Inválido)'
  - status: "codigo_erro = 32"
    condition: "pedido não localizado"
    action: "validar id via pedido.pesquisa.php"
    evidence: '"Pedido não localizado" (Exemplos de Retorno > Erro - Pedido Não Encontrado)'
constraints: []      # nenhuma inter-parâmetro (endpoint de 1 parâmetro de negócio)
examples:
  - ref: "Exemplo de Chamada (curl); Exemplos de Retorno: 3 sucessos (simples, com frete/desconto, cancelado) + 3 erros" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.pedidos.pesquisar | tiny.v2.pedidos.obter | consumes | pedido.id | 0.85 | schema-match | `id` int produzido na pesquisa → parâmetro `id` int |
| tiny.v2.pedidos.incluir | tiny.v2.pedidos.obter | produces | pedido.id | 0.85 | schema-match | (espelho da aresta registrada em incluir-pedido) |
| tiny.v2.pedidos.obter | tiny.v2.contatos.obter | produces | contato.codigo | 0.7 | naming-heuristic | `cliente.codigo` → campo de busca de contatos |
| tiny.v2.pedidos.obter | tiny.v2.produtos.obter | produces | produto.codigo / produto.id | 0.7 | naming-heuristic | `item.codigo`, `item.id_produto` |
| tiny.v2.pedidos.obter | tiny.v2.vendedores.pesquisar | produces | vendedor.id | 0.7 | naming-heuristic | `pedido.id_vendedor` |
| tiny.v2.pedidos.obter | tiny.v2.listas-precos.pesquisar | produces | lista_preco.id | 0.7 | naming-heuristic | `pedido.id_lista_preco` |
| tiny.v2.pedidos.obter | tiny.v2.notas-fiscais.obter (stub, external: true) | produces | nota_fiscal.id | 0.7 | naming-heuristic | `pedido.id_nota_fiscal`; existência do nó: nav da fonte (grupo Notas Fiscais em `fontes/obter-pedido.html`) — verificar em GRAFO.md |
| tiny.v2.tabelas.formas-pagamento | tiny.v2.pedidos.obter | produces (vocab) | forma_pagamento | 0.5 | doc-note | '"Código conforme Formas de pagamento" (Pagamento)' |

## Lacunas

- **L-OBP-1** — `id_lista_preco`/`descricao_lista_preco` tipados como `object` na fonte (provável erro de doc; valor real desconhecido).
- **L-OBP-2** — divergências de schema entre obter e incluir: `item.codigo` tamanho 20 vs 60; `info_adicional` vs `informacao_adicional`; parcela sem `destino` no retorno.
- **L-OBP-3** — `frete_por_conta`: vocab [R,D,T,3,4,S] aqui vs [R,D] na página incluir — qual o conjunto aceito na escrita?
- **L-OBP-4** — campo `pedido.data_envio`/`data_entrega` presentes no schema mas ausentes nos exemplos; quando são populados?

## QA (v3.2)

- Endpoint de leitura — checklist de escrita não se aplica; `risk`/`semantics`/`errors` preenchidos mesmo assim.
- Estabilidade de prosa: enum de situações e frete_por_conta re-extraídos 3× da seção Notas Importantes — estável.
- Auditoria adversarial: **pendente externa**.
