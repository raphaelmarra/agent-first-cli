# tiny.v2.pedido.incluir — modelo enriquecido (spec v3.1)

> Artefato produzido por agente executor isolado, executando `skills/modelar-api-agent-first/SKILL.md` sobre fonte raw única.
> **Fonte (única):** `tests/bench/2026-08-11-enriquecimento-piloto/baseline/fonte-raw.html` — página SSR "Incluir Pedido" (`api-docs.erp.olist.com/api-v2/pedidos/incluir-pedido`).
> **Proveniência:** `documented` = está na fonte, com citação localizável · `inferred` = inferência estável (3 rodadas mentais sobre o mesmo input), com evidência · `validated` = execução real (nenhum item neste artefato). O que a fonte não diz está em **Lacunas** — nada aqui é suposição.
> **Citações:** "Parâmetros" = tabela de parâmetros de transporte · "tabela &lt;grupo&gt;" = tabela de campos do grupo · "Retorno" = tabela de retorno · "nota N" = N-ésimo item da lista "Notas Importantes" (a lista não é numerada na fonte; numeração atribuída na ordem de aparição) · "ex. &lt;nome&gt;" = exemplo nomeado da seção de exemplos · "nav" = barra lateral de navegação da página (hrefs `/api-v2/...` presentes no HTML).

## Identidade

- **id:** `tiny.v2.pedido.incluir` · **method:** POST · **path:** `https://api.tiny.com.br/api2/pedido.incluir.php` — `documented` (bloco "Endpoint")
- **domain:** pedidos
- **summary:** "Serviço destinado a incluir novos pedidos de venda no sistema." — `documented` (descrição sob o título)
- **content-type do request:** `application/x-www-form-urlencoded`, com o payload XML/JSON url-encoded no parâmetro `pedido` — `documented` (ex. "Chamada com XML" e "Chamada REST com JSON")
- **Nota de superfície (Etapa 0, passo 0.0):** a própria página declara alternativa markdown (`<link rel="alternate" type="text/markdown" href="/api-v2/pedidos/incluir-pedido.md">`) — `documented` (HTML head). Não usada; fonte do modelo é o HTML.

## Semântica operacional

- **when_to_use:** incluir um pedido de venda novo — `documented` (descrição do serviço).
- **when_not_to_use:** para alterar um pedido já existente — `inferred`. Evidência: descrição limita o serviço a "novos pedidos"; nav lista `/api-v2/pedidos/alterar-pedido`; ex. "Erro - Registro duplicado" mostra que re-incluir número existente é rejeitado.
- **side_effects:**
  1. **Atualiza o cadastro do cliente por padrão** (`atualizar_cliente` padrão "S") — `documented` (nota 4: "Por padrão, os dados do cliente são atualizados (atualizar_cliente = 'S')"; tabela Cliente: "”S” (Sim) ou “N” (Não) - padrão “S”"). Escrita fora do pedido → exige atenção de workflow.
  2. **Cria marcadores inexistentes automaticamente** — `documented` (nota 6: "Marcadores não encontrados são criados automaticamente"; tabela Marcadores: "Descrição (cria novo se não existir)").
  3. **Campos de código disparam busca de registro existente; registro encontrado carrega dados adicionais do banco** — `documented` (nota 3: "Campos de código buscam registros existentes; registros encontrados carregam dados adicionais do banco").

## Risco, idempotência, auth

- **risk:** `write` (inclusão + escritas fantasmas em cliente e marcadores, acima) — `inferred` a partir de side_effects documentados.
- **idempotent:** `unknown` → lacuna L5. Evidência parcial `documented`: reenvio com mesmo `numero_pedido_ecommerce` é rejeitado com erro "Pedido com número LOJA-2024-5678 já existe" (ex. "Erro - Registro duplicado") — ou seja, há proteção contra duplicidade via esse campo; o comportamento geral de retry não é descrito.
- **auth:** parâmetro `token` no body form-encoded ("Chave gerada para identificar sua empresa") — `documented` (Parâmetros). Página de geração de token existe: nav `/api-v2/gerar-token`. Falha de auth retorna `codigo_erro=2`, "token invalido" — `documented` (ex. "Erro - Autenticação").

## Parâmetros de transporte (fora do payload)

Proveniência de toda a tabela: `documented` (tabela "Parâmetros").

| Parâmetro | Tipo | Ocorr. | Vocab |
|---|---|---|---|
| token | string | obrigatório | livre (chave da empresa) |
| formato | string | obrigatório | único valor citado: `json` ("Formato do retorno (json)") |
| pedido | xml/json | obrigatório | payload do pedido em XML ou JSON, url-encoded (ex. de chamada) |

## Campos do payload — request

Legenda: **vocab** = enum (valores documentados) | free(formato) | externa (tabela referenciada, conteúdo fora da fonte → lacuna). **slot:** informable (identifica/restringe entidade) | data (dado do registro, sem papel de busca documentado). **match_role** só preenchido com evidência; "—" = fonte não diz (lacuna L14). Proveniência de tipo/tamanho/ocorrência: `documented` (tabela do grupo), salvo indicação em "Obs".

### Dados gerais (tabela "Dados Gerais do Pedido")

| Campo | Tipo | Tam | Ocorr. | Vocab | Slot / match_role | Obs |
|---|---|---|---|---|---|---|
| pedido | object | - | obrigatório | — | raiz | |
| data_pedido | string | 10 | opcional | free(data dd/mm/aaaa, nota 2) | data | |
| data_prevista | string | 10 | opcional | free(data) | data | |
| id_lista_preco | int | - | opcional | — | informable / — | ref externa: nav `/api-v2/listas-precos/pesquisar-listas-precos` (aresta A4) |
| numero_pedido_ecommerce | string | 50 | opcional | free | informable / **blocking-key** | chave de dedup: erro "Pedido com número … já existe" (ex. "Erro - Registro duplicado") |
| id_ecommerce | int | - | opcional | — | informable / — | acoplamento com numero_pedido_ecommerce não documentado nesta página → lacuna L6 |
| ecommerce | string | 50 | opcional | free | data | "Plataforma que está enviando o pedido" |
| situacao | string | 15 | opcional | **externa** ("conforme tabela de pedidos") → lacuna L1 | informable / — | valor visto em exemplos: `aprovado` (não exaustivo) |
| numero_ordem_compra | string | 10 | opcional | free | data | |

### Cliente (tabela "Cliente")

| Campo | Tipo | Tam | Ocorr. | Vocab | Slot / match_role | Obs |
|---|---|---|---|---|---|---|
| cliente.nome | string | 30 | obrigatório | free | data | erro 31 quando ausente (ex. "Erro - Validação") |
| cliente.codigo | string | 30 | opcional | free | informable / **blocking-key** | "Código para pesquisa do cliente"; busca registro e carrega dados (nota 3); código inexistente → erro 30 "Cliente com código CLI999 não encontrado" (ex. "Erro - Cliente não encontrado") |
| cliente.nome_fantasia | string | 60 | opcional | free | data | |
| cliente.tipo_pessoa | string | 1 | opcional | **enum: F, J, E** | data | |
| cliente.cpf_cnpj | string | 18 | opcional | free(cpf_cnpj) | data / — | uso em busca não documentado → lacuna L14 |
| cliente.ie | string | 18 | opcional | free | data | ex. completo usa "ISENTO" |
| cliente.rg | string | 10 | opcional | free | data | |
| cliente.endereco / .numero / .complemento / .bairro | string | 50/10/50/30 | opcional | free | data | |
| cliente.cep | string | 10 | opcional | free(cep) | data | |
| cliente.cidade | string | 30 | opcional | **externa** ("conforme tabela de municípios") | data | nav `/api-v2/tabelas/lista-municipios` |
| cliente.uf | string | 30 | opcional | free | data | |
| cliente.pais | string | 50 | opcional | **externa** ("conforme tabela") | data | nav `/api-v2/tabelas/lista-paises` |
| cliente.fone | string | 40 | opcional | free | data | divergência da fonte: ex. simplificado usa tag `<telefone>`; ex. completo e tabela usam `fone` → lacuna L15 |
| cliente.email | string | 50 | opcional | free(email) | data / — | |
| cliente.atualizar_cliente | string | 1 | opcional | **enum: S, N — default S** | data | default S = escrita no cadastro do cliente (nota 4) |
| cliente.cpfConsumidorFinal | string | 18 | opcional | free(cpf) | data | |

**default_source (documented, nota 3):** dados do cliente podem ser inferidos do cadastro existente identificado por `cliente.codigo` — "registros encontrados carregam dados adicionais do banco". Quais campos exatos são carregados → lacuna L9.

### Endereço de entrega (tabela "Endereço de Entrega")

Grupo opcional ("se diferente do cliente"). Campos — todos opcionais, slot data, vocab free: `tipo_pessoa`(1), `cpf_cnpj`(18), `endereco`(50), `numero`(10), `complemento`(50), `bairro`(30), `cep`(10), `cidade`(30), `uf`(30), `fone`(40), `nome_destinatario`(60), `ie`(18).

### Itens (tabela "Itens do Pedido")

| Campo | Tipo | Tam | Ocorr. | Vocab | Slot / match_role | Obs |
|---|---|---|---|---|---|---|
| itens[] / .item | list/object | - | obrigatório | — | — | erro 31 "O campo itens é obrigatório" (ex. "Erro - Validação") |
| item.id_produto | int | - | opcional | — | informable / **blocking-key** | ref externa: nav `/api-v2/produtos/*` (aresta A3) |
| item.codigo | string | 60 | opcional | free | informable / **blocking-key** | busca registro (nota 3); erro usa o código: "Produto PROD-001 sem estoque disponível" (ex. "Erro - Produto sem estoque") |
| item.descricao | string | 120 | obrigatório | free | data | |
| item.unidade | string | 3 | obrigatório | free — valores de exemplo: UN, KG | data | |
| item.quantidade | decimal | - | obrigatório | free(decimal, separador ".", nota 1) | data | |
| item.valor_unitario | decimal | - | obrigatório | free(decimal ".") | data | |
| item.aliquota_comissao | decimal | - | opcional | free(decimal ".") | data | |
| item.informacao_adicional | string | - | opcional | free | data | |

**default_source (documented, nota 3):** dados do item inferíveis do cadastro do produto via `item.codigo`/`item.id_produto`. Se item exige identificador (`id_produto`/`codigo`) ou aceita item avulso só com `descricao` → lacuna L7.

### Marcadores (tabela "Marcadores")

Grupo opcional. `marcador.id` (int, opcional — "ID do marcador existente", informable) · `marcador.descricao` (string 50, opcional — "cria novo se não existir", informable/blocking-key para o marcador). Escrita fantasma: criação automática (nota 6).

### Pagamento (tabela "Informações de Pagamento")

- `forma_pagamento` (string 30, opcional): vocab **externa** — "Código conforme tabela de formas" (nav `/api-v2/tabelas/tabelas-formas-pagamento`) → lacuna L2. Valores vistos em exemplos (não exaustivos, formato instável): `credito`, `dinheiro`, `Cartão de Crédito`.
- `meio_pagamento` (string 100, opcional): free ("Descrição do meio").

### Parcelas (tabela "Parcelas")

Grupo opcional; todos os campos opcionais: `parcela.dias` (int 20), `parcela.data` (string 10, dd/mm/aaaa), `parcela.valor` (decimal "."), `parcela.obs` (string 100), `parcela.destino` (string 50 — valores citados: "Caixa, Contas a Receber"), `parcela.forma_pagamento` (string 30, mesma vocab externa de forma_pagamento), `parcela.meio_pagamento` (string 100). Relação dias↔data não documentada → lacuna L16.

### Transportadora e frete (tabela "Transportadora e Frete")

`nome_transportador` (string 100, free) · `frete_por_conta` (string 1, **enum: R (Remetente), D (Destinatário)**) · `valor_frete` (decimal ".") · `forma_envio` (string 30, "conforme tabela" → externa, lacuna L2; ex. completo usa `X`) · `forma_frete` (string 30, "Forma cadastrada (ex: PAC)"). Todos opcionais, slot data.

### Descontos/despesas, observações (tabelas "Descontos e Despesas", "Observações")

`valor_desconto`, `outras_despesas` (decimal "."), `obs` (string 100), `obs_internas` (string 100) — opcionais, slot data.

### Vendedor (tabela "Vendedor")

- `id_vendedor` (int, opcional): informable / blocking-key; ref externa nav `/api-v2/vendedores/pesquisar-vendedores` (aresta A5). Vendedor inexistente gera erro (nota 5).
- `nome_vendedor` (string 50, opcional): "**desconsiderado se id_vendedor informado**" — `documented` na própria tabela → constraint C2.

### Campos tributários (tabela "Campos Tributários")

`id_natureza_operacao`, `nome_natureza_operacao`, `nome_deposito` — opcionais, slot data/informable por nome; refs externas não detalhadas na fonte.

### Intermediador (tabela "Intermediador (Opcional)")

- `intermediador.nome` (string 60) e `intermediador.cnpj` (string 18): ocorrência **condicional — "obrigatório se presente"** → constraint C1.
- `intermediador.cnpjPagamento` (string 18, opcional). Se o intermediador precisa existir ou é criado → fonte não diz → lacuna L10.

### Pagamentos integrados (tabela "Pagamentos Integrados (Opcional)")

Lista opcional; dentro do elemento, todos **obrigatórios**: `tipo_pagamento` (int — "conforme tabela NFe", externa → lacuna L2), `valor` (decimal), `cnpj_intermediador` (string 14), `codigo_autorizacao` (string), `codigo_bandeira` (int — "Bandeira do cartão").

## Retorno

Proveniência: `documented` (tabela "Retorno" + ex. de retorno).

| Campo | Tipo | Ocorr. | Obs |
|---|---|---|---|
| retorno.status_processamento | int | obrigatório | "Conforme tabela 'Status de Processamento'" (tabela externa → lacuna L3). Valores observados nos exemplos: `3` = sucesso; `2` = erro de validação/processo; `1` = erro de autenticação — `inferred` dos 6 exemplos de retorno |
| retorno.status | string | obrigatório | enum: `OK` \| `Erro` — documented |
| retorno.codigo_erro / .erros[].erro | int/string | condicional | presentes quando status="Erro" |
| retorno.registros[].registro.sequencia | int | condicional | "Identificador sequencial de cada pedido" — design [0..n] sugere lote; request documenta um único `pedido` → lacuna L11 |
| retorno.registros[].registro.status / .codigo_erro / .erros[].erro | — | condicional | status por registro: `OK` \| `Erro` |
| **retorno.registros[].registro.id** | int | condicional | **produces: pedido.id** — "ID do pedido no Olist ERP" |
| **retorno.registros[].registro.numero** | int | condicional | **produces: pedido.numero** — "Número do pedido no Olist" |

## Erros (status → condição → ação corretiva)

| status_processamento / codigo_erro | Condição | Ação corretiva | Proveniência |
|---|---|---|---|
| 1 / 2 — "token invalido" | autenticação | corrigir/gerar token (página nav `/api-v2/gerar-token`) | `documented` (ex. "Erro - Autenticação") |
| 2 / 31 — "O campo cliente.nome é obrigatório", "O campo itens é obrigatório" | campo obrigatório ausente | enviar `cliente.nome` e `itens` (mínimo documentado) | `documented` (ex. "Erro - Validação") |
| 2 / 30 — "Cliente com código CLI999 não encontrado" | `cliente.codigo` sem registro | corrigir o código ou localizar o contato (nav `/api-v2/contatos/pesquisar-contatos` — sugestão `inferred`, naming) | condição `documented` (ex. "Erro - Cliente não encontrado") |
| 2 / 30 — "Produto PROD-001 sem estoque disponível" | item sem estoque | verificar estoque antes (nav `/api-v2/produtos/obter-estoque` — `inferred`, naming) | condição `documented` (ex. "Erro - Produto sem estoque") |
| 2 / 30 — "Pedido com número LOJA-2024-5678 já existe" | duplicidade de `numero_pedido_ecommerce` | não reenviar; o pedido já existe (consultar pelo número — nav `/api-v2/pedidos/pesquisar-pedidos`, `inferred`) | condição `documented` (ex. "Erro - Registro duplicado") |
| (sem código na fonte) | vendedor inexistente | validar `id_vendedor` antes (nav `/api-v2/vendedores/pesquisar-vendedores`, `inferred`) | condição `documented` (nota 5); código → lacuna L4 |

Nota: `codigo_erro=30` cobre ao menos 3 condições distintas (cliente, estoque, duplicidade) — a distinção é pela mensagem, não pelo código → lacuna L4.

## Constraints inter-parâmetro (taxonomia IDL)

- **C1 — AllOrNone / Requires:** se o objeto `intermediador` é enviado, `intermediador.nome` E `intermediador.cnpj` são obrigatórios — `documented` (tabela Intermediador: "condicional … obrigatório se presente"). Idem campos de `pagamento_integrado` (todos obrigatórios dentro do elemento — tabela Pagamentos Integrados).
- **C2 — relational (precedência):** `id_vendedor` anula `nome_vendedor` ("desconsiderado se id_vendedor informado") — `documented` (tabela Vendedor).
- **C3 — Requires (raiz):** `pedido` exige `cliente.nome` e `itens` — `documented` (tabelas + ex. "Erro - Validação", erro 31).
- **C4 — formato (relational de sintaxe):** decimais com "." (nota 1); datas dd/mm/aaaa (nota 2) — `documented`.

## Arestas do grafo (escopo: este endpoint; alvos existem na nav da própria fonte)

Toda aresta abaixo tem `confidence < 1` → permanece em lacuna até validação dinâmica (regra da spec; registrado em L12, uma vez).

| # | Tipo | De → Para | Campo | Conf. | Evidência |
|---|---|---|---|---|---|
| A1 | produces | pedido.incluir → `/api-v2/pedidos/obter-pedido` | pedido.id / pedido.numero | 0.7 | naming-heuristic: campos `id`/`numero` no Retorno + nav `/api-v2/pedidos/obter-pedido` |
| A2 | produces | pedido.incluir → `/api-v2/pedidos/alterar-pedido` | pedido.id | 0.7 | naming-heuristic: nav alterar-pedido |
| A3 | consumes | `/api-v2/produtos/pesquisar-produtos` → pedido.incluir | item.id_produto / item.codigo | 0.7 | naming-heuristic: sufixo `id_`/código + nav produtos; reforço doc-note (nota 3, busca por código) |
| A4 | consumes | `/api-v2/listas-precos/pesquisar-listas-precos` → pedido.incluir | id_lista_preco | 0.7 | naming-heuristic |
| A5 | consumes | `/api-v2/vendedores/pesquisar-vendedores` → pedido.incluir | id_vendedor | 0.7 | naming-heuristic + nota 5 (validação de vendedor) |
| A6 | consumes | `/api-v2/contatos/pesquisar-contatos` → pedido.incluir | cliente.codigo | 0.7 | naming-heuristic + nota 3 + ex. "Erro - Cliente não encontrado" |
| A7 | **writes** | pedido.incluir → cadastro do cliente (contatos) | dados do cliente | 0.5 | **doc-note**: nota 4 + default `atualizar_cliente=S` |
| A8 | **writes** | pedido.incluir → marcadores | marcador.descricao | 0.5 | **doc-note**: nota 6 + tabela Marcadores |
| A9 | default_source | cadastro do cliente → campos `cliente.*` | dados do contato | 0.5 | **doc-note**: nota 3 ("registros encontrados carregam dados adicionais do banco") |
| A10 | default_source | cadastro do produto → campos `item.*` | dados do produto | 0.5 | doc-note: nota 3 (leitura genérica de "campos de código") |

## Exemplos reais da fonte (refs, não reproduzidos)

- ex. "Parâmetro XML Simplificado" / "JSON Simplificado" — pedido mínimo com `numero_pedido_ecommerce`, `cliente`, 1 item, 1 parcela.
- ex. "Parâmetro XML Completo" / "JSON Completo" — inclui `endereco_entrega`, 2 itens, 2 marcadores por descrição, 3 parcelas, frete, vendedor, natureza/depósito.
- ex. "Chamada com XML" / "Chamada REST com JSON" — curl form-encoded com `--data-urlencode`.
- ex. de retorno: "Sucesso" (status_processamento 3, id 789456, numero 12345) + 5 exemplos de erro (citados na tabela Erros).

## Lacunas (a fonte não diz — registrado, nunca suposto)

- **L1** — Valores válidos de `situacao`: campo remete a "tabela de pedidos" (nav `/api-v2/tabelas/tabelas-pedido`), conteúdo fora da fonte. Só `aprovado` aparece, em exemplos.
- **L2** — Códigos válidos de `forma_pagamento` (pedido e parcela), `forma_envio` e `tipo_pagamento` (tabela NFe): tabelas externas (nav `/api-v2/tabelas/tabelas-formas-pagamento` etc.). Exemplos misturam código e descrição (`credito` vs `Cartão de Crédito`) — vocab instável na própria fonte.
- **L3** — Tabela completa "Status de Processamento": só 1, 2 e 3 observados nos exemplos.
- **L4** — Tabela completa de `codigo_erro` (nav `/api-v2/tabelas/codigos-erros`); código do erro de vendedor inexistente; semântica oficial do código 30 (multi-condição).
- **L5** — Idempotência geral do endpoint: só há evidência de proteção de duplicidade via `numero_pedido_ecommerce`; retry sem esse campo, ou com outros campos, não é descrito.
- **L6** — Efeito de enviar `id_ecommerce` sem `numero_pedido_ecommerce` (ou vice-versa): acoplamento não documentado nesta página.
- **L7** — Se item exige `id_produto`/`codigo` ou aceita item avulso apenas com `descricao`.
- **L8** — Se cliente inexistente é criado quando enviado **sem** `codigo` (fonte mostra erro para código não encontrado, mas não cobre inclusão de cliente novo; nota 4 fala em "atualização", que pressupõe existência).
- **L9** — Quais "dados adicionais" são carregados do banco quando um código encontra registro (nota 3 não enumera).
- **L10** — Se `intermediador` precisa existir previamente ou é criado.
- **L11** — Se o endpoint aceita lote (vários pedidos por chamada): retorno é `[0..n]` com "sequência … de cada pedido", mas o request documenta um único `pedido`.
- **L12** — Arestas A1–A10 (confidence < 1): pendentes de validação dinâmica, por regra da spec.
- **L13** — Rate limits e webhooks: páginas existem (nav `/api-v2/limites`, `/api-v2/webhooks/*`), conteúdo fora da fonte.
- **L14** — Papel de `cliente.cpf_cnpj` e `cliente.email` em busca/match: fonte não diz se são chaves de localização.
- **L15** — Divergência interna da fonte: tag `telefone` (ex. simplificado) vs campo `fone` (tabela e ex. completo).
- **L16** — Relação `parcela.dias` ↔ `parcela.data` (OnlyOne? complementares?): não documentada.
- **L17** — Deprecações da API v2: fonte não menciona.
- **L18** — Se a inclusão movimenta/reserva estoque ou lança contas a receber: o erro "sem estoque disponível" evidencia validação de estoque, e a nav lista `/api-v2/pedidos/lancar-estoque` e `/lancar-contas` como operações separadas, mas a página não diz o que a inclusão dispara por conta própria.

## QA (spec v3.1)

- **Checklist de lint (endpoint de escrita):** `risk` ✔ · `semantics` ✔ · `errors` ✔ · `constraints` ✔ — todos preenchidos ou com lacuna registrada.
- **Estabilidade 3×:** toda afirmação `inferred` deste artefato foi re-avaliada 3× sobre o mesmo input; o que oscilou virou lacuna, nunca voto majoritário — exemplos do que NÃO entrou: "cliente novo é criado" (oscilou → L8), "inclusão baixa estoque/lança contas" (oscilou → L18), "id_ecommerce exige numero_pedido_ecommerce" (não há nota nesta página → L6).
- **Auditoria adversarial:** pendente — exige segundo agente sem acesso a este raciocínio (spec v3.1, item 3). Executor único não pode auto-auditar.
- **Revisão amostral:** N/A — escopo de 1 endpoint; a fonte integral foi lida.
