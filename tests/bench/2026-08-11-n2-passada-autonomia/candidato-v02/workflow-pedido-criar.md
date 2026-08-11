# Workflow N2 — tarefa de negócio "criar pedido" (Tiny v2)

> Candidato v02 — passada de autonomia. Desenhado exclusivamente a partir de `skills/projetar-workflow-agent-first/SKILL.md` (v0.2), `tests/tiny/GRAFO.md`, `tests/tiny/LACUNAS.md` e os 16 modelos em `tests/tiny/modelos/`.
> Toda afirmação operacional cita `arquivo:seção`. O que nenhum modelo afirma está em §10 (lacunas do desenho) ou marcado **[DECISÃO—sem evidência nos modelos]**.
> Nota de escopo: a SKILL cita como base normativa `metodologia/pesquisas/2026-08-11-nucleo2/`, diretório fora do material desta bancada — as regras foram aplicadas como enunciadas na própria SKILL (`SKILL.md:Regras inegociáveis` e `SKILL.md:Roteiro`), sem variação. Regras marcadas `[bancada]` na SKILL foram aplicadas como estão.

Entrada canônica: *"cria um pedido pra Fabiana com 10 unidades do SKU X"*.

---

## 1. Contrato da tarefa

### 1.1 Slots

| slot | origem na fala | tipo de resolução | fonte primária (citação) |
|---|---|---|---|
| `cliente` | "Fabiana" | busca + match (informable) | `pesquisar-contatos.md:Parâmetros (request)` — `pesquisa` obrigatório, "Nome ou código **(ou parte)** do contato" |
| `item.produto` | "SKU X" | busca + match (informable) | `pesquisar-produtos.md:Parâmetros (request)` — `pesquisa` obrigatório, "Nome ou código **(ou parte)**" |
| `item.quantidade` | "10" | dado direto | `incluir-pedido.md:Itens` — `item.quantidade` **obrigatório** |
| `item.unidade` | — | infere do cadastro do produto | `GRAFO.md:Arestas 0.7` — `produtos.obter → pedidos.incluir produces produto.id / codigo / unidade / preco` |
| `item.descricao` | — | infere do cadastro do produto | `incluir-pedido.md:Itens` — obrigatório; nome vem de `pesquisar-produtos.md:Campos (response)` (`nome`, obrigatório no retorno) |
| `item.valor_unitario` | — | infere com proveniência (default_source candidato) | `pesquisar-produtos.md:default_source` — `preco`/`preco_promocional` com `idListaPreco`, provenance **inferred**; `LACUNAS.md:L-INC-4` |
| `id_lista_preco` | — | infere do cadastro do cliente | `pesquisar-contatos.md:Campos (response)` — `contato.id_lista_preco`; aresta `GRAFO.md` 0.7 `contatos.obter → listas-precos.pesquisar` |
| `id_vendedor` | — | infere do cadastro do cliente | `obter-contato.md:Campos (response)` — `id_vendedor`; `incluir-pedido.md:Transporte…Vendedor` — "Vendedores não existentes geram erro" |
| `forma_pagamento` | — | infere do histórico ou omite (opcional) | `incluir-pedido.md:Pagamento / Parcelas` — não obrigatório, "Código conforme tabela de formas"; vocab em `tabelas-formas-pagamento.md` |
| `numero_pedido_ecommerce` | — | chave de idempotência gerada pelo CLI | `SKILL.md:§2` (idempotência emulada) + `incluir-pedido.md:errors` — "pedido duplicado (numero_pedido_ecommerce já existe)" |
| `situacao`, `data_pedido`, frete, parcelas, marcadores | — | omite (todos opcionais) | `incluir-pedido.md:Dados Gerais` — todos `required: não`; vocab de `situacao` externo e divergente (`LACUNAS.md:L-TPD-3`) |

Nenhum slot requestable foi aceito sem passada de autonomia (§1.4).

### 1.2 Passos classificados (Helland × OWASP AISVS — `SKILL.md:§1 item 2`)

| # | chamada | classificação | evidência de risco |
|---|---|---|---|
| 1 | `contatos.pesquisa` | read-only / retriable | `pesquisar-contatos.md:risk: read`, `idempotent: true` |
| 2 | `contato.obter` | read-only / retriable | `obter-contato.md:risk: read` |
| 3 | `produtos.pesquisa` | read-only / retriable | `pesquisar-produtos.md:risk: read` |
| 4 | `produto.obter` | read-only / retriable | `obter-produto.md:risk: read` |
| 5 | `produto.obter.estoque` | read-only / retriable | `obter-estoque.md:risk: read`; pré-checagem do erro 30 documentado em `incluir-pedido.md:errors` |
| 6 | `pedidos.pesquisa` (histórico do cliente) | read-only / retriable | `pesquisar-pedidos.md:risk: read`; constraint: ≥1 parâmetro (`pesquisar-pedidos.md:constraints`) |
| 7 | `tabelas.formas.pagamento` (sob demanda) | read-only / retriable | `tabelas-formas-pagamento.md:risk: read` |
| 8 | `contato.incluir` (só se cliente inexistente) | write / compensação não modelada | `incluir-contato.md:risk: write`, `idempotent: unknown` (L-INC-C-3); stub `contatos.alterar` existe mas não há delete modelado (`GRAFO.md:Stubs externos`) |
| 9 | **`pedido.incluir`** | **write / PIVOT** | `incluir-pedido.md:risk: write`, `idempotent: unknown` (L-INC-5); side effects documentados em `semantics.side_effects` |

Side effects do pivot neutralizados por padrão (`SKILL.md:§1 item 2`):
- `cliente.atualizar_cliente="N"` — default da API é "S" e "por padrão, os dados do cliente são atualizados" (`incluir-pedido.md:Cliente` + `semantics.side_effects`).
- `marcadores[]` omitido — "Marcadores não encontrados são criados automaticamente" (`incluir-pedido.md:Marcadores`).
- Ambos declarados na prévia (§5).

Risco é por chamada-com-payload: o passo 9 com `atualizar_cliente="N"` e sem marcadores é o pivot mínimo; os passos 1–7 são todos reversíveis/retriable e **não** recebem gate (`SKILL.md:Regras inegociáveis` — "Gate em passo reversível é ruído").

### 1.3 Schema enxuto do payload do pivot

Derivado de `incluir-pedido.md:Campos (request)` — só o necessário: 11 campos, 2 níveis de aninhamento, enums curtos (dentro do teto de `SKILL.md:§1 item 3`):

```json
{
  "numero_pedido_ecommerce": "<chave CLI>",
  "id_lista_preco": 0,
  "id_vendedor": 0,
  "forma_pagamento": "<codigo|omitido>",
  "cliente": { "codigo": "<codigo>", "nome": "<nome>", "atualizar_cliente": "N" },
  "itens": [ { "item": { "id_produto": 0, "codigo": "<sku>", "descricao": "<nome>",
                          "unidade": "<UN>", "quantidade": 10, "valor_unitario": 0.0 } } ]
}
```

Obrigatórios cobertos: `cliente.nome`, `item.descricao`, `item.unidade`, `item.quantidade`, `item.valor_unitario`, `itens[]` (`incluir-pedido.md:constraints` — Requires).

### 1.4 Passada de autonomia (obrigatória — `SKILL.md:§1 item 4`)

MECE: (a) busca direta · (b) cadastro e relacionados · (c) histórico · (d) tabelas de domínio · (e) derivação. Pergunta ao humano só com prova de esgotamento.

**Slot `cliente` (quando a pesquisa por "Fabiana" retorna erro 20 — zero resultados):**
- (a) `contatos.pesquisa?pesquisa=Fabiana` — existe, alcançável pela string da fala; zero resultados é erro 20 documentado (`pesquisar-contatos.md:errors`). **Esgotado após afrouxar filtro** (ação documentada: "afrouxar filtro (busca parcial já é default)").
- (b) n/a — não há cadastro resolvido ainda.
- (c) `pedidos.pesquisa?cliente=Fabiana` — existe; `cliente` é "Nome ou código do cliente (busca parcial)" (`pesquisar-pedidos.md:Parâmetros`); retorna pedidos anteriores com `nome` do cliente. Alcançável. **Mas** o retorno não traz `contato.codigo`/`id` — só `nome` (`pesquisar-pedidos.md:Campos (response)`); para obter o código seria preciso `pedido.obter` por id (aresta 0.85 `GRAFO.md`) e ler `cliente.codigo` (`obter-pedido.md:Campos (response)`). Viável como corroboração de match, não como fonte primária.
- (d) n/a — não há tabela de clientes.
- (e) n/a.
- **Conclusão:** esgotamento provado ⇒ disposição humana necessária, **mas não como pergunta aberta**: vai à prévia como proposta "cadastrar novo contato 'Fabiana' (`contato.incluir`) e seguir" — o humano aprova/corrige/rejeita na confirmação única (§5). Justificativa do slot mínimo do novo contato: `sequencia`, `nome`, `situacao` são os únicos obrigatórios (`incluir-contato.md:constraints`).

**Slot `item.valor_unitario`:**
- (a) `produtos.pesquisa` retorna `preco`/`preco_promocional` obrigatórios (`pesquisar-produtos.md:Campos (response)`) — default_source **inferred** registrado no próprio modelo (`pesquisar-produtos.md:default_source`).
- (b) `contato.id_lista_preco` → repassar como `idListaPreco` na pesquisa de produtos: "preços calculados conforme lista informada" (`pesquisar-produtos.md:Parâmetros`).
- (c) `pedidos.pesquisa?cpf_cnpj=<do cliente>` → `pedido.obter` → `item.valor_unitario` do pedido anterior (`obter-pedido.md:Campos (response)`). Viável mas inferior a (b) — não reflete lista vigente **[DECISÃO—sem evidência nos modelos: ordenação das fontes (b)>(a)>(c)]**.
- (d) `listas.precos.pesquisa` só traz percentual `acrescimo_desconto`, cuja base de cálculo é lacuna (`LACUNAS.md:L-PLP-2`) — não retorna preço por produto. Reprovada.
- (e) n/a.
- **Conclusão:** valor **inferido**, vai à prévia como sugestão com proveniência ("preco do cadastro, lista do cliente id=N"), nunca como pergunta. Lacuna subjacente registrada: `LACUNAS.md:L-INC-4`.

**Slot `forma_pagamento` (não informada na fala):**
- (a) n/a — não há endpoint de "forma de pagamento do cliente".
- (b) `contato.obter` (48 campos listados em `obter-contato.md:Campos (response)`) **não** contém forma de pagamento. Reprovada com âncora.
- (c) `pedido.obter` retorna `forma_pagamento` do pedido anterior (`obter-pedido.md:Campos (response)` — Pagamento). Única fonte viva. **[DECISÃO—sem evidência nos modelos: adotar a forma do último pedido do cliente como default com proveniência.]**
- (d) `tabelas.formas.pagamento` fornece vocab, não default; schema do retorno é lacuna (`LACUNAS.md:L-TFP-1`) — serve só para validar o código inferido.
- (e) n/a.
- **Conclusão:** se (c) falhar (cliente sem histórico), **omitir** — o campo é opcional (`incluir-pedido.md:Pagamento / Parcelas`). Nenhuma pergunta ao humano se justifica.

**Slot `id_vendedor`:** (b) `contato.id_vendedor` do cadastro (`obter-contato.md:Campos (response)`) — inferido com proveniência; opcional no payload; omitir se ausente. Demais classes n/a. Sem pergunta.

**Slot `situacao` do novo contato (só no ramo "cadastrar Fabiana"):** enum de escrita `[A, I, S]` (`incluir-contato.md:Campos`), sem default documentado; nenhuma das 5 fontes retorna o valor (tabelas de domínio de contato fora do escopo — `LACUNAS.md:L-GLOBAL-2`). **Esgotamento provado** ⇒ vai à prévia como sugestão `situacao="A"` **[DECISÃO—sem evidência nos modelos]**, aprovável/corrigível pelo humano.

Guidewords HAZOP (`SKILL.md:§1 item 4`): *PART OF* — as 5 classes foram enumeradas para cada slot; *OTHER THAN* — nenhum HITL usa o humano como fonte de dado existente; as duas idas ao humano (match ambíguo, confirmação pré-pivot) são de **decisão**, não de coleta.

---

## 2. Máquina de estados

`coletando → resolvendo → aguardando_hitl → executando → verificado`, mais `incerto` (`SKILL.md:§2`). Persistida em journal a cada transição (FSM mínima: enum + `avancar`). O modelo recebe por turno: estado resumido + o que falta + comandos possíveis — nunca o histórico (`SKILL.md:Regras inegociáveis`).

| estado | conteúdo persistido | transição |
|---|---|---|
| `coletando` | slots brutos da fala (cliente="Fabiana", sku="X", qtd=10) | → `resolvendo` quando slots da fala extraídos |
| `resolvendo` | candidatos de match, scores, fontes esgotadas, valores inferidos + proveniência | → `aguardando_hitl` (match em banda revisão, ou prévia pronta); → `coletando` se fala complementar chegar |
| `aguardando_hitl` | prévia única congelada + hash do contexto | aprovado → `executando`; rejeitado → `resolvendo` (com a disposição do humano, §3); contexto mudou → prévia expira, volta a `resolvendo` |
| `executando` | payload final, chave de idempotência, tentativa nº | sucesso → `verificado`; erro de negócio → `resolvendo` (com `retentar_com`); timeout/rede → **`incerto`** |
| `incerto` | chave `numero_pedido_ecommerce` enviada | saída: **busca de conteúdo antes de reenviar** — `pedidos.pesquisa?numeroEcommerce=<chave>` (filtro documentado em `pesquisar-pedidos.md:Parâmetros`); achou → `verificado`; não achou → `executando` (reenvio seguro, pois duplicata seria rejeitada — `incluir-pedido.md:errors` cod 30). **Nunca retry cego** (`SKILL.md:§2`, `SKILL.md:Erros comuns`). |
| `verificado` | `pedido.id`, `pedido.numero`, snapshot do `pedido.obter` | terminal; emite JSON de sucesso (§4) |

**Idempotência emulada no CLI** (`SKILL.md:§2`): chave única por operação de escrita, gerada pelo CLI e persistida no journal antes do envio, materializada em `numero_pedido_ecommerce` — o campo de unicidade da própria API, com rejeição de duplicata documentada (`incluir-pedido.md:errors`). Formato da chave **[DECISÃO—sem evidência nos modelos]**: `AGT-<uuid4>` cabe em string(50) (`incluir-pedido.md:Dados Gerais`). Para `contato.incluir` (ramo de cadastro), dedupe prévio via pesquisa por `cpf_cnpj` quando disponível — orientação do próprio modelo (`incluir-contato.md:semantics.when_not_to_use`); idempotência formal é lacuna (`LACUNAS.md:L-INC-C-3`).

---

## 3. Entity resolution (match)

Três bandas (`SKILL.md:§3`): auto-aceita | revisão humana | rejeita. Aplicada a `cliente` (via `contatos.pesquisa`) e `produto` (via `produtos.pesquisa`).

- **Evidências de match disponíveis nos modelos:** nome/fantasia, `codigo`, `cpf_cnpj`, `tipo_pessoa`, situacao (`pesquisar-contatos.md:Campos (response)`); nome, `codigo`, `gtin`, `unidade`, `tipoVariacao`, situacao (`pesquisar-produtos.md:Campos (response)`).
- **Risco conhecido:** produtos **não** tem filtro de código exato — só busca parcial (`LACUNAS.md:L-PSPR-3`); "SKU X" pode casar parcialmente com vários produtos ⇒ peso maior para igualdade exata de `codigo` **[DECISÃO—sem evidência nos modelos: pesos das evidências]**.
- **Ambiguidade é eixo independente do score** (`SKILL.md:§3`): gap top1−top2 pequeno força revisão mesmo com top1 alto ("duas Fabianas"). Banda revisão ⇒ o caso entra na **prévia única** (§5), não numa interrupção separada.
- **Payload de revisão** (200–400 tokens, `SKILL.md:§3`): candidato top1 + evidências concordantes/discordantes + alternativos (top2/top3 com id, código, situação).
- **3 disposições de rejeição** (`SKILL.md:§3`), todas previstas na FSM: rejeitar tudo (→ `resolvendo` com slot vazio e fontes esgotadas) | corrigir slot (→ `resolvendo` com nova string de busca) | trocar candidato (→ `resolvendo` com top2 promovido).
- **Banda rejeita** (nenhum candidato): cliente → ramo "cadastrar novo contato" entra na prévia (§1.4); produto → não há endpoint de inclusão de produto no escopo (`GRAFO.md:Nós`) ⇒ falha de negócio `produto.NAO_ENCONTRADO` com `retentar_com` (§4) e HITL após esgotamento.
- **Calibração de thresholds:** por amostra com Platt scaling, piso ~30 rótulos `[bancada]` (`SKILL.md:§3`). Números concretos de corte **não constam** dos modelos nem da SKILL ⇒ lacuna do desenho (§10, L-DES-1); até lá, operar com banda de revisão larga **[DECISÃO—sem evidência nos modelos]**.

---

## 4. JSON de saída (interface com o agente)

### 4.1 Sucesso (`SKILL.md:§4`)

```json
{
  "status": "ok",
  "dados": { "pedido_id": 123, "pedido_numero": 456, "cliente_codigo": "FAB01",
             "itens": [{"id_produto": 99, "quantidade": 10, "valor_unitario": 19.9}],
             "total_produtos": 199.0 },
  "warnings": [
    {"codigo": "preco.INFERIDO", "ref": "L-INC-4", "detalhe": "valor_unitario veio de produtos.pesquisa (lista do cliente); API não confirma aplicação de lista"},
    {"codigo": "match.BUSCA_PARCIAL", "ref": "L-PSPR-3", "detalhe": "produto resolvido por busca parcial, sem filtro de código exato"},
    {"codigo": "situacao.VOCAB_DIVERGENTE", "ref": "L-TPD-3", "detalhe": "situacao omitida; vocabs divergem entre páginas"}
  ],
  "next_steps": [
    {"comando": "pedido.obter", "args": {"id": 123}, "ref": "GRAFO aresta 0.85 incluir→obter"},
    {"comando": "pedido.lancar.estoque", "args": {"id": 123}, "ref": "lancar-estoque.md:semantics", "aviso": "idempotencia desconhecida (L-LES-3); erros indocumentados (L-LES-2)"},
    {"comando": "pedido.lancar.contas", "args": {"id": 123}, "ref": "lancar-contas.md:semantics", "aviso": "exige parcelas no pedido (L-LCO-3); idempotencia desconhecida (L-LCO-4)"},
    {"comando": "pedido.alterar", "args": {"id": 123}, "ref": "alterar-pedido.md:semantics", "aviso": "full-replace; só situação aberto/aprovado"}
  ]
}
```

`warnings[]` estruturados com referência à lacuna/constraint do N1 e `next_steps[]` derivados do grafo — ambos exigidos por `SKILL.md:§4`. Verificação read-after-write: `pedido.obter` com o id retornado (`obter-pedido.md:semantics.when_to_use` — "confirmação pós-inclusão"); `outcome` do log é verificável por essa leitura (`SKILL.md:§6`).

### 4.2 Erro em 2 canais (`SKILL.md:§4`, modelo MCP)

**Protocolo** (HTTP/timeout/DNS — nada aconteceu ou não se sabe): exit code + retry cego seguro **somente para leituras**; para escrita, transição para `incerto` (§2). Quem decide retry é o CLI por tabela, nunca o modelo (`SKILL.md:§4`).

**Negócio** (estruturado, `codigo` namespaced só-aditivo, mensagem opaca — Stripe/AIP-193; formato exato `[bancada]`):

```json
{
  "status": "erro",
  "erro": {
    "codigo": "pedido.CLIENTE_NAO_ENCONTRADO",
    "campo": "cliente.codigo",
    "esperado": "codigo de cliente existente",
    "recebido": "CLI999",
    "sugestao": "resolver via contatos.pesquisa ou cadastrar via contato.incluir",
    "retentar_com": {"comando": "contatos.pesquisa", "args": {"pesquisa": "Fabiana"},
                     "aplicabilidade": "machine_applicable"}
  }
}
```

Tabela de steering ancorada nos modelos (código polissêmico mapeado por (endpoint, código, padrão de mensagem) — `SKILL.md:§4`):

| origem | condição (citação) | codigo N2 | aplicabilidade |
|---|---|---|---|
| qualquer endpoint | cod 2 "token inválido" (ex.: `incluir-pedido.md:errors`) | `auth.TOKEN_INVALIDO` | needs_confirmation (credencial) |
| `contatos/produtos.pesquisa` | cod 20 — **zero resultados é erro** (`pesquisar-contatos.md:errors`, `pesquisar-produtos.md:errors`) | `busca.VAZIO_SIGNIFICATIVO` | machine_applicable (afrouxar filtro) |
| `pedido.incluir` | cod 30 "Cliente ... não encontrado" (`incluir-pedido.md:errors`) | `pedido.CLIENTE_NAO_ENCONTRADO` | machine_applicable |
| `pedido.incluir` | cod 30 "Produto ... sem estoque disponível" (idem) | `pedido.SEM_ESTOQUE` | machine_applicable (`produto.obter.estoque` antes) |
| `pedido.incluir` | cod 30 "Pedido com número ... já existe" (idem) | `pedido.DUPLICADO` | machine_applicable (**nunca retentar**; obter o existente) |
| `pedido.incluir` | cod 31 "campo obrigatório" (idem) | `pedido.CAMPO_OBRIGATORIO` | machine_applicable (preencher campo da mensagem) |
| `*.obter` | cod 32 não localizado (ex.: `obter-contato.md:errors`) | `recurso.NAO_LOCALIZADO` | machine_applicable (re-resolver id) |
| `contato.incluir` | registro cod 6 campo obrigatório (`incluir-contato.md:errors`) | `contato.CAMPO_OBRIGATORIO` | machine_applicable (reenviar só o registro falho) |

Outcomes de busca são 3, não 2 (`SKILL.md:§4`): `ok` | `vazio-significativo` | `erro`. Envelope de 2 camadas: `retorno.status` global **e** `registros[].registro.status` por registro — erro por registro sob status global OK é documentado (`incluir-contato.md:semantics.side_effects`) e o retorno de `pedido.incluir` tem a mesma estrutura (`incluir-pedido.md:Campos (response)`). O parser checa as duas camadas sempre.

**Retries:** o modelo retenta 2–3× com a correção de `retentar_com`; esgotou → HITL (`SKILL.md:§4`).

### 4.3 Estado por turno (para o modelo pequeno)

```json
{"estado": "resolvendo", "resolvido": {"cliente": {"codigo": "FAB01", "match": "auto"}},
 "falta": ["produto"], "comandos_possiveis": ["produtos.pesquisa"]}
```

Princípio-mãe da SKILL (`SKILL.md:Overview`): o workflow carrega o estado; o erro carrega a correção.

---

## 5. Confirmação única antes do pivot (`SKILL.md:§5`)

Prévia única de ~200–400 tokens, consolidando tudo (terraform plan→apply). Estrutura:

```
PRÉVIA — criar pedido
Cliente : Fabiana Souza (cod FAB01) — match auto: nome exato + cpf_cnpj concordante
          [ou: match em REVISÃO — top1 FAB01 (nome) vs top2 FAB02 (nome); escolher]
Item    : SKU X → "Produto X" (id 99) — match auto: codigo exato
          10 UN × R$ 19,90 (preço do cadastro, lista do cliente id 3 — INFERIDO, L-INC-4)
          estoque: saldo 42 ≥ 10 (produto.obter.estoque)
Pagamento: forma "boleto" (último pedido do cliente #455 — INFERIDO) | vendedor id 7 (cadastro)
Escrita : pedido.incluir — 1 pedido, chave AGT-<uuid> (duplicata rejeitada pela API)
Side effects NEUTRALIZADOS: atualizar_cliente="N" (default da API é "S"); sem marcadores
Novo cadastro: [se aplicável] contato.incluir "Fabiana" (situacao A — SUGESTÃO)
Lacunas : preço não confirmado pela API (L-INC-4); situacao omitida (L-TPD-3)
Pós-pivot NÃO executado: lancar-estoque / lancar-contas (opt-in, idempotência desconhecida)
[ Aprovar | Corrigir | Rejeitar ]
```

Plano aprovado = aprovação; contexto mudou (cliente editado, estoque baixou, novo turno com dados novos) → prévia expira e volta a `resolvendo` (`SKILL.md:§5`). As 3 disposições de rejeição de match (§3) cabem em "Corrigir".

**Sequência de execução pós-aprovação:** se houver cadastro novo, `contato.incluir` **antes** de `pedido.incluir` — dependência documentada: erro 30 "Cliente ... não encontrado" (`incluir-pedido.md:errors`; aresta sequence `contatos.incluir → pedidos.incluir`, `GRAFO.md` 0.5) — e o `contato.codigo` resultante entra no payload do pedido ("campos de código buscam registros existentes e carregam dados adicionais do banco" — `incluir-pedido.md:semantics.side_effects`).

---

## 6. Fluxo de chamadas (caminho feliz)

```
fala → [coletando]
1. contatos.pesquisa(pesquisa="Fabiana")        → match cliente (§3)
2. contato.obter(id)                            → id_lista_preco, id_vendedor (§1.1)
3. produtos.pesquisa(pesquisa="X"[, idListaPreco]) → match produto + preço (§1.4)
4. produto.obter(id)                            → unidade, tipoVariacao (P exige variação! — obter-produto.md:semantics)
5. produto.obter.estoque(id)                    → saldo ≥ 10 (obter-estoque.md:semantics)
6. pedidos.pesquisa(cpf_cnpj=…) + pedido.obter  → forma_pagamento do histórico (§1.4) [opcional]
   [resolvendo → aguardando_hitl]
7. PRÉVIA ÚNICA (§5) → aprovação humana
   [executando]
8. (se novo) contato.incluir(sequencia=1, nome, situacao="A")
9. pedido.incluir(payload §1.3)                  ← PIVOT
10. pedido.obter(id retornado)                   → [verificado] + JSON §4.1
```

Desvios: erro 20 no passo 1 → esgotamento §1.4 → prévia com ramo de cadastro; erro 20 no passo 3 → `produto.NAO_ENCONTRADO` (sem endpoint de inclusão de produto no escopo); estoque insuficiente no passo 5 → warning na prévia **[DECISÃO—sem evidência nos modelos: bloquear vs. avisar — optado por avisar, pois a API tem o erro 30 como última linha, documentado]**; timeout no passo 9 → `incerto` → `pedidos.pesquisa(numeroEcommerce=chave)` → reenvio ou verificado (§2).

## 7. Envolvimento humano (síntese)

| momento | tipo | justificativa |
|---|---|---|
| match em banda revisão | decisão (dentro da prévia) | ambiguidade top1/top2 — `SKILL.md:§3` |
| cliente inexistente → cadastrar | decisão (dentro da prévia) | escrita adicional `contato.incluir`; esgotamento §1.4 |
| prévia pré-pivot | gate único | `SKILL.md:§5`, `SKILL.md:Regras inegociáveis` |
| retries de negócio esgotados (2–3×) | HITL | `SKILL.md:§4` |
| passos read-only (1–6) | **nunca** | gate em reversível é ruído — `SKILL.md:Regras inegociáveis` |

## 8. Fora de escopo deste desenho (saídas N2 previstas na SKILL, não produzidas aqui)

- Export Arazzo 1.1 + extensões `x-n2-*`, log de trajetória JSONL, introspecção `schema`/SKILL.md da tarefa (`SKILL.md:§6`) — a tarefa da bancada pede apenas o desenho do workflow; estes artefatos derivam deste contrato em etapa posterior.

## 9. Decisões tomadas sem evidência nos modelos (consolidado)

1. Ordenação das fontes de `valor_unitario` (lista do cliente > preço cadastral > histórico) — §1.4.
2. Formato da chave de idempotência `AGT-<uuid4>` — §2 (a SKILL manda gerar a chave no CLI; o formato é meu).
3. Pesos das evidências de match (igualdade de `codigo` > nome parcial) — §3.
4. Banda de revisão larga até calibração — §3 (thresholds concretos são lacuna, §10).
5. `situacao="A"` para contato novo — §1.4 (enum documentado, default não).
6. Forma de pagamento default = a do último pedido do cliente — §1.4.
7. Estoque insuficiente vira warning na prévia, não bloqueio — §6.
8. `lancar-estoque`/`lancar-contas` fora do fluxo default (opt-in via `next_steps`) — §4.1 (a doc de `lancar-estoque.md:semantics` sugere o fluxo, mas idempotência desconhecida L-LES-3/L-LCO-4 e erros indocumentados L-LES-2/L-LCO-2 não permitem automatizar).

## 10. Lacunas do desenho (registradas, nunca inventadas — `SKILL.md:Regras inegociáveis`)

- **L-DES-1** — thresholds numéricos das bandas de ER: SKILL exige calibração por amostra (`SKILL.md:§3`, `[bancada: piso ~30 rótulos]`); sem tráfego real, sem número.
- **L-DES-2** — se `pedidos.pesquisa` devolve erro 20 em zero resultados como contatos/produtos: `LACUNAS.md:L-PSP-4`/`L-CON-5` — afeta o steering do passo 6 e da saída de `incerto`.
- **L-DES-3** — comportamento de zero resultados de `vendedores.pesquisa` e `listas.precos.pesquisa` (`LACUNAS.md:L-PVE-5`, `L-PLP-3`) — afeta fallbacks de vendedor/lista.
- **L-DES-4** — schema de retorno de `tabelas-formas-pagamento` e `tabelas-pedido` indocumentado (`LACUNAS.md:L-TFP-1`, `L-TPD-1`) — validação de vocabs fica best-effort.
- **L-DES-5** — idempotência formal de todas as escritas (`LACUNAS.md:L-VAL-2`: L-INC-5, L-INC-C-3, L-LES-3, L-LCO-4) — mitigada por chave CLI + busca de conteúdo, não resolvida.
- **L-DES-6** — as 61 arestas do grafo aguardam validação dinâmica (`LACUNAS.md:L-VAL-1`); todo o fluxo herda essa pendência.
- **L-DES-7** — base normativa `metodologia/pesquisas/2026-08-11-nucleo2/` citada pela SKILL não estava no material da bancada; regras aplicadas conforme o texto da SKILL, sem acesso às fontes originais das 10 frentes.
