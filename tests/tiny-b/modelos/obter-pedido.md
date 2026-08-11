# Modelo — tiny.v2.pedidos.obter

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/obter-pedido.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.pedidos.obter
method: POST
path: https://api.tiny.com.br/api2/pedido.obter.php
domain: pedidos
source:
  kind: scrape
  ref: tests/tiny/fontes/obter-pedido.md
summary: "Obtém dados completos de um pedido específico pelo ID"
produces: [pedido.id, pedido.numero, pedido.numero_ecommerce, pedido.situacao, pedido.cliente.*, pedido.itens[], pedido.parcelas[], pedido.id_vendedor, pedido.id_nota_fiscal, pedido.total_pedido]
consumes: [pedido.id]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.pedidos.pesquisar → tiny.v2.pedidos.obter | consumes | `pedidos[].pedido.id` → param `id` | 0.85 | schema-match (nome+tipo): "ID do pedido no Olist ERP" (pesquisar-pedidos.md Retorno) ↔ "id — ID do pedido no Olist ERP" (Parâmetros) |
| tiny.v2.pedidos.incluir → tiny.v2.pedidos.obter | consumes | `registro.id` → param `id` | 0.85 | schema-match: "ID do pedido no Olist ERP" (incluir-pedido.md Retorno) |
| tiny.v2.pedidos.obter → tiny.v2.pedidos.alterar | produces | `pedido.id` → param `id` | 0.85 | schema-match: "pedido.id — Número de identificação do pedido" ↔ "id — ID do pedido a ser alterado" (alterar-pedido.md) |
| tiny.v2.pedidos.obter → tiny.v2.pedidos.lancar-estoque | produces | `pedido.id` → param `id` | 0.85 | schema-match: "id — ID do pedido" (lancar-estoque.md) |
| tiny.v2.pedidos.obter → tiny.v2.pedidos.lancar-contas | produces | `pedido.id` → param `id` | 0.85 | schema-match: "id — ID do pedido" (lancar-contas.md) |
| tiny.v2.tabelas.pedido → tiny.v2.pedidos.obter | consumes | `pedido.situacao` (vocab) | 0.5 | doc-note: "pedido.situacao — Conforme tabela Situações dos Pedidos" (Dados Gerais) |
| tiny.v2.tabelas.formas-pagamento → tiny.v2.pedidos.obter | consumes | `pedido.forma_pagamento` (vocab) | 0.5 | doc-note: "pedido.forma_pagamento — Código conforme Formas de pagamento" (Pagamento) |
| tiny.v2.pedidos.obter → tiny.v2.notas-fiscais.obter-nota (stub external) | produces | `pedido.id_nota_fiscal` | 0.7 | naming-heuristic: "pedido.id_nota_fiscal — Identificador da nota fiscal" (Nota Fiscal); existência: nav-v2.txt `/api-v2/notas-fiscais/obter-nota` |

## Metadados por campo

### Request (Parâmetros) — documented

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token | string | sim | free | informable | none |
| formato | string | sim | enum: [json] | informable | none |
| id | int | sim | free | informable | blocking-key |

### Response — principais (proveniência por tabela: documented, obter-pedido.md, seções indicadas)

- **Retorno Raiz**: status_processamento, status, codigo_erro, erros[] — requestable.
- **Dados Gerais**: pedido.id (requestable, blocking-key de saída), numero, numero_ecommerce(50), datas (dd/mm/aaaa), situacao(15, vocab: ver nota abaixo), obs(100), obs_interna(100) — diverge de `obs_internas` do incluir (lacuna `divergencia-intra-fonte`).
- **Cliente** (14 campos, espelha cadastro de contato; nome tamanho 30 — diverge de contatos, 50).
- **Itens**: item.codigo tamanho **20** (incluir diz 60) e `item.info_adicional` (incluir diz `informacao_adicional`) → `divergencia-intra-fonte`.
- **Pagamento/Parcelas**: condicao_pagamento, forma_pagamento ("Código conforme Formas de pagamento"), meio_pagamento; parcela sem `destino` (incluir tem) — divergência de shape, registrada.
- **Marcadores**: marcador.{id, descricao, cor} — `cor` não existe no incluir.
- **Frete**: frete_por_conta vocab documentado na tabela: [R, D, T, 3, 4, S] com descrições CIF/FOB — diverge do incluir ([R, D]) → `divergencia-intra-fonte`.
- **E-commerce**: ecommerce.{id, numeroPedidoEcommerce, numeroPedidoCanalVenda, nomeEcommerce, canalVenda}.
- **Demais**: totais, vendedor, deposito, id_nota_fiscal, intermediador, id_natureza_operacao, pagamentos_integrados.

Vocab de situacao (prosa, "Notas Importantes"): "Em aberto, Aprovado, Preparando envio, Faturado, Pronto para envio, Enviado, Entregue, Cancelado" — **diverge** de "aprovado" (exemplos do incluir), "Atendido" (exemplo do pesquisar) e "aberto"/"aprovado" (observações do alterar) → `divergencia-intra-fonte`.

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Ler o pedido completo (itens, parcelas, cliente, frete, totais) antes de alterar, lançar estoque/contas ou exibir."
  when_not_to_use: "Para localizar o pedido (não tem o id) — usar tiny.v2.pedidos.pesquisar primeiro."
  side_effects: []   # leitura pura; nenhum side effect em prosa
risk: read
idempotent: true   # inferred: leitura por id, sem escrita documentada — estável
auth: "token estático por request (form-encoded)"
errors:
  - {status: "codigo_erro=2", condition: "token invalido", action: "corrigir token", evidence: "Erro - Autenticação"}
  - {status: "codigo_erro=32", condition: "\"Pedido não localizado\"", action: "confirmar id via tiny.v2.pedidos.pesquisar", evidence: "Erro - Pedido Não Encontrado"}
  - {status: "codigo_erro=31", condition: "\"O parâmetro id é obrigatório\"", action: "informar id", evidence: "Erro - ID Inválido"}
constraints: []   # nenhuma inter-parâmetro (apenas 1 param de negócio) — checklist: preenchido
examples:
  - "Sucesso - Pedido Simples / com Frete e Desconto / Cancelado (reais da fonte)"
```

## Lacunas locais

- [ ] `pedido.id_lista_preco` e `pedido.descricao_lista_preco` tipados como `object` na fonte — tipo provavelmente errado → lacuna (tipo ambíguo).
- [ ] "Campos condicionais: Alguns campos só aparecem quando preenchidos" (Notas) — lista exata de campos condicionais não fechada.
- [ ] Vocabs de situacao/frete_por_conta divergentes entre páginas → `divergencia-intra-fonte` (consolidado em LACUNAS.md).
