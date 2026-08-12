# Workflow N2 — tarefa de negócio "criar pedido" (Tiny v2)

> Desenhado conforme `skills/projetar-workflow-agent-first/SKILL.md` (roteiro §1–§6), derivado exclusivamente dos 16 modelos de `tests/tiny/modelos/`, `GRAFO.md` e `LACUNAS.md`.
> Regra-mãe herdada: **lacuna se registra, nunca se inventa** (SKILL.md §Regras; LACUNAS.md:header).
> Restrição da bancada: a "base normativa" que a skill manda ler (`metodologia/pesquisas/2026-08-11-nucleo2/`) está fora do escopo permitido — as regras foram aplicadas como escritas no próprio SKILL.md. Registrado como lacuna de método (L-WF-0, §10).
> Consumidor final: LLM pequena (~0.8B) — estado no workflow, correção no erro (SKILL.md:Overview).

---

## 1. Contrato da tarefa (fonte da verdade)

### 1.1 Slots da tarefa

Entrada típica: *"cria um pedido pra Fabiana com 10 unidades do SKU X"* → slots brutos: `cliente_nome="Fabiana"`, `produto_ref="X"`, `quantidade=10`.

| # | slot | resolução | origem no modelo |
|---|---|---|---|
| S1 | `cliente` (nome + codigo) | **busca**: `contatos.pesquisar` → match → `contatos.obter` | `pesquisar-contatos.md:semantics.when_to_use` ("passo de entity resolution antes de criar pedido"); `incluir-pedido.md:Campos-Cliente` (`cliente.nome` required, `cliente.codigo` informable/blocking-key) |
| S2 | `itens[]` (id/codigo, descricao, unidade, quantidade, valor_unitario) | **busca**: `produtos.pesquisar` → match → `produtos.obter` (+ `produtos.obter-estoque`) | `incluir-pedido.md:constraints` (Requires: itens + 4 campos obrigatórios do item); `obter-produto.md:semantics.when_to_use` ("validar produto antes de compor item") |
| S3 | `quantidade` | **requestable** (vem da frase; pergunta só se ausente) | `incluir-pedido.md:Campos-Itens` (`item.quantidade` required) |
| S4 | `item.valor_unitario` | **infere** de `default_source`: `produtos.pesquisar?idListaPreco=` (`preco`/`preco_promocional`) — **provenance inferred** → vai para a prévia como inferência | `pesquisar-produtos.md:default_source` (evidence "preços calculados conforme lista informada", provenance `inferred`); lacuna `L-INC-4` |
| S5 | `id_lista_preco` | **infere** do cadastro do cliente (`contato.id_lista_preco`); ausente → omite | `pesquisar-contatos.md:Campos-response` (`id_lista_preco` int); `obter-contato.md:Arestas` (produces lista_preco.id) |
| S6 | `id_vendedor` | **infere** do cadastro do cliente (`contato.id_vendedor`); ausente → omite (opcional) | `obter-contato.md:Campos-response` (`id_vendedor`, `nome_vendedor`); `incluir-pedido.md` (`id_vendedor` opcional, informable/blocking-key; "Vendedores não existentes geram erro") |
| S7 | `forma_pagamento` | **pergunta só se o usuário mencionar pagamento**; vocab via `tabelas.formas-pagamento` (retorno indocumentado → `L-TFP-1`); ausente → omite | `incluir-pedido.md:Campos-Pagamento` (opcional, "Código conforme tabela de formas") |
| S8 | `situacao` | **omite** (opcional; vocab externo divergente entre páginas → `L-TPD-3`); default da API não documentado → lacuna | `incluir-pedido.md:Campos-Dados-Gerais`; `LACUNAS.md:L-TPD-3` |
| S9 | `numero_pedido_ecommerce` | **gerado pelo CLI** (chave de idempotência — ver §7.3) | `incluir-pedido.md:errors` (duplicata rejeitada, codigo_erro 30) |
| S10 | `cliente.atualizar_cliente="N"` | **default fixo do workflow** (neutralização de side effect) | `incluir-pedido.md:semantics.side_effects` ("Atualiza cadastro do cliente por padrão (padrão \"S\")") |

Regra aplicada: **nunca perguntar em aberto o que é inferível** (SKILL.md §1.1, §Erros-comuns) — S4, S5, S6, S10 chegam na prévia como confirmação, não como pergunta.

### 1.2 Passos classificados (Helland × OWASP AISVS — SKILL.md §1.2)

Risco por **chamada-com-payload**, não por endpoint:

| passo | chamada | Helland | OWASP | evidência |
|---|---|---|---|---|
| P1 | `contatos.pesquisar` | retriable | read-only | `pesquisar-contatos.md:risk=read`, `idempotent=true` |
| P2 | `contatos.obter` | retriable | read-only | `obter-contato.md:risk=read` |
| P3 | `produtos.pesquisar` | retriable | read-only | `pesquisar-produtos.md:risk=read` |
| P4 | `produtos.obter` | retriable | read-only | `obter-produto.md:risk=read` |
| P5 | `produtos.obter-estoque` | retriable | read-only | `obter-estoque.md:risk=read` |
| P6 | `listas-precos.pesquisar` / `tabelas.*` (sob demanda) | retriable | read-only | `pesquisar-listas-precos.md`, `tabelas-formas-pagamento.md`, `tabelas-pedido.md` (risk=read) |
| P7 | `contatos.incluir` (só se cliente inexistente) | **pivot secundário** — escrita sem compensação documentada no escopo (stub `contatos.alterar` existe mas não desfaz criação; dedupe desconhecido `L-INC-C-3`) | irreversible (no escopo) | `incluir-contato.md:risk=write`, `idempotent=unknown`; `GRAFO.md:Stubs` (contatos.alterar) |
| P8 | `pedidos.incluir` (payload com `atualizar_cliente="N"`, sem marcadores) | **pivot** — escrita sem compensação no escopo; side effects neutralizados por padrão | irreversible | `incluir-pedido.md:risk=write`, `idempotent=unknown` (`L-INC-5`) |
| P9 | `pedidos.obter` (read-after-write) | retriable | read-only | `obter-pedido.md:semantics.when_to_use` ("confirmação pós-inclusão") |
| P10 | `pedidos.lancar-estoque` / `pedidos.lancar-contas` | **fora do escopo automático** — pivots separados, idempotência desconhecida (`L-LES-3`, `L-LCO-4`); emitidos como `next_steps[]`, executados só a pedido explícito, com gate próprio | irreversible | `lancar-estoque.md:semantics`, `lancar-contas.md:semantics` |

Side effects do pivot P8, neutralizados por padrão e declarados na prévia (SKILL.md §1.2, §Erros-comuns):
- `atualizar_cliente="N"` — anula "Por padrão, os dados do cliente são atualizados" (`incluir-pedido.md:side_effects`).
- **sem `marcadores[]`** — evita "cria novo se não existir" (`incluir-pedido.md:Campos-Marcadores`).
- "Campos de código buscam registros existentes e carregam dados adicionais do banco" (`incluir-pedido.md:Notas`) — é o mecanismo desejado: `cliente.codigo` + `item.codigo`/`item.id_produto` carregam o restante.

### 1.3 Schema enxuto do payload (SKILL.md §1.3: ≤10–30 campos, ≤2 níveis, enums curtos)

```json
{
  "numero_pedido_ecommerce": "CLI-20260811-A1B2C3",
  "id_lista_preco": 0,
  "id_vendedor": 0,
  "forma_pagamento": "…",
  "cliente": { "codigo": "…", "nome": "…", "atualizar_cliente": "N" },
  "itens": [
    { "item": { "id_produto": 0, "codigo": "…", "descricao": "…", "unidade": "…", "quantidade": 0, "valor_unitario": 0 } }
  ]
}
```

12 campos, 2 níveis. `id_lista_preco`, `id_vendedor`, `forma_pagamento` omitidos quando não resolvidos (todos opcionais — `incluir-pedido.md:Campos`). Um pedido por chamada (lote permitido, mas tamanho máximo indocumentado → `L-INC-6`; decisão D4, §11).

---

## 2. Fluxo de chamadas (sequência)

```
coletando
  │  parse da frase → slots brutos (S1..S3)
  ▼
resolvendo
  │  P1 contatos.pesquisar(pesquisa="Fabiana")
  │    ├─ ok → ER (§4) → P2 contatos.obter(id)        [default_source cliente.*]
  │    ├─ vazio-significativo (cod 20) → proposta de P7 incluir-contato → prévia
  │    └─ erro → §7
  │  P3 produtos.pesquisar(pesquisa="X" [, idListaPreco=S5])
  │    ├─ ok → ER (§4) → P4 produtos.obter(id)         [unidade, preco, tipoVariacao]
  │    │        └─ tipoVariacao="P" → exige id da variação (obter-produto.md:semantics)
  │    │        → P5 produtos.obter-estoque(id)        [pré-checagem — erro 30 de incluir]
  │    ├─ vazio-significativo (cod 20) → afrouxar filtro / HITL
  │    └─ erro → §7
  │  (P1–P3 independentes → paralelizáveis; decisão D2, §11)
  ▼
aguardando_hitl
  │  prévia única ~200–400 tokens (§6) — gate antes do pivot
  │  aprovou → executando │ rejeitou → coletando (com a disposição escolhida, §4.3)
  ▼
executando
  │  P8 pedidos.incluir(payload §1.3)
  │    ├─ status global OK → checar registros[].registro.status (parser 2 camadas, §7.1)
  │    ├─ erro de negócio → §7.2 (retry com retentar_com, máx. 2–3× → HITL)
  │    └─ timeout/falha de rede → incerto (§7.3)
  ▼
verificado
  │  P9 pedidos.obter(id do registro) — read-after-write
  │  → JSON de saída (§5) com warnings[] e next_steps[]
```

Notas de sequência com suporte nos modelos:
- Pesquisar antes de obter: a própria fonte aponta — "O ID do contato pode ser obtido através do endpoint de pesquisa de contatos" (`obter-contato.md:semantics.when_not_to_use`); aresta schema-match 0.85 (`GRAFO.md:Arestas-0.85` #9, #— produtos).
- Pré-checagem de estoque: erro documentado de incluir "Produto PROD-001 sem estoque disponível" com action "consultar saldo antes de incluir" (`incluir-pedido.md:errors`; aresta `sequence` incluir→obter-estoque, `obter-estoque.md:Arestas`).
- Cliente inexistente: erro 30 "Cliente … não encontrado" com action "pesquisar contato ou incluir antes" (`incluir-pedido.md:errors`; aresta `sequence` incluir-contato→pedido, `incluir-contato.md:Arestas`).

---

## 3. Máquina de estados (SKILL.md §2)

Seis estados: `coletando → resolvendo → aguardando_hitl → executando → verificado`, mais **`incerto`** (timeout/falha de rede após envio de escrita).

- **Persistência a cada transição** — enum + `avancar`, journal mínimo do CLI (FSM mínima, SKILL.md §2). O modelo recebe por turno: **estado resumido + o que falta + comandos possíveis** — nunca o histórico (SKILL.md §Regras).
- Conteúdo do estado persistido: slots brutos, candidatos ER e decisões, payload montado, chave de idempotência (`numero_pedido_ecommerce`), `pedido.id` produzido, retries consumidos por erro.
- Transições para `incerto`: apenas a partir de `executando` (escrita enviada sem resposta). Saída de `incerto`: **busca de conteúdo antes de reenviar** (§7.3) — nunca retry cego de escrita (SKILL.md §2, §Erros-comuns).

---

## 4. Entity resolution (SKILL.md §3)

### 4.1 Bandas

Três bandas: **auto-aceita | revisão humana | rejeita**. Thresholds **não definidos aqui** — calibração por amostra com Platt scaling, piso ~30 rótulos `[bancada]` (SKILL.md §3); até lá, toda resolução com >1 candidato vai a revisão (decisão conservadora D5, §11).

- **Cliente** (`P1`): evidências concordantes = nome (match-evidence, `pesquisar-contatos.md:Parâmetros`), cpf_cnpj se informado (blocking-key), `situacao="Ativo"`. Desconcordante: `situacao="Excluido"` — rejeita candidato; obter retornaria 32 "Contato não localizado" (`obter-contato.md:errors`).
- **Produto** (`P3`): evidências = código/nome (busca parcial casa nome E código? → `L-PSPR-1`), gtin se informado (blocking-key). **Sem filtro de código exato — risco de falso match (`L-PSPR-3`)**: "SKU X" pode casar parcialmente com vários → banda de revisão mais larga para produto (D5).
- **Ambiguidade é eixo independente do score** (SKILL.md §3): gap top1−top2 pequeno força revisão mesmo com top1 alto — o caso "duas Fabianas".

### 4.2 Payload de revisão (200–400 tokens, SKILL.md §3)

```json
{
  "slot": "cliente",
  "candidato": { "id": 123, "nome": "Fabiana Souza", "cpf_cnpj": "…", "situacao": "Ativo" },
  "evidencias": { "concordantes": ["nome parcial 'Fabiana'"], "discordantes": [] },
  "alternativos": [ { "id": 456, "nome": "Fabiana Lima" } ],
  "disposicoes": ["rejeitar_todos", "corrigir_slot", "trocar_candidato"]
}
```

### 4.3 Três disposições de rejeição (SKILL.md §3)

1. **rejeitar_todos** → cliente: propõe `P7 incluir-contato` (vai junto na prévia do pivot — §6); produto: encerra com erro `pedido.PRODUTO_NAO_RESOLVIDO` + HITL (não há incluir-produto no escopo — os 16 nós, `GRAFO.md:Nós`).
2. **corrigir_slot** → volta a `coletando` com o novo valor (ex.: "é a Fabiana do CPF …").
3. **trocar_candidato** → seleciona alternativo e segue para `obter`.

---

## 5. Formato de saída (a interface com o agente — SKILL.md §4)

### 5.1 Sucesso

```json
{
  "outcome": "ok",
  "pedido": { "id": 987, "numero": 12345, "numero_ecommerce": "CLI-20260811-A1B2C3", "situacao": "Em aberto", "total_pedido": 999.90 },
  "warnings": [
    { "codigo": "pedido.PRECO_INFERIDO", "detalhe": "valor_unitario veio de produtos.pesquisar (preco, lista do cliente); doc não afirma que incluir aplica lista", "ref": "L-INC-4" },
    { "codigo": "pedido.SITUACAO_DEFAULT", "detalhe": "situacao omitida; default da API indocumentado", "ref": "L-TPD-3" },
    { "codigo": "pedido.SIDE_EFFECTS_NEUTRALIZADOS", "detalhe": "atualizar_cliente=N; sem marcadores", "ref": "incluir-pedido.md:side_effects" }
  ],
  "next_steps": [
    { "comando": "pedido lancar-estoque --id 987", "risco": "write, idempotência desconhecida", "ref": "L-LES-3" },
    { "comando": "pedido lancar-contas --id 987", "risco": "write, exige parcelas; idempotência desconhecida", "ref": "L-LCO-3/L-LCO-4" },
    { "comando": "pedido alterar --id 987", "risco": "full-replace; só situação aberto/aprovado", "ref": "alterar-pedido.md:side_effects" }
  ]
}
```

- `warnings[]`: caveats da doc, estruturados, com referência à lacuna/constraint do N1 (SKILL.md §4). `situacao` no exemplo vem do enum documentado de obter ("Em aberto, Aprovado, …" — `obter-pedido.md:Campos-response`), não é suposição de valor.
- `next_steps[]`: derivados do grafo (`GRAFO.md:Arestas-0.85` #3–#4: incluir→lancar-estoque/lancar-contas; #2: incluir→alterar). Cada um carrega seu risco — são pivots com gate próprio (P10, §1.2).
- Read-after-write: `pedido.*` vem de `P9 obter-pedido`, não do eco da inclusão — `outcome` verificável (SKILL.md §6, log de trajetória).

### 5.2 Erro em 2 canais (modelo MCP, SKILL.md §4)

**Canal protocolo** (nada aconteceu — HTTP, DNS, timeout pré-envio, 5xx): retry cego seguro pelo CLI, exit code != 0. Leituras (P1–P6, P9) são `idempotent=true` (inferred) nos modelos — retry direto.

**Canal negócio** (estruturado no payload):

```json
{
  "outcome": "erro",
  "erro": {
    "codigo": "pedido.CLIENTE_NAO_ENCONTRADO",
    "campo": "cliente.codigo",
    "esperado": "código de cliente existente",
    "recebido": "CLI999",
    "sugestao": "pesquisar contato ou cadastrar antes",
    "retentar_com": { "acao": "contatos.pesquisar", "aplicabilidade": "machine_applicable" }
  },
  "ref": "incluir-pedido.md:errors codigo_erro=30"
}
```

- `codigo` estável, namespaced `dominio.MOTIVO`, só-aditivo, mensagem opaca (SKILL.md §4).
- `retentar_com.aplicabilidade`: `machine_applicable` | `needs_confirmation` `[bancada: formato exato]` (SKILL.md §4).
- **Quem decide retry é o CLI, por tabela — nunca o modelo**; 2–3× com correção, esgotou → HITL (SKILL.md §4).

Mapa de erros documentados (todos com âncora nos modelos):

| endpoint | condição | código workflow | retentar_com | fonte |
|---|---|---|---|---|
| qualquer | token inválido (cod 2) | `auth.TOKEN_INVALIDO` | needs_confirmation (credencial é HITL) | `incluir-pedido.md:errors` e espelhos |
| incluir | campo obrigatório faltando (cod 31) | `pedido.CAMPO_OBRIGATORIO` | machine_applicable (preencher campo nomeado na mensagem) | `incluir-pedido.md:errors` |
| incluir | cliente não encontrado (cod 30) | `pedido.CLIENTE_NAO_ENCONTRADO` | machine_applicable → P1; se inexistente → needs_confirmation (P7) | `incluir-pedido.md:errors` |
| incluir | produto sem estoque (cod 30) | `pedido.SEM_ESTOQUE` | machine_applicable → P5; saldo insuficiente → needs_confirmation (reduzir qtd) | `incluir-pedido.md:errors` |
| incluir | duplicado numero_pedido_ecommerce (cod 30) | `pedido.DUPLICADO` | machine_applicable: **não retentar; obter o existente** (ação documentada) | `incluir-pedido.md:errors` |
| pesquisar-* | zero resultados (cod 20) | `busca.VAZIO_SIGNIFICATIVO` | machine_applicable: afrouxar filtro (busca parcial já é default) | `pesquisar-contatos.md:errors`, `pesquisar-produtos.md:errors` |
| obter-* | não localizado (cod 32) | `busca.NAO_LOCALIZADO` | machine_applicable: re-resolver id via pesquisa | `obter-contato.md:errors`, `obter-produto.md:errors`, `obter-pedido.md:errors` |
| incluir-contato | campo obrigatório por registro (cod 6) | `contato.CAMPO_OBRIGATORIO` | machine_applicable: reenviar só o registro falho | `incluir-contato.md:errors` |
| incluir-contato | id_vendedor inexistente | `contato.VENDEDOR_INEXISTENTE` | machine_applicable → pesquisar-vendedores | `incluir-contato.md:errors` (nota 7) |

---

## 6. Confirmação única antes do pivot (SKILL.md §5)

Gate humano **só** em `aguardando_hitl`, antes de P7+P8. Nenhum gate nos passos reversíveis/read-only (SKILL.md §Regras — "gate em passo reversível é ruído").

Prévia única, ~200–400 tokens, consolidando tudo:

```
CRIAR PEDIDO — prévia (revise antes de aprovar)

Cliente : Fabiana Souza (id 123, código FAB001) — match auto-aceito, sem alternativos
Itens   : 10x SKU X — "Produto X" (id 55, UN) @ R$ 99,99 = R$ 999,90
          preço inferido da lista do cliente (id 7) — L-INC-4
Estoque : saldo 42 ≥ 10 (produto.obter.estoque)
Vendedor: id 9 (do cadastro do cliente)
Pagamento: omitido (não informado; opcional)

Será escrito: 1 pedido novo (chave CLI-20260811-A1B2C3)
Side effects neutralizados: NÃO atualiza cadastro do cliente; NÃO cria marcadores
Não será feito: lançar estoque / lançar contas (next_steps, sob pedido)
Lacunas assumidas: default de situacao (L-TPD-3); preço inferido (L-INC-4)

[aprovar] [corrigir slot] [cancelar]
```

- Plano aprovado = aprovação; **contexto mudou → prévia expira** (SKILL.md §5): qualquer re-resolução de slot invalida a prévia e gera nova.
- Se P7 (incluir-contato) for necessário, entra na **mesma prévia** ("Cliente não existe — será cadastrado: nome, tipo_pessoa, situacao=A" — campos obrigatórios de `incluir-contato.md:constraints` Requires sequencia/nome/situacao), pois também é pivot (§1.2). Um gate só para os dois.

---

## 7. Erros, retries e falhas de rede

### 7.1 Parser de 2 camadas (SKILL.md §4 — "outcomes de busca são 3, não 2")

Todo retorno se classifica em `ok | vazio-significativo | erro`:
- Status global `OK` **não basta**: `registros[].registro.status` pode ser `Erro` com status global OK — documentado em `incluir-contato.md:semantics.side_effects` ("validação é POR REGISTRO — checar registros[].registro.status mesmo com status global OK") e o mesmo envelope existe em `incluir-pedido.md:Campos-response` (`registros[].registro.{status,codigo_erro,erros[]}`).
- Zero resultados é **erro cod 20**, não lista vazia (`pesquisar-contatos.md:errors`, `pesquisar-produtos.md:errors`) — steering: afrouxar filtro, não tratar como falha de infra. Vendedores/listas-precos: formato de zero resultados indocumentado (`L-PVE-5`, `L-PLP-3`) → tratar como `incerto de formato`, nunca assumir (lacuna).
- **Código polissêmico**: cod 30 em incluir = 3 condições distintas (cliente não encontrado / sem estoque / duplicado) → mapear por (endpoint, código, padrão de mensagem) — os 3 exemplos de mensagem estão ancorados em `incluir-pedido.md:errors` (SKILL.md §4).

### 7.2 Retries de negócio

Tabela do CLI (§5.2): aplica `retentar_com` quando `machine_applicable`; `needs_confirmation` → HITL direto. Máximo 2–3 tentativas com correção; esgotou → HITL (SKILL.md §4). O modelo nunca decide retry.

### 7.3 Falha de rede/timeout — estado `incerto` (SKILL.md §2)

Timeout **após** enviar P7 ou P8: a escrita pode ter acontecido. Proibido retry cego (duplicaria — ou degradaria a erro, onde há unicidade).

1. Persistir estado `incerto` com a chave `numero_pedido_ecommerce` usada.
2. **Busca de conteúdo**: `pedidos.pesquisar?numeroEcommerce=<chave>` — parâmetro blocking-key documentado (`pesquisar-pedidos.md:Parâmetros`).
   - Encontrou → o pedido existe; ir a `verificado` via P9.
   - Cod 20/vazio → reenviar P8 com a **mesma chave** (duplicata seria rejeitada — `incluir-pedido.md:errors` — o que degrada a erro tratável, não duplica).
3. Para P7 (incluir-contato): dedupe indocumentado (`L-INC-C-3`) → busca de conteúdo por `cpf_cnpj`/`pesquisa` (P1) antes de reenviar; se ambíguo → HITL.
4. Idempotência formal de incluir-pedido não declarada (`L-INC-5`): a chave `numero_pedido_ecommerce` é a única unicidade **evidenciada** — daí ser obrigatória no payload (S9).

Rate limits: não documentados (`L-GLOBAL-3`) → sem backoff parametrizado por spec; retry de protocolo com backoff genérico do CLI (decisão D6).

---

## 8. Saídas N2 complementares (SKILL.md §6)

- **Contrato da tarefa**: este documento (§1).
- **Export Arazzo 1.1** (esqueleto; retry/branch nativos + extensões `x-n2-*`):

```yaml
arazzo: 1.1.0
workflows:
  - workflowId: criar-pedido
    x-n2-pivot: incluir_pedido
    x-n2-hitl: aguardando_hitl
    steps:
      - stepId: resolver_cliente
        operationId: tiny.v2.contatos.pesquisar
        x-n2-er-bandas: [auto, revisao, rejeita]
        onSuccess: obter_cliente
      - stepId: incluir_pedido
        operationId: tiny.v2.pedidos.incluir
        x-n2-payload-defaults: { cliente.atualizar_cliente: "N" }
        x-n2-incerto: { busca_conteudo: "tiny.v2.pedidos.pesquisar?numeroEcommerce" }
      - stepId: verificar
        operationId: tiny.v2.pedidos.obter
```

- **Log de trajetória JSONL** ligado desde o primeiro run: turnos user/assistant/tool separados, flag `train`, `outcome` verificado via read-after-write (P9); PII local (SKILL.md §6).
- **Introspecção**: comando `schema` offline + SKILL.md da tarefa gerados a partir deste contrato; sem llms.txt (SKILL.md §6).

---

## 9. Rastreabilidade dos 16 endpoints

| endpoint | papel no workflow |
|---|---|
| incluir-pedido | pivot (P8) |
| obter-pedido | verificação read-after-write (P9) |
| pesquisar-pedidos | busca de conteúdo do estado `incerto` (§7.3) |
| alterar-pedido | fora do fluxo "criar"; aparece em `next_steps[]` com caveat full-replace |
| lancar-estoque / lancar-contas | `next_steps[]` pós-verificado, gate próprio (P10) |
| pesquisar-contatos / obter-contato | resolução S1 (P1, P2) |
| incluir-contato | pivot secundário condicional (P7) |
| pesquisar-produtos / obter-produto / obter-estoque | resolução S2/S4 (P3, P4, P5) |
| pesquisar-listas-precos | fallback de S5 se cadastro do cliente não trouxer lista |
| pesquisar-vendedores | fallback de S6 se usuário nomear vendedor |
| tabelas-formas-pagamento / tabelas-pedido | resolução de vocab sob demanda (S7, S8) — retorno indocumentado (`L-TFP-1`, `L-TPD-1`) |

---

## 10. Lacunas do desenho (o que os modelos não dizem — registradas, não supostas)

- [ ] **L-WF-0** — base normativa da skill (`metodologia/pesquisas/2026-08-11-nucleo2/`) não lida (fora do escopo da bancada); regras aplicadas do corpo do SKILL.md.
- [ ] **L-WF-1** — thresholds das bandas ER: calibração pendente (amostra + Platt, piso ~30 rótulos `[bancada]`, SKILL.md §3). Até lá, revisão humana em qualquer multi-candidato (D5).
- [ ] **L-WF-2** — `default_source` de `item.valor_unitario` não confirmado pela doc (compõe `L-INC-4`): o workflow infere e declara na prévia; nunca silencia.
- [ ] **L-WF-3** — default de `situacao` na inclusão não documentado (`L-TPD-3`): omitido; warning na saída.
- [ ] **L-WF-4** — idempotência formal de todas as escritas (`L-INC-5`, `L-INC-C-3`, `L-LES-3`, `L-LCO-4` → `L-VAL-2`): mitigada por chave de unicidade evidenciada + busca de conteúdo; validação dinâmica pendente.
- [ ] **L-WF-5** — vocabs externos sem retorno documentado: formas de pagamento (`L-TFP-1/3`), situações (`L-TPD-1/3`), municípios/países (`L-GLOBAL-2`) — resolução de vocab sob demanda fica `needs_confirmation`.
- [ ] **L-WF-6** — `cliente.cpf_cnpj` como chave de busca no incluir (`L-INC-2`) e sozinho na pesquisa (`L-PSC-1`): não assumidos; o workflow usa `cliente.codigo` (documentado como "Código para pesquisa do cliente").
- [ ] **L-WF-7** — formato de erro/zero resultados de pesquisar-pedidos (`L-PSP-4`), vendedores (`L-PVE-5`), listas (`L-PLP-3`): parser trata como desconhecido → HITL, nunca assume erro 20 por analogia (a ação "assumir possível erro 20 somente após validação dinâmica" é do próprio modelo, `pesquisar-vendedores.md:errors`).
- [ ] **L-WF-8** — se a pré-checagem de estoque (P5) é suficiente: saldo pode ser cacheado (`L-OBE-2`) e erro de estoque pode ocorrer mesmo assim → tratado pelo mapa de erros (§5.2), não evitado.
- [ ] **L-WF-9** — rate limits e comportamento assíncrono/parcial (`L-GLOBAL-3`, `L-INC-7`): sem parametrização possível; parser 2 camadas cobre parcialidade por registro.

---

## 11. Decisões tomadas sem evidência direta nos modelos (marcadas)

- **D1** — Classificar `incluir-contato` como pivot (gate humano). Os modelos dizem só `risk=write`, `idempotent=unknown`; a classificação Helland é aplicação da SKILL.md §1.2 minha — nenhum modelo afirma (nem nega) compensação.
- **D2** — Paralelizar P1–P3 (resolução de cliente e produto são independentes). Nenhum modelo fala de concorrência; `L-GLOBAL-3` (rate limits indocumentados) torna isso arriscado — default conservador: sequencial até validação dinâmica. **Aplicado: sequencial.**
- **D3** — Manter lancar-estoque/lancar-contas **fora** do fluxo automático. Os modelos sugerem a sequência ("fluxo 'criar pedido' → lançar estoque → lançar contas", `lancar-estoque.md:semantics.when_to_use`), mas nada diz que "criar pedido" os inclui; com idempotência desconhecida (`L-LES-3`, `L-LCO-4`), a decisão conservadora é next_steps sob pedido explícito.
- **D4** — Um pedido por chamada em P8. O endpoint aceita lote (`incluir-pedido.md:semantics.when_to_use`), mas o limite é indocumentado (`L-INC-6`) e a tarefa de negócio é unitária.
- **D5** — Banda de revisão mais larga para produto que para cliente até calibração: motivada por `L-PSPR-3` (sem filtro de código exato), mas a largura em si é decisão, não dado.
- **D6** — Backoff genérico para retry de protocolo: nenhum modelo parametriza rate limit/timeout (`L-GLOBAL-3`).
- **D7** — Formato exato do JSON de saída e da prévia (campos, nomes): SKILL.md §4 marca `[bancada: formato exato]` — o formato aqui é uma instanciação, não norma dos modelos.
