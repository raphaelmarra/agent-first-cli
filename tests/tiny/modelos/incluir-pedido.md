# Modelo — incluir-pedido

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2, "Escopo do artefato").
> Fonte congelada: `fontes/incluir-pedido.html` (SSR completo) + `fontes/incluir-pedido.md` (render Markdown oficial da mesma página — base das âncoras).
> Auditoria adversarial: **pendente externa** (spec v3.2 — quem dispara é o orquestrador, nunca o executor).

## Nó

```yaml
id: tiny.v2.pedidos.incluir
method: POST
path: https://api.tiny.com.br/api2/pedido.incluir.php
domain: pedidos
source:
  kind: scrape            # doc HTML SSR + render .md oficial (Mintlify); sem spec OpenAPI v2
  ref: fontes/incluir-pedido.md
summary: "Inclui novos pedidos de venda no sistema (payload XML ou JSON form-encoded)."
produces: [pedido.id, pedido.numero]
consumes: [contato.codigo, produto.id, produto.codigo, lista_preco.id, vendedor.id]
```

## Parâmetros de envelope (fora do payload)

| campo | type | required | vocab | slot | provenance |
|---|---|---|---|---|---|
| token | string | sim | free | — (auth) | documented |
| formato | string | sim | enum: [json] | data | documented |
| pedido | xml/json | sim | free | data | documented |

Proveniência da tabela: documented — "Chave gerada para identificar sua empresa" (tabela Parâmetros).

## Campos (request — payload `pedido`)

Proveniência por tabela (v3.2): todos os campos abaixo são `documented`, fonte = tabela homônima em `fontes/incluir-pedido.md`. Exceções citam âncora própria. `slot`/`match_role` são `inferred` por heurística de naming + notas (passada 2/4), salvo indicação.

### Dados Gerais

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| data_pedido | string(10) | não | free (format: data dd/mm/aaaa) | data | none | |
| data_prevista | string(10) | não | free (data) | data | none | |
| id_lista_preco | int | não | free | informable | blocking-key | → aresta listas-precos |
| numero_pedido_ecommerce | string(50) | não | free | data | blocking-key | duplicata rejeitada (ver errors) |
| id_ecommerce | int | não | free | data | unknown | efeito não documentado → lacuna L-INC-1 |
| ecommerce | string(50) | não | free | data | none | |
| situacao | string(15) | não | enum externo: tabela de pedidos | data | none | "Situação conforme tabela de pedidos" → aresta tabelas-pedido |
| numero_ordem_compra | string(10) | não | free | data | none | |

### Cliente

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| cliente.nome | string(30) | **sim** | free | data | match-evidence | |
| cliente.codigo | string(30) | não | free | informable | blocking-key | "Código para pesquisa do cliente"; nota: "Campos de código buscam registros existentes; registros encontrados carregam dados adicionais do banco" (Notas Importantes) |
| cliente.nome_fantasia | string(60) | não | free | data | none | |
| cliente.tipo_pessoa | string(1) | não | enum: [F, J, E] | data | none | |
| cliente.cpf_cnpj | string(18) | não | free (format: cpf_cnpj) | data | unknown | papel de busca não documentado nesta página → lacuna L-INC-2 |
| cliente.ie | string(18) | não | free | data | none | |
| cliente.rg | string(10) | não | free | data | none | |
| cliente.endereco … cliente.email (numero, complemento, bairro, cep, cidade, uf, pais, fone) | string | não | free | data | none | cidade/país "conforme tabela de municípios"/"conforme tabela" — tabelas externas sem endpoint na doc → lacuna L-INC-3 |
| cliente.atualizar_cliente | string(1) | não | enum: [S, N] | data | none | **default "S"** — "padrão \"S\""; nota: "Por padrão, os dados do cliente são atualizados" (Notas Importantes) → aresta `writes` contato |
| cliente.cpfConsumidorFinal | string(18) | não | free (cpf) | data | none | |

### Endereço de entrega — `endereco_entrega.*` (12 campos, todos opcionais, slot `data`, match_role `none`)

tipo_pessoa, cpf_cnpj, endereco, numero, complemento, bairro, cep, cidade, uf, fone, nome_destinatario, ie. Tabela: "Endereço de Entrega (Opcional, se diferente do cliente)".

### Itens — `itens[].item.*`

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| item.id_produto | int | não | free | informable | blocking-key | "ID do produto" → aresta produtos (naming + nota de busca) |
| item.codigo | string(60) | não | free | informable | blocking-key | nota: campos de código buscam registros existentes |
| item.descricao | string(120) | **sim** | free | data | none | |
| item.unidade | string(3) | **sim** | free (ex.: UN, KG) | data | none | |
| item.quantidade | decimal | **sim** | free ("." como separador) | data | none | |
| item.valor_unitario | decimal | **sim** | free | data | none | default_source: não documentado (lista de preço?) → lacuna L-INC-4 |
| item.aliquota_comissao | decimal | não | free | data | none | |
| item.informacao_adicional | string | não | free | data | none | |

Constraint documentada: `itens[]` obrigatório (tabela Itens).

### Marcadores — `marcadores[].marcador.*`

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| marcador.id | int | não | free | informable | blocking-key | "ID do marcador existente" |
| marcador.descricao | string(50) | não | free | data | none | "Descrição (cria novo se não existir)" + nota "Marcadores não encontrados são criados automaticamente" → aresta `writes` marcador |

### Pagamento / Parcelas

| campo | type | required | vocab | slot | match_role | notas |
|---|---|---|---|---|---|---|
| forma_pagamento | string(30) | não | enum externo: tabela de formas | data | none | "Código conforme tabela de formas" → aresta tabelas-formas-pagamento |
| meio_pagamento | string(100) | não | free | data | none | |
| parcela.dias | int(20) | não | free | data | none | |
| parcela.data | string(10) | não | free (data) | data | none | |
| parcela.valor | decimal | não | free | data | none | |
| parcela.obs | string(100) | não | free | data | none | |
| parcela.destino | string(50) | não | enum solto: [Caixa, Contas a Receber] | data | none | |
| parcela.forma_pagamento | string(30) | não | enum externo | data | none | |
| parcela.meio_pagamento | string(100) | não | free | data | none | |

### Transporte / Descontos / Observações / Vendedor / Tributário / Intermediador / Pagamentos integrados

Todos `data`, match_role `none`, opcionais, salvo:

| campo | notas |
|---|---|
| frete_por_conta | enum: [R, D] |
| forma_envio | "Forma conforme tabela" — tabela externa sem endpoint na doc → lacuna L-INC-3 |
| id_vendedor | informable, blocking-key → aresta vendedores; nota: "Vendedores não existentes geram erro" |
| nome_vendedor | "desconsiderado se id_vendedor informado" → constraint relational |
| intermediador.nome / .cnpj | **condicional**: "obrigatório se presente" → constraint Requires |
| pagamento_integrado.tipo_pagamento | "Código conforme tabela NFe" — tabela externa → lacuna L-INC-3 |
| pagamento_integrado.{valor, cnpj_intermediador, codigo_autorizacao, codigo_bandeira} | **obrigatório** se `pagamentos_integrados` presente (ocorrência condicional do elemento) → constraint Requires |

## Campos (response — `retorno`)

Proveniência por tabela: documented — tabela Retorno. Todos slot `requestable`.

| campo | type | ocorrência | notas |
|---|---|---|---|
| retorno.status_processamento | int | sempre | "Conforme tabela \"Status de Processamento\"" — tabela externa → lacuna L-INC-3 |
| retorno.status | string | sempre | enum: [OK, Erro] |
| retorno.codigo_erro | int | condicional | quando status = Erro |
| retorno.erros[].erro | string | condicional | |
| retorno.registros[].registro.sequencia | int | condicional | |
| retorno.registros[].registro.status | string | condicional | enum: [OK, Erro] |
| retorno.registros[].registro.codigo_erro / .erros[].erro | int/string | condicional | |
| **retorno.registros[].registro.id** | int | condicional | "ID do pedido no Olist ERP" → `pedido.id` produzido |
| **retorno.registros[].registro.numero** | int | condicional | "Número do pedido no Olist" → `pedido.numero` produzido |

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Criar pedido de venda novo (um ou vários por chamada — retorno é lista de registros)."
  when_not_to_use: "Alterar pedido existente (usar pedido.alterar.php); consultar (pedido.obter/pesquisa)."
  side_effects:
    - "Atualiza cadastro do cliente por padrão (atualizar_cliente padrão \"S\")" — documented: '"S" (Sim) ou "N" (Não) - padrão "S"' (tabela Cliente) + "Por padrão, os dados do cliente são atualizados" (Notas Importantes)
    - "Cria marcador automaticamente se descrição inexistente" — documented: "(cria novo se não existir)" (tabela Marcadores) + nota homônima
    - "Campos de código (cliente.codigo, item.codigo) buscam registros existentes e carregam dados adicionais do banco" — documented: nota "Comportamento de busca" (Notas Importantes)
risk: write
idempotent: unknown   # duplicata de numero_pedido_ecommerce é rejeitada (ver errors), mas idempotência formal não é declarada → lacuna L-INC-5
auth: "token estático como parâmetro form-encoded em toda chamada" — documented (tabela Parâmetros)
errors:
  - status: "retorno.status = Erro, codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial antes de prosseguir"
    evidence: '"token invalido" (Exemplos de Retorno > Erro - Autenticação)'
  - status: "codigo_erro = 31"
    condition: "campo obrigatório faltando (ex.: cliente.nome, itens)"
    action: "preencher o campo indicado na mensagem"
    evidence: '"O campo cliente.nome é obrigatório" (Exemplos de Retorno > Erro - Validação)'
  - status: "codigo_erro = 30"
    condition: "cliente não encontrado pelo código"
    action: "pesquisar contato (contato.pesquisa.php) ou incluir antes (contato.incluir.php)"
    evidence: '"Cliente com código CLI999 não encontrado" (Exemplos de Retorno)'
  - status: "codigo_erro = 30"
    condition: "produto sem estoque disponível"
    action: "consultar saldo (produto.obter.estoque.php) antes de incluir"
    evidence: '"Produto PROD-001 sem estoque disponível" (Exemplos de Retorno)'
  - status: "codigo_erro = 30"
    condition: "pedido duplicado (numero_pedido_ecommerce já existe)"
    action: "obter o pedido existente em vez de re-incluir; não retentar com o mesmo número"
    evidence: '"Pedido com número LOJA-2024-5678 já existe" (Exemplos de Retorno)'
constraints:
  - type: relational
    fields: [id_vendedor, nome_vendedor]
    evidence: '"Nome (desconsiderado se id_vendedor informado)" (tabela Vendedor)'
  - type: Requires
    fields: [intermediador, intermediador.nome, intermediador.cnpj]
    evidence: '"obrigatório se presente" (tabela Intermediador)'
  - type: Requires
    fields: [pagamentos_integrados, pagamento_integrado.*]
    evidence: 'ocorrência "condicional"/"obrigatório" (tabela Pagamentos Integrados)'
  - type: Requires
    fields: [itens, item.descricao, item.unidade, item.quantidade, item.valor_unitario]
    evidence: 'ocorrência "obrigatório" (tabela Itens)'
examples:
  - ref: "Exemplo de Parâmetro XML/JSON Simplificado e Completo; Exemplo de Chamada com XML/REST com JSON; Exemplos de Retorno (sucesso + 5 erros)" — todos reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.pedidos.incluir | tiny.v2.pedidos.obter | produces | pedido.id | 0.85 | schema-match | nome+tipo exato: `registros[].registro.id` (int) → parâmetro `id` (int) de obter |
| tiny.v2.pedidos.incluir | tiny.v2.pedidos.alterar | produces | pedido.id | 0.85 | schema-match | idem → parâmetro `id` de alterar |
| tiny.v2.pedidos.incluir | tiny.v2.pedidos.lancar-estoque | produces | pedido.id | 0.85 | schema-match | idem |
| tiny.v2.pedidos.incluir | tiny.v2.pedidos.lancar-contas | produces | pedido.id | 0.85 | schema-match | idem |
| tiny.v2.contatos.pesquisar | tiny.v2.pedidos.incluir | consumes | contato.codigo | 0.7 | naming-heuristic | `cliente.codigo` "Código para pesquisa do cliente" |
| tiny.v2.produtos.pesquisar | tiny.v2.pedidos.incluir | consumes | produto.id / produto.codigo | 0.7 | naming-heuristic | `item.id_produto`, `item.codigo` |
| tiny.v2.listas-precos.pesquisar | tiny.v2.pedidos.incluir | consumes | lista_preco.id | 0.7 | naming-heuristic | `id_lista_preco` |
| tiny.v2.vendedores.pesquisar | tiny.v2.pedidos.incluir | consumes | vendedor.id | 0.7 | naming-heuristic | `id_vendedor` + nota "Vendedores não existentes geram erro" |
| tiny.v2.tabelas.pedido | tiny.v2.pedidos.incluir | produces (vocab) | situacao | 0.5 | doc-note | '"Situação conforme tabela de pedidos" (Dados Gerais)' |
| tiny.v2.tabelas.formas-pagamento | tiny.v2.pedidos.incluir | produces (vocab) | forma_pagamento | 0.5 | doc-note | '"Código conforme tabela de formas" (Informações de Pagamento)' |
| tiny.v2.pedidos.incluir | tiny.v2.contatos.* (recurso contato) | writes | contato | 0.5 | doc-note | "Por padrão, os dados do cliente são atualizados" (Notas Importantes) |
| tiny.v2.pedidos.incluir | tiny.v2.marcadores.* (recurso marcador) | writes | marcador | 0.5 | doc-note | "(cria novo se não existir)" (tabela Marcadores) |

## Lacunas

- **L-INC-1** — efeito de `id_ecommerce`/`ecommerce`/`numero_pedido_ecommerce` em combinação (dedupe? acoplamento?) não documentado nesta página; só a rejeição de duplicata por `numero_pedido_ecommerce` é evidenciada (exemplo de erro).
- **L-INC-2** — se `cliente.cpf_cnpj` também atua como chave de busca do cliente (a nota só menciona "campos de código").
- **L-INC-3** — tabelas de domínio citadas sem endpoint nesta doc: municípios, países, formas de envio, tabela NFe (tipo_pagamento), "Status de Processamento", códigos de erro completos.
- **L-INC-4** — `default_source` de `item.valor_unitario` (lista de preço? cadastro do produto?) não documentado.
- **L-INC-5** — idempotência formal do endpoint (retentativa segura) não declarada.
- **L-INC-6** — limitação de tamanho do lote (quantos pedidos por chamada) não documentada.
- **L-INC-7** — rate limits e comportamento assíncrono (`status_processamento` parcial) não documentados nesta página.

## QA (v3.2)

- Checklist endpoint de escrita: `risk` ✓, `semantics` ✓, `errors` ✓, `constraints` ✓ — completo.
- Estabilidade de prosa: afirmações das Notas Importantes extraídas com âncora, re-escritas do zero 2× após re-leitura da seção — estáveis nas 3 versões (side_effects de cliente/marcador/busca por código).
- Auditoria adversarial: **pendente externa**.
- Revisão amostral: este endpoint entra na amostra (fonte re-conferida integralmente contra `fontes/incluir-pedido.md`).
