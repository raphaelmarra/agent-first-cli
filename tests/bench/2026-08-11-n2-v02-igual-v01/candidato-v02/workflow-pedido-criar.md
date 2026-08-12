# Workflow N2 — tarefa "criar pedido" (Tiny v2)

> Desenho do workflow de negócio sobre os 16 modelos do Núcleo 1 (`tests/tiny/modelos/`), seguindo o roteiro da skill `projetar-workflow-agent-first` v0.2 (`tests/bench/2026-08-11-n2-v02-igual-v01/skill-v02.md`).
> Regra-mãe: todo passo cita o modelo de origem (`arquivo:seção`); o que os modelos não dizem vira **lacuna explícita** (prefixo L-WF-* para lacunas novas deste desenho; L-* referenciam LACUNAS.md).
> Consumidor final: LLM pequena (~0.8B) — o workflow carrega o estado; o erro carrega a correção (skill v02, Princípio-mãe).

---

## 1. Contrato da tarefa

### 1.1 Objetivo e gatilho

Entrada em linguagem natural: "cria um pedido pra Fabiana com 10 unidades do SKU X".
Saída: pedido criado e verificado no Tiny via `tiny.v2.pedidos.incluir` (incluir-pedido.md:Nó — `semantics.when_to_use`: "Criar pedido de venda novo"), com read-after-write via `tiny.v2.pedidos.obter` (obter-pedido.md:semantics — "confirmação pós-inclusão").

### 1.2 Slots da tarefa

Classificação: **informable** (resolve por busca), **requestable** (pergunta, só com prova de esgotamento — §1.3), **inferível** (`default_source` / cadastro / tabela de domínio). Nunca perguntar em aberto o que é inferível (skill v02 §1, item 1).

| slot | obrigatório no pivot? | classe | resolução (fonte no modelo) |
|---|---|---|---|
| `cliente` (nome) | sim — `cliente.nome` required (incluir-pedido.md:Campos request > Cliente) | informable | `contatos.pesquisa.php?pesquisa=` — busca parcial por nome/código (pesquisar-contatos.md:Parâmetros, `pesquisa` match-evidence) → match → `contato.obter.php` para cadastro completo (obter-contato.md:semantics) |
| `cliente.codigo` | não, mas é a blocking-key que carrega dados do banco (incluir-pedido.md:Cliente — nota "campos de código buscam registros existentes e carregam dados adicionais do banco") | informable | produzido por pesquisar-contatos (pesquisar-contatos.md:Campos response, `contato.codigo`) |
| `itens[].produto` | sim (item exige descricao/unidade/quantidade/valor_unitario — incluir-pedido.md:Itens) | informable | `produtos.pesquisa.php?pesquisa=` por SKU/nome parcial (pesquisar-produtos.md:Parâmetros) → `produto.obter.php` para validar (obter-produto.md:semantics — "tipoVariacao=P exige id da variação, não do pai") |
| `itens[].quantidade` | sim (incluir-pedido.md:Itens, required) | **requestable** | sem fonte — ver prova de esgotamento §1.3 |
| `itens[].valor_unitario` | sim (incluir-pedido.md:Itens, required) | inferível | `default_source` candidato documentado: `produtos.pesquisa.php?idListaPreco=` retorna `preco`/`preco_promocional` "calculados conforme lista informada" (pesquisar-produtos.md:default_source, provenance **inferred** → L-INC-4). Vai à prévia como sugestão com proveniência, nunca como fato |
| `itens[].unidade` | sim (incluir-pedido.md:Itens, required) | inferível | `produto.obter.php` → `unidade` (obter-produto.md:Campos response > Identificação/preço); aresta obter→incluir `unidade` (obter-produto.md:Arestas) |
| `itens[].descricao` | sim (incluir-pedido.md:Itens, required) | inferível | `produto.obter.php` → `nome` (obter-produto.md:Campos response) |
| `numero_pedido_ecommerce` | não | inferível (CLI) | chave de idempotência gerada pelo CLI: duplicata é rejeitada documentado (incluir-pedido.md:errors — cod 30 "Pedido com número ... já existe"); skill v02 §2 (idempotência emulada no CLI) |
| `forma_pagamento` | não | inferível (tabela + histórico) | vocab: `tabelas.formas.pagamento.php` (tabelas-formas-pagamento.md:semantics — "resolver o código aceito em pedido.incluir"); sugestão: último pedido do cliente via obter-pedido → `forma_pagamento` (obter-pedido.md:Campos response > Pagamento) |
| `situacao` | não | inferível (tabela) | vocab: `tabelas.pedido.php` (tabelas-pedido.md:Arestas — produces vocab `situacao` para incluir). Se omitida, não enviar (campo opcional — incluir-pedido.md:Dados Gerais) |
| `id_lista_preco` | não | inferível (cadastro) | `contato.id_lista_preco` do obter-contato (obter-contato.md:Campos response); fallback `listas.precos.pesquisa.php` (pesquisar-listas-precos.md:semantics) |
| `id_vendedor` | não | inferível (cadastro) | `contato.id_vendedor` do obter-contato (obter-contato.md:Campos response); fallback `vendedores.pesquisa.php` (pesquisar-vendedores.md:semantics — "Vendedores não existentes geram erro" em incluir-pedido) |
| `estoque_ok` (pré-checagem) | — | derivável | `produto.obter.estoque.php` por item (obter-estoque.md:semantics — "pré-checagem antes de incluir pedido", motivada pelo erro 30 "sem estoque disponível" de incluir-pedido.md:errors) |

### 1.3 Passada de autonomia (MECE) — prova de esgotamento por slot

Skill v02 §1 item 4: pergunta ao humano só é aceita com cada classe de fonte reprovada com motivo ancorado no modelo. Classes: (a) busca direta · (b) cadastro e relacionados · (c) histórico · (d) tabelas de domínio · (e) derivação.

**Slot `quantidade` — PERGUNTA ACEITA (único requestable do contrato):**
- (a) busca direta: não existe endpoint que retorne "quantidade desejada de um pedido futuro" — os 16 nós são cadastro/leitura de existentes (GRAFO.md:Nós). **Reprovada.**
- (b) cadastro: nem contato (48 campos — obter-contato.md:Campos response) nem produto (obter-produto.md:Campos response) contêm quantidade-de-pedido. **Reprovada.**
- (c) histórico: `pedidos.pesquisa.php?cliente=` + `pedido.obter.php` trazem quantidades de pedidos passados (pesquisar-pedidos.md:Parâmetros; obter-pedido.md:Campos response > Itens). Podem **sugerir** ("da última vez foram 10"), não **resolver** a intenção atual. **Reprovada como fonte; usada como sugestão na pergunta.**
- (d) tabelas de domínio: nenhuma tabela de quantidades (tabelas-pedido.md:Campos response — situações, formas, fretes, descontos). **Reprovada.**
- (e) derivação: quantidade não é calculável de nenhum campo coletado. **Reprovada.**
- Guidewords: *PART OF* — enumerei as 5 classes; *OTHER THAN* — o humano é a única fonte do dado intencional. ✅

**Slot `forma_pagamento` — PERGUNTA RECUSADA (inferir + sugerir):**
- (d) tabelas: vocab vem de `tabelas.formas.pagamento.php` (tabelas-formas-pagamento.md:semantics) — mas **schema do retorno indocumentado** (L-TFP-1) e relação códigos×exemplos não confirmada (L-TFP-3) → o código vai à prévia como sugestão marcada, nunca silencioso.
- (c) histórico: último pedido do cliente retorna `forma_pagamento` (obter-pedido.md:Campos response > Pagamento) → sugestão com proveniência.
- (a)(b)(e): sem endpoint de "preferência de pagamento do contato" (obter-contato.md:Campos response — 48 campos sem pagamento). **Decisão: sugerir na prévia com proveniência; humano confirma no gate único. Não vira pergunta isolada.**

**Slot `valor_unitario` — PERGUNTA RECUSADA:**
- (b) cadastro/relacionados: `produtos.pesquisa.php?idListaPreco=<lista do cliente>` retorna preço recalculado (pesquisar-produtos.md:default_source) — candidato forte, provenance **inferred** (L-INC-4: a doc não afirma que incluir-pedido aplica a lista). **Decisão: preencher com `preco` (ou `preco_promocional` se ≠ 0 — ver decisão de bancada D-3) e declarar na prévia com proveniência "sugerido da lista X".**

**Slot `situacao` — PERGUNTA RECUSADA:** campo opcional (incluir-pedido.md:Dados Gerais); vocab existe em tabelas-pedido (d) mas o retorno é indocumentado (L-TPD-1) e há divergência de vocab entre páginas (L-TPD-3, L-PSP-6). **Decisão: omitir — deixar o default do ERP; registrar que o default não é documentado (L-WF-1).**

**Slot `id_vendedor` / `id_lista_preco` — PERGUNTA RECUSADA:** (b) cadastro do contato resolve (obter-contato.md:Campos response — `id_vendedor`, `id_lista_preco`); (a) fallback por pesquisar-vendedores/listas-precos. **Decisão: herdar do cadastro; declarar na prévia.**

**Slot `endereço/dados fiscais do cliente` — PERGUNTA RECUSADA:** (b) `cliente.codigo` no payload faz o ERP carregar os dados do banco (incluir-pedido.md:side_effects — "registros encontrados carregam dados adicionais do banco"). Enviar só `nome` + `codigo` (+ `cpf_cnpj` se conhecido — mas seu papel de busca é lacuna L-INC-2, então não contar com ele como chave).

### 1.4 Passos classificados (Helland × OWASP AISVS)

Risco por **chamada-com-payload**, não por endpoint (skill v02 §1 item 2).

| # | chamada | classe de risco | compensação | classificação |
|---|---|---|---|---|
| 1 | `contatos.pesquisa.php` | read-only, retriable | — | risk read, idempotent (pesquisar-contatos.md:Metadados) |
| 2 | `contato.obter.php` | read-only, retriable | — | idem (obter-contato.md:Metadados) |
| 3 | `produtos.pesquisa.php` | read-only, retriable | — | idem (pesquisar-produtos.md:Metadados) |
| 4 | `produto.obter.php` | read-only, retriable | — | idem (obter-produto.md:Metadados) |
| 5 | `produto.obter.estoque.php` (por item) | read-only, retriable | — | idem (obter-estoque.md:Metadados) |
| 6 | `tabelas.formas.pagamento.php` / `tabelas.pedido.php` / `listas.precos.pesquisa.php` / `vendedores.pesquisa.php` | read-only, retriable | — | idem (metadados dos 4 modelos) |
| 7 | `contato.incluir.php` (**só se** passo 1 = vazio-significativo) | write, **pivot** | sem endpoint de delete no escopo; `contatos.alterar` é stub externo sem comportamento evidenciado (GRAFO.md:Stubs externos) | risk write, idempotent unknown (incluir-contato.md:Metadados → L-INC-C-3) |
| 8 | `pedido.incluir.php` | write, **pivot** | sem compensação modelada; side effects: atualiza cliente por padrão e cria marcador (incluir-pedido.md:semantics.side_effects) → **neutralizar por padrão**: `cliente.atualizar_cliente="N"` (enum [S,N], default "S" — incluir-pedido.md:Cliente); **não enviar `marcadores[]`** (criação automática documentada — incluir-pedido.md:Marcadores) | risk write, idempotent unknown (L-INC-5); dedupe parcial via `numero_pedido_ecommerce` (incluir-pedido.md:errors) |
| 9 | `pedido.obter.php` (read-after-write) | read-only, retriable | — | verificação (obter-pedido.md:semantics) |
| 10 | `pedido.lancar.estoque.php` (extensão opcional) | write, **pivot próprio** | `estornar-estoque` é stub sem comportamento evidenciado (GRAFO.md:Stubs) | risk write, idempotent unknown **crítico** (lancar-estoque.md:Metadados → L-LES-3); erros indocumentados (L-LES-2) |
| 11 | `pedido.lancar.contas.php` (extensão opcional) | write, **pivot próprio** | `estornar-contas` é stub (GRAFO.md:Stubs) | risk write, idempotent unknown **crítico** (lancar-contas.md:Metadados → L-LCO-4); erros indocumentados (L-LCO-2) |

Ordem dos lançamentos quando solicitados: estoque → contas, conforme `lancar-estoque.md:semantics.when_to_use` ("fluxo 'criar pedido' → lançar estoque → lançar contas") e `lancar-contas.md:semantics` (consome `pedido.parcelas` — só faz sentido com parcelas no pedido).

**Gate humano: somente antes do primeiro pivot** (skill v02, Regras inegociáveis — "Gate humano só antes do pivot"). Passos 1–6 e 9 nunca têm gate. Os pivots 10–11 têm gate próprio cada um (são outra fase do negócio; a prévia do passo 7/8 já expirou — ver §5).

### 1.5 Schema enxuto do payload do pivot

≤10–30 campos, ≤2 níveis, enums curtos (skill v02 §1 item 3). Payload mínimo de `pedido.incluir.php`:

```json
{
  "data_pedido": "omito (opcional — incluir-pedido.md:Dados Gerais)",
  "numero_pedido_ecommerce": "WF-<uuid curto>  ← chave de idempotência do CLI",
  "cliente": { "nome": "…", "codigo": "…", "atualizar_cliente": "N" },
  "id_lista_preco": 0,
  "id_vendedor": 0,
  "itens": [
    { "item": { "id_produto": 0, "codigo": "…", "descricao": "…", "unidade": "…",
                "quantidade": 0, "valor_unitario": 0 } }
  ],
  "forma_pagamento": "…",
  "parcelas": [ { "parcela": { "dias": 0, "valor": 0 } } ]
}
```

11 campos de negócio + envelope (`token`, `formato=json`, `pedido` — incluir-pedido.md:Parâmetros de envelope). Constraints respeitadas: `itens[]` obrigatório com os 4 campos required (incluir-pedido.md:constraints, Requires); `nome_vendedor` omitido quando `id_vendedor` presente (constraint relational idem); blocos `intermediador`/`pagamentos_integrados` omitidos (Requires condicional idem).

---

## 2. Máquina de estados

Cinco estados + um (skill v02 §2), persistidos a cada transição (enum + `avancar`; o journal sem engine):

```
coletando → resolvendo → aguardando_hitl → executando → verificado
                ↑________(rejeição HITL: corrigir slot / trocar candidato)
     qualquer ──timeout/falha de rede após envio de escrita──▶ incerto
```

- **coletando**: parse do pedido NL → slots preenchidos/pendentes. Estado resumido por turno: o que falta + comandos possíveis; nunca o histórico inteiro (skill v02, Regras inegociáveis).
- **resolvendo**: passos 1–6 da tabela §1.4 (todos read-only — retry cego seguro em falha de rede, canal protocolo §4.2).
- **aguardando_hitl**: prévia única emitida (§5); o workflow congela até decisão.
- **executando**: pivot(s) 7/8.
- **verificado**: read-after-write (passo 9) confirma `pedido.id`, itens e totais (obter-pedido.md:Campos response — `total_pedidos`, `total_pedido`).
- **incerto**: timeout/falha **após envio** de escrita. Saída: **busca de conteúdo antes de reenviar**, nunca retry cego de escrita (skill v02 §2):
  - Após `pedido.incluir.php`: `pedidos.pesquisa.php?numeroEcommerce=<chave CLI>` (pesquisar-pedidos.md:Parâmetros — `numeroEcommerce` blocking-key). Achou → adota o `pedido.id` e segue para verificado; não achou (outcome vazio — **formato de erro da pesquisa indocumentado, L-PSP-4** → tratar zero-resultados como "provavelmente não gravou", decisão D-4) → reenvia com a **mesma** chave: se a gravação original tiver ocorrido, a duplicata é rejeitada documentado (incluir-pedido.md:errors — cod 30 "já existe", ação "obter o pedido existente em vez de re-incluir").
  - Após `contato.incluir.php`: `contatos.pesquisa.php?pesquisa=<nome>&cpf_cnpj=<doc>` (pesquisar-contatos.md:Parâmetros); zero resultados é erro 20 documentado (pesquisar-contatos.md:errors) = "não gravou".
  - Após `lancar-estoque`/`lancar-contas`: **não há busca de conteúdo modelada** — estoque via `produto.obter.estoque.php` (saldo baixou? — obter-estoque.md:Arestas, writes estoque.saldo); contas só via stub externo `contas-receber.pesquisar` (lancar-contas.md:Arestas — comportamento não evidenciado). Reenvio cego arrisca dupla baixa/duplo título (L-LES-3, L-LCO-4) → **`incerto` nesses dois escala direto para HITL** (decisão D-5).

---

## 3. Entity resolution (match)

Três bandas (skill v02 §3): **auto-aceita | revisão humana | rejeita**. Thresholds calibrados por amostra com Platt scaling, piso ~30 rótulos `[bancada]` — sem número mágico no desenho.

**Aplicada em dois pontos:** cliente (passo 1) e produto (passo 3).

- **Evidências de match (do modelo):**
  - Cliente: `pesquisa` casa nome/código parcial (match-evidence — pesquisar-contatos.md:Parâmetros); `cpf_cnpj` é blocking-key (idem); desempate por `situacao` (enum [Ativo, Excluido] — idem; **nunca** auto-aceitar "Excluido").
  - Produto: `pesquisa` casa nome/código parcial (pesquisar-produtos.md:Parâmetros); **sem filtro de código exato → risco de falso match documentado (L-PSPR-3)** → SKU informado pelo usuário exige igualdade exata de `codigo` no pós-filtro do CLI, não confiança na busca (decisão D-1); `gtin` é blocking-key alternativa (pesquisar-produtos.md:Parâmetros).
- **Ambiguidade é eixo independente do score** (skill v02 §3): gap top1−top2 pequeno força revisão mesmo com top1 alto — o caso "duas Fabianas". Em revisão: payload de 200–400 tokens com candidato + evidências concordantes/discordantes (nome, cpf_cnpj, cidade/uf do response — pesquisar-contatos.md:Campos response) + alternativos.
- **3 disposições de rejeição previstas** (skill v02 §3): rejeitar tudo (→ volta a `coletando` pedindo outra chave) | corrigir slot (→ nova busca com chave corrigida) | trocar candidato (→ adota alternativo da lista).
- **Banda rejeita**: nenhum candidato → outcome `vazio-significativo` (cod 20 documentado em contatos e produtos — pesquisar-contatos.md:errors, pesquisar-produtos.md:errors) → ramo de cadastro novo (cliente) ou pergunta com prova de esgotamento (produto: **não há incluir-produto no escopo** — GRAFO.md:Nós; se o produto não existe, a tarefa **para com lacuna operacional L-WF-2**: não é possível criar o item).

**Ramo cliente inexistente (pivot 7):** criação via `contato.incluir.php` com mínimo documentado: `sequencia` (1), `nome`, `situacao="A"` — os 3 required (incluir-contato.md:constraints Requires; vocab de situacao na escrita [A,I,S] — incluir-contato.md:Campos). `tipos_contato[].tipo="Cliente"` é string livre sem tabela (L-INC-C-2) → vai à prévia marcado. Dados faltantes do cadastro novo (endereço, CPF) são **requestable secundário** com prova de esgotamento trivial: contato não existe, logo não há cadastro/histórico a consultar (classes a–e reprovadas por inexistência do registro).

---

## 4. JSON de saída (interface com o agente)

### 4.1 Sucesso

```json
{
  "outcome": "ok",
  "pedido": { "id": 123, "numero": 456 },
  "warnings": [
    { "codigo": "pedido.VALOR_UNITARIO_INFERIDO", "ref": "L-INC-4",
      "detalhe": "valor_unitario sugerido de produtos.pesquisa?idListaPreco=3; aplicação pelo ERP não é documentada" },
    { "codigo": "pedido.FORMA_PAGAMENTO_SCHEMA_ABERTO", "ref": "L-TFP-1/L-TFP-3",
      "detalhe": "código de forma_pagamento de tabela com retorno indocumentado" }
  ],
  "next_steps": [
    { "comando": "lancar-estoque", "args": { "id": 123 }, "exige_hitl": true,
      "caveat": "idempotência desconhecida (L-LES-3); erros indocumentados (L-LES-2)" },
    { "comando": "lancar-contas", "args": { "id": 123 }, "exige_hitl": true,
      "caveat": "requer parcelas (lancar-contas.md:constraints); dupla geração desconhecida (L-LCO-4)" },
    { "comando": "obter-pedido", "args": { "id": 123 }, "exige_hitl": false }
  ]
}
```

`warnings[]` estruturados com referência à constraint/lacuna do N1; `next_steps[]` derivados do grafo (arestas produces de incluir → obter/alterar/lancar-estoque/lancar-contas — incluir-pedido.md:Arestas, confidence 0.85 schema-match). Ambos são gaps de mercado (skill v02 §4).

### 4.2 Erro em 2 canais (modelo MCP — skill v02 §4)

**Canal protocolo** (nada aconteceu: timeout, 5xx, DNS): retry cego seguro **apenas para read-only**; exit code; sem payload de negócio. Escritas em protocolo → estado `incerto` (§2).

**Canal negócio** (`retorno.status="Erro"` — parser de 2 camadas: envelope **e** `registros[].registro.status`, porque erro por registro sob status global OK é documentado em incluir-contato.md:side_effects e o retorno de incluir-pedido é por registro — incluir-pedido.md:Campos response):

```json
{
  "outcome": "erro",
  "codigo": "pedido.CLIENTE_NAO_ENCONTRADO",
  "campo": "cliente.codigo",
  "esperado": "código de contato existente",
  "recebido": "CLI999",
  "sugestao": "re-resolver via contatos.pesquisa.php ou cadastrar via contato.incluir.php",
  "retentar_com": {
    "aplicabilidade": "machine_applicable",
    "patch": { "executar": ["contatos.pesquisa.php?pesquisa=<nome>"] }
  }
}
```

- `codigo` estável, namespaced `dominio.MOTIVO`, só-aditivo, mensagem opaca (skill v02 §4 — Stripe/AIP-193).
- **Código polissêmico se resolve por (endpoint, código, padrão de mensagem)** (skill v02 §4): cod 30 de incluir-pedido tem 3 condições documentadas — cliente não encontrado / produto sem estoque / pedido duplicado (incluir-pedido.md:errors) → o CLI mapeia pelo padrão da mensagem ("Cliente ... não encontrado" → `pedido.CLIENTE_NAO_ENCONTRADO`; "sem estoque disponível" → `pedido.ESTOQUE_INSUFICIENTE` com `retentar_com` = obter-estoque + ajuste de quantidade, `aplicabilidade: needs_confirmation`; "já existe" → `pedido.DUPLICADO`, **nunca retentar com o mesmo número** — ação documentada idem).
- cod 31 (campo obrigatório — incluir-pedido.md:errors): `retentar_com.aplicabilidade: machine_applicable` quando o campo é inferível (ex.: `unidade` faltante → patch de obter-produto); `needs_confirmation` quando requestable (`quantidade`).
- cod 2 (token inválido — todos os modelos:errors): canal negócio mas **não retentável** → corrige credencial, HITL.
- **Retries: o modelo retenta 2–3× com correção; esgotou → HITL. Quem decide retry é o CLI por tabela, nunca o modelo** (skill v02 §4).
- **Outcomes de busca são 3**: `ok` | `vazio-significativo` (cod 20 documentado em contatos/produtos; **desconhecido** em vendedores L-PVE-5, listas L-PLP-3, pedidos L-PSP-4 → tratar como vazio-significativo presumido e registrar L-WF-3) | `erro`.

---

## 5. Confirmação única antes do pivot

Gate único consolidando tudo em 200–400 tokens (skill v02 §5 — terraform plan→apply). Cobre **todos** os pivots pendentes do plano (7 e/ou 8) de uma vez — o humano aprova o plano, não cada chamada. Exemplo:

```
PRÉVIA — criar pedido (plano completo)
Cliente: Fabiana Souza (cod F0001, CPF ***.123, São Paulo/SP)
  match: nome exato + cidade concordante; 1 alternativo descartado (Fabiana Lima, CPF divergente)
  cadastro: existente (id 77812) — NÃO será atualizado (atualizar_cliente=N)
Itens:
  1) SKU X — "Produto X" — 10 UN × R$ 42,90 = R$ 429,00
     preço: sugerido da lista "Varejo" do cliente [L-INC-4 — inferido]
     estoque: saldo 35 (obter-estoque) ✓
Vendedor: id 9 (herdado do cadastro) · Lista: id 3 (herdada)
Pagamento: "01-dinheiro" [sugerido do último pedido #456; tabela com schema aberto — L-TFP-1]
Chave idempotência: WF-7f3a2c
Side effects neutralizados: atualização de cliente OFF; sem marcadores novos
Lacunas assumidas: situacao omitida (default do ERP indocumentado — L-WF-1)
Comandos: [confirmar] [corrigir <slot>] [trocar-cliente] [cancelar]
```

- Plano aprovado = aprovação; **contexto mudou → prévia expira** (skill v02 §5): qualquer retry que altere slot (ex.: troca de candidato, cod 31 exigindo campo novo) invalida e re-emite a prévia.
- Side effects se neutralizam por padrão e se declaram (skill v02, Erros comuns): `atualizar_cliente="N"` e ausência de `marcadores[]` aparecem explicitamente.

---

## 6. Fluxo nominal (sequência executável)

Entrada: "cria um pedido pra Fabiana com 10 unidades do SKU X".

1. **coletando** — parse: `cliente_nome="Fabiana"`, `item={codigo:"X", quantidade:10}`. Quantidade veio na frase → requestable já preenchido; ausente, pergunta única com sugestão do histórico (§1.3).
2. **resolvendo / cliente** — `contatos.pesquisa.php?pesquisa=Fabiana` (pesquisar-contatos.md:semantics — "passo de entity resolution antes de criar pedido"). ER §3: auto-aceita | revisão | rejeita→ramo cadastro (pivot 7 no plano). Depois `contato.obter.php?id=` para defaults (`id_lista_preco`, `id_vendedor`, endereço — obter-contato.md:semantics "pré-preencher payload de pedido").
3. **resolvendo / item** — `produtos.pesquisa.php?pesquisa=X&idListaPreco=<lista do cliente>` (pesquisar-produtos.md:semantics — "obter preço já calculado numa lista"). Pós-filtro exato por `codigo` (L-PSPR-3 → D-1). `produto.obter.php?id=` valida `tipoVariacao` (P exige variação — obter-produto.md:semantics; se P e usuário não especificou, revisão com as variações do response `variacoes[]`), `unidade`, `situacao` (A — obter-produto.md:Campos response).
4. **resolvendo / estoque** — `produto.obter.estoque.php?id=` por item (obter-estoque.md:semantics — pré-checagem do erro 30 de incluir). Saldo < quantidade → **needs_confirmation** (reduzir quantidade? trocar item?), nunca decisão silenciosa.
5. **resolvendo / vocabs** — `tabelas.formas.pagamento.php` (forma_pagamento — tabelas-formas-pagamento.md:semantics) + histórico do cliente (`pedidos.pesquisa.php?cliente=` → `pedido.obter.php` do mais recente → `forma_pagamento`, obter-pedido.md:Campos response > Pagamento) como sugestão. `situacao`: omitir (L-WF-1). `tabelas.pedido.php` só se o usuário pedir situação específica (tabelas-pedido.md:semantics).
6. **aguardando_hitl** — prévia única §5. Gate somente aqui (pivots à frente; tudo atrás era reversível).
7. **executando** — se plano inclui cadastro novo: `contato.incluir.php` (mínimo documentado §3), parser 2 camadas, `registro.id` → aresta produces (incluir-contato.md:Arestas 0.85). Então `pedido.incluir.php` com payload §1.5. Parser 2 camadas; cod 30 polissêmico → tabela de mapeamento §4.2.
8. **verificado** — `pedido.obter.php?id=<registro.id>` (aresta produces 0.85 — incluir-pedido.md:Arestas): conferir itens, `total_pedido`, cliente. Divergência → warning, não silêncio. Emite JSON §4.1.
9. **extensões opcionais** (novo turno, nova prévia cada): `pedido.lancar.estoque.php?id=` depois `pedido.lancar.contas.php?id=` (ordem de lancar-estoque.md:semantics). Antes de contas: confirmar parcelas via obter-pedido (ação documentada em lancar-contas.md:errors). `incerto` aqui → HITL direto (D-5).

**Falhas de rede:** leituras → retry cego (canal protocolo); escritas → `incerto` + busca de conteúdo (§2); esgotamento de retry de negócio (2–3×) → HITL (§4.2).

---

## 7. Lacunas registradas neste desenho

Novas (deste workflow):
- **L-WF-1** — default de `situacao` quando omitida na inclusão não é documentado (incluir-pedido.md:Dados Gerais lista como opcional, sem default; vocab divergente entre páginas — L-TPD-3, L-PSP-6).
- **L-WF-2** — produto inexistente é beco sem saída: não há `incluir-produto` entre os 16 modelados nem stub na nav do GRAFO (GRAFO.md:Nós/Stubs). Tarefa para com orientação de cadastro manual.
- **L-WF-3** — outcome de zero resultados presumido como erro 20 em pesquisar-pedidos/vendedores/listas (padrão documentado só em contatos/produtos — L-PSP-4, L-PVE-5, L-PLP-3, L-CON-5).
- **L-WF-4** — sem endpoint de depósitos: se o usuário pedir baixa em depósito específico, `id_deposito` não é resolvível (L-LES-1/L-OBE-1) → lançar-estoque só com default "principal" (lancar-estoque.md:Parâmetros).

Herdadas e operativas no fluxo: L-INC-1/2/4/5 (chaves ecommerce, cpf como busca, default de valor_unitario, idempotência), L-INC-C-1/3 (dedupe de contato), L-LES-2/3, L-LCO-2/3/4, L-TFP-1/3, L-TPD-1/3, L-CON-4 (situacao de contato), L-OBE-2 (saldo real-time?), L-GLOBAL-1/3 (códigos de erro completos, rate limits — ausência de rate limit documentado vira retry conservador por tabela do CLI, D-6), L-VAL-1/2 (todas as arestas e idempotências aguardam validação dinâmica).

## 8. Decisões de bancada (sem evidência direta nos modelos)

- **D-1** — Pós-filtro de igualdade exata de `codigo` no CLI para SKU (a doc só garante busca parcial, L-PSPR-3; o modelo registra o risco mas não prescreve a mitigação).
- **D-2** — Gate único cobrindo dois pivots (incluir-contato + incluir-pedido) numa só prévia. A skill manda gate antes do pivot e prévia consolidada; a junção dos dois pivots num plano é decisão de desenho.
- **D-3** — Preferir `preco_promocional` quando ≠ 0, senão `preco` (pesquisar-produtos retorna ambos obrigatórios; semântica de qual aplicar não é documentada — compõe L-INC-4/L-PSPR-2).
- **D-4** — Tratar zero-resultados de `pesquisar-pedidos` como "não gravou" na saída de `incerto` (formato de erro indocumentado — L-PSP-4; presumido pelo padrão, registrado em L-WF-3).
- **D-5** — `incerto` em lancar-estoque/lancar-contas escala para HITL em vez de busca de conteúdo automatizada (verificação de "já lançou?" não é modelada para contas; para estoque é indireta via saldo).
- **D-6** — Tabela de retry do CLI com backoff conservador (rate limits indocumentados — L-GLOBAL-3; skill manda retry por tabela, os parâmetros são de bancada).
- **D-7** — Formato da chave de idempotência `WF-<uuid>` e seu preenchimento em `numero_pedido_ecommerce` (o campo e a rejeição de duplicata são documentados; o uso como chave CLI vem da skill §2; o formato é livre — string(50), incluir-pedido.md:Dados Gerais).

## 9. Demais saídas do N2 (skill v02 §6)

- **Export Arazzo 1.1**: o fluxo §6 mapeia 1:1 (cada passo read-only com retry nativo; branches por outcome de 3 estados; extensões `x-n2-pivot` nos passos 7/8/10/11, `x-n2-hitl` no gate §5, `x-n2-er-band` nos matches §3, `x-n2-compensation: none` nos pivots). Export executável fica fora deste artefato (desenho, não build).
- **Log de trajetória JSONL**: ligado desde o primeiro run — turnos user/assistant/tool separados, flag `train`, `outcome` verificável pelo read-after-write do passo 8. PII local; dataset derivado anonimizado (skill v02 §6).
- **Introspecção gerada**: comando `schema` (funciona sem auth/rede) + SKILL.md da tarefa derivados deste contrato; llms.txt não gerar (skill v02 §6).
