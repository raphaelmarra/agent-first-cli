# Modelo — tiny.v2.pedidos.incluir

> Artefato ODG de endpoint isolado (spec v3.2 — escopo do artefato). Fonte: `tests/tiny/fontes/incluir-pedido.md` (render markdown oficial; HTML congelado como auditoria). Auditoria adversarial: **pendente externa** (dispara o orquestrador).

## Nó

```yaml
id: tiny.v2.pedidos.incluir
method: POST
path: https://api.tiny.com.br/api2/pedido.incluir.php
domain: pedidos
source:
  kind: scrape            # página de doc congelada (render .md oficial Mintlify)
  ref: tests/tiny/fontes/incluir-pedido.md
summary: "Inclui novos pedidos de venda no sistema"
produces: [pedido.id, pedido.numero, registro.sequencia]
consumes: [contato.codigo, contato.nome, contato.cpf_cnpj, produto.id, produto.codigo, vendedor.id, lista_preco.id, forma_pagamento.codigo, pedido.situacao]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.pedidos.incluir → tiny.v2.pedidos.obter | produces | `retorno.registros[].registro.id` → param `id` | 0.85 | schema-match (nome+tipo): "retorno.registros[].registro.id — ID do pedido no Olist ERP" (seção Retorno) ↔ "id — ID do pedido no Olist ERP" (obter-pedido.md, Parâmetros) |
| tiny.v2.pedidos.incluir → tiny.v2.pedidos.pesquisar | produces | `numero_pedido_ecommerce` → param `numeroEcommerce` | 0.7 | naming-heuristic: campo "numero_pedido_ecommerce — ID do pedido no e-commerce" ↔ param "numeroEcommerce — Número do pedido no e-commerce/sistema" |
| tiny.v2.contatos.pesquisar → tiny.v2.pedidos.incluir | consumes | `contato.codigo/nome/cpf_cnpj` → `cliente.codigo/nome/cpf_cnpj` | 0.7 | naming-heuristic + doc-note: "Campos de código buscam registros existentes; registros encontrados carregam dados adicionais do banco" (Notas Importantes) |
| tiny.v2.produtos.pesquisar → tiny.v2.pedidos.incluir | consumes | `produto.id/codigo` → `item.id_produto/codigo` | 0.7 | naming-heuristic + doc-note: "Campos de código buscam registros existentes" (Notas Importantes) |
| tiny.v2.vendedores.pesquisar → tiny.v2.pedidos.incluir | consumes | `vendedor.id` → `id_vendedor` | 0.7 | naming-heuristic + doc-note: "Vendedores não existentes geram erro" (Notas Importantes) |
| tiny.v2.listas-precos.pesquisar → tiny.v2.pedidos.incluir | consumes | `registro.id` → `id_lista_preco` | 0.7 | naming-heuristic: "id_lista_preco — Identificador da lista de preços" (Dados Gerais) |
| tiny.v2.tabelas.formas-pagamento → tiny.v2.pedidos.incluir | consumes | `forma_pagamento` (vocab) | 0.5 | doc-note: "forma_pagamento — Código conforme tabela de formas" (Informações de Pagamento) |
| tiny.v2.tabelas.pedido → tiny.v2.pedidos.incluir | consumes | `situacao` (vocab) | 0.5 | doc-note: "situacao — Situação conforme tabela de pedidos" (Dados Gerais) |
| tiny.v2.pedidos.incluir → tiny.v2.contatos.alterar (stub external) | writes | dados do cliente | 0.5 | doc-note: "Por padrão, os dados do cliente são atualizados (atualizar_cliente = \"S\")" (Notas Importantes); existência do nó: nav-v2.txt `/api-v2/contatos/alterar-contato` |
| tiny.v2.pedidos.incluir → tiny.v2.pedidos.incluir-marcadores (stub external) | writes | marcador | 0.5 | doc-note: "Marcadores não encontrados são criados automaticamente" (Notas Importantes) + "marcador.descricao — Descrição (cria novo se não existir)" (Marcadores); existência: nav-v2.txt `/api-v2/pedidos/incluir-marcadores` |
| tiny.v2.pedidos.incluir → tiny.v2.tabelas.lista-municipios (stub external) | consumes | `cliente.cidade` | 0.5 | doc-note: "cliente.cidade — Cidade conforme tabela de municípios"; existência: nav-v2.txt `/api-v2/tabelas/lista-municipios` |
| tiny.v2.pedidos.incluir → tiny.v2.tabelas.lista-paises (stub external) | consumes | `cliente.pais` | 0.5 | doc-note: "cliente.pais — País conforme tabela"; existência: nav-v2.txt `/api-v2/tabelas/lista-paises` |

## Metadados por campo (request)

Proveniência por tabela: `documented`, fonte incluir-pedido.md, seção indicada — exceções citam âncora própria.

### Envelope (seção Parâmetros)

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token | string | sim | free | informable | none |
| formato | string | sim | enum: [json] | informable | none |
| pedido | xml/json | sim | free | data | none |

### Dados Gerais do Pedido

| campo | type | required | vocab | slot | match_role | default_source |
|---|---|---|---|---|---|---|
| data_pedido | string(10) | não | free (format: data dd/mm/aaaa) | data | none | — |
| data_prevista | string(10) | não | free (data) | data | none | — |
| id_lista_preco | int | não | free | informable | none | tiny.v2.listas-precos.pesquisar `registro.id` |
| numero_pedido_ecommerce | string(50) | não | free | informable | blocking-key | — (chave de dedup: ver errors) |
| id_ecommerce | int | não | free | informable | none | — |
| ecommerce | string(50) | não | free | data | none | — |
| situacao | string(15) | não | enum indocumentado — "conforme tabela de pedidos" → **lacuna `tabela-indocumentada`** | informable | none | tiny.v2.tabelas.pedido (candidato a validação dinâmica) |
| numero_ordem_compra | string(10) | não | free | data | none | — |

### Cliente (obrigatório; `cliente.nome` obrigatório — erro cod. 31 "O campo cliente.nome é obrigatório")

| campo | type | required | vocab | slot | match_role | default_source |
|---|---|---|---|---|---|---|
| cliente.nome | string(30) | sim | free | informable | match-evidence | tiny.v2.contatos.pesquisar |
| cliente.codigo | string(30) | não | free | informable | blocking-key | tiny.v2.contatos.pesquisar `contato.codigo` |
| cliente.cpf_cnpj | string(18) | não | free (format: cpf_cnpj) | informable | blocking-key | tiny.v2.contatos.pesquisar `contato.cpf_cnpj` |
| cliente.tipo_pessoa | string(1) | não | enum: [F, J, E] | data | none | tiny.v2.contatos.pesquisar/obter |
| cliente.atualizar_cliente | string(1) | não | enum: [S, N], **default "S"** | data | none | default documentado: "\"S\" (Sim) ou \"N\" (Não) - padrão \"S\"" |
| demais campos de endereço/contato (nome_fantasia, ie, rg, endereco, numero, complemento, bairro, cep, cidade, uf, pais, fone, email, cpfConsumidorFinal) | string | não | free (cidade/país conforme tabelas externas) | data | none | carregados do banco quando codigo/cpf_cnpj resolve — "registros encontrados carregam dados adicionais do banco" (Notas) |

### Endereço de Entrega (opcional, se diferente do cliente) — todos `data`, opcionais, vocab free. (proveniência por tabela, documented)

### Itens do Pedido (`itens[]` obrigatório — erro "O campo itens é obrigatório")

| campo | type | required | vocab | slot | match_role | default_source |
|---|---|---|---|---|---|---|
| item.id_produto | int | não | free | informable | blocking-key | tiny.v2.produtos.pesquisar `produto.id` |
| item.codigo | string(60) | não | free | informable | blocking-key | tiny.v2.produtos.pesquisar `produto.codigo` |
| item.descricao | string(120) | sim | free | data | none | tiny.v2.produtos.obter `produto.nome` |
| item.unidade | string(3) | sim | free (ex: UN, KG) | data | none | tiny.v2.produtos.obter `produto.unidade` |
| item.quantidade | decimal | sim | free (sep ".") | data | none | — |
| item.valor_unitario | decimal | sim | free (sep ".") | data | none | tiny.v2.produtos.pesquisar `produto.preco` (com idListaPreco, se aplicável) |
| item.aliquota_comissao, item.informacao_adicional | — | não | free | data | none | — |

### Marcadores / Pagamento / Parcelas / Frete / Descontos / Observações / Vendedor / Tributários / Intermediador / Pagamentos Integrados

| campo | type | required | vocab | slot | match_role | nota |
|---|---|---|---|---|---|---|
| marcador.id | int | não | free | informable | none | marcador existente |
| marcador.descricao | string(50) | não | free | data | none | **cria novo se não existir** (ghost write — ver arestas) |
| forma_pagamento | string(30) | não | enum indocumentado — "Código conforme tabela de formas" → **lacuna `tabela-indocumentada`** | informable | none | default_source: tiny.v2.tabelas.formas-pagamento |
| meio_pagamento | string(100) | não | free | data | none | — |
| parcela.dias / data / valor / obs | — | não | free | data | none | — |
| parcela.destino | string(50) | não | enum parcial: [Caixa, Contas a Receber] ("Destino (Caixa, Contas a Receber)") | data | none | fechado? lacuna |
| parcela.forma_pagamento / meio_pagamento | — | não | mesma tabela de formas | informable | none | — |
| frete_por_conta | string(1) | não | enum documentado aqui: [R, D] — **diverge** de obter-pedido (6 valores) → lacuna `divergencia-intra-fonte` | data | none | — |
| forma_envio / forma_frete | string(30) | não | "conforme tabela" / "cadastrada (ex: PAC)" → lacuna `tabela-indocumentada` (forma_envio) | data | none | — |
| id_vendedor | int | não | free | informable | blocking-key | default_source: tiny.v2.vendedores.pesquisar `vendedor.id` |
| nome_vendedor | string(50) | não | free | informable | match-evidence | "desconsiderado se id_vendedor informado" → constraint |
| intermediador.nome / cnpj | string | condicional | free | data | none | "obrigatório se presente" → constraint AllOrNone |
| pagamento_integrado.* | — | obrigatório se bloco presente | tipo_pagamento "conforme tabela NFe" → lacuna `tabela-indocumentada` | data | none | grupo AllOrNone |

## Metadados por campo (response) — seção Retorno (documented)

`retorno.status_processamento` (int, "Conforme tabela Status de Processamento" → lacuna tabela), `retorno.status` ("OK"|"Erro"), `retorno.codigo_erro`, `retorno.erros[].erro`, `retorno.registros[].registro.{sequencia,status,codigo_erro,erros[],id,numero}`. Slots: `registro.id` e `registro.numero` = **requestable** (produzidos; alimentam obter/alterar/lancar-*).

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Criar pedido de venda novo (manual ou vindo de e-commerce)."
  when_not_to_use: "Para alterar pedido existente — usar tiny.v2.pedidos.alterar (re-enviar numero_pedido_ecommerce já existente retorna erro de duplicidade)."
  side_effects:
    - "Atualiza cadastro do cliente por padrão (atualizar_cliente = \"S\")" — provenance: documented, "Por padrão, os dados do cliente são atualizados" (Notas Importantes)
    - "Cria marcador inexistente automaticamente" — documented, "Marcadores não encontrados são criados automaticamente" (Notas)
    - "Campos de código buscam registros existentes e carregam dados do banco" — documented (Notas)
  # nenhum side effect de prosa instável na verificação Patch 6 — ver RELATORIO.md
risk: write
idempotent: false
  evidence: "erro documentado \"Pedido com número LOJA-2024-5678 já existe\" (Exemplos de Retorno > Erro - Registro duplicado): re-envio com mesmo numero_pedido_ecommerce falha — não é idempotente por numero_pedido_ecommerce; sem numero_pedido_ecommerce o comportamento de dedup não é documentado → lacuna"
auth: "token estático por request (form-encoded), param `token` obrigatório — \"Chave gerada para identificar sua empresa\""
errors:
  - {status: "status_processamento=1, codigo_erro=2", condition: "token invalido", action: "renovar/corrigir token", evidence: "Exemplos de Retorno > Erro - Autenticação"}
  - {status: "status_processamento=2, codigo_erro=31", condition: "campo obrigatório faltando (cliente.nome, itens)", action: "preencher campo", evidence: "Erro - Validação"}
  - {status: "status_processamento=2, codigo_erro=30", condition: "cliente não encontrado pelo código", action: "pesquisar contato antes (tiny.v2.contatos.pesquisar) ou criar (tiny.v2.contatos.incluir)", evidence: "\"Cliente com código CLI999 não encontrado\""}
  - {status: "status_processamento=2, codigo_erro=30", condition: "produto sem estoque disponível", action: "checar tiny.v2.produtos.obter-estoque antes", evidence: "\"Produto PROD-001 sem estoque disponível\""}
  - {status: "status_processamento=2, codigo_erro=30", condition: "pedido duplicado (numero_pedido_ecommerce)", action: "recuperar pedido existente via pesquisar/obter; não reenviar", evidence: "Erro - Registro duplicado"}
  - {status: "codigo_erro=? ", condition: "vendedor inexistente", action: "pesquisar vendedor antes", evidence: "\"Vendedores não existentes geram erro\" (Notas) — código não documentado → lacuna"}
constraints:
  - {type: OnlyOne, fields: [id_vendedor, nome_vendedor], evidence: "\"Nome (desconsiderado se id_vendedor informado)\" (Vendedor) — na prática id_vendedor tem precedência"}
  - {type: AllOrNone, fields: [intermediador.nome, intermediador.cnpj], evidence: "\"condicional — obrigatório se presente\" (Intermediador)"}
  - {type: AllOrNone, fields: [pagamento_integrado.tipo_pagamento, valor, cnpj_intermediador, codigo_autorizacao, codigo_bandeira], evidence: "todos \"obrigatório\" dentro do bloco opcional (Pagamentos Integrados)"}
  - {type: AtLeastOne, fields: [item.id_produto, item.codigo], evidence: "inferred — \"Campos de código buscam registros existentes\" (Notas); doc não diz explicitamente que ao menos um identificador de produto é exigido → confidence baixa, candidata a lacuna se oscilar"}
examples:
  - "Exemplo de Parâmetro XML/JSON Simplificado e Completo (reais da fonte)"
  - "Exemplo de Chamada com XML / REST com JSON (curl form-encoded)"
```

## Lacunas locais

- [ ] Vocab de `situacao` (pedido) não documentado nesta página; tabela tabelas-pedido sem schema → `tabela-indocumentada` (ver LACUNAS.md).
- [ ] Vocab de `forma_pagamento` idem → `tabela-indocumentada`.
- [ ] Vocab de `frete_por_conta`: aqui [R, D]; obter-pedido lista 6 valores → `divergencia-intra-fonte`.
- [ ] `cliente.nome` tamanho 30 aqui vs 50 em contatos → `divergencia-intra-fonte` (tamanho entre endpoints irmãos).
- [ ] `item.codigo` tamanho 60 aqui vs 20 em obter-pedido; `item.informacao_adicional` aqui vs `item.info_adicional` em obter-pedido; `obs_internas` aqui vs `obs_interna` em obter-pedido; `numero_pedido_ecommerce` aqui vs `numero_ecommerce` em obter/pesquisar → `divergencia-intra-fonte` (nomes/tamanhos incluir vs obter).
- [ ] Código de erro para vendedor inexistente não documentado.
- [ ] Dedup sem `numero_pedido_ecommerce` não documentada.
- [ ] Tabela "Status de Processamento" referenciada, sem valores nesta página.
- [ ] Rate limit / limites de payload do array não documentados (lacuna Etapa 0).
