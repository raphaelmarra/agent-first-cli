# Pesquisa E — Engenharia reversa interna: implementar "criar pedido" só com N1+N2 (gap preliminar)

**Data:** 2026-08-12 · **Frente:** E (estudo pré-N3) · **Método:** simulação no papel, SÓ LEITURA LOCAL (sem web).
**Pergunta:** um engenheiro que recebe APENAS o ODG Tiny + o contrato N2 de "criar pedido" consegue implementar o CLI agent-first sem inventar nada? Onde exatamente ele trava?

## Insumos efetivamente usados (escopo da simulação)

| Insumo | Arquivo | Observação |
|---|---|---|
| ODG Tiny (N1) | `tests/tiny/GRAFO.md`, `tests/tiny/LACUNAS.md`, `tests/tiny/modelos/*.md` (16 modelos) | modelo v2 com 16 endpoints + 17º (incluir-produto) fora deste escopo |
| Contrato N2 "criar pedido" | `tests/bench/2026-08-11-n2-v031-estresse/candidato-v031/contrato-criar-pedido.v031.yaml` | **não está** na pasta da escala-3; a pasta aponta para ele como referência (`tests/bench/2026-08-11-n2-escala-3-cadastros/resultados.md:11`) |
| Envelope normativo N2 | `metodologia/nucleo-2/formato/envelope.schema.json` | o contrato v031 declarou NÃO tê-lo lido (D6 — contrato:418); a divergência resultante é um achado desta simulação (ver §8) |
| Direção do N3 | `metodologia/nucleo-3/construir-testar.md` | placeholder: "só direção, ainda não especificado" (linha 3) — nada aqui supre os gaps |

Contrato RAVI (`tests/bench/2026-08-12-ravi-audit/workflow-tasks/contrato-tasks.v1.yaml`) existe localmente, mas não foi necessário: a tarefa simulada é "criar pedido" no Tiny.

**Convenção:** `contrato:N` = linha N do contrato-criar-pedido.v031.yaml; demais citações `arquivo:linha`. Status de cada insumo: **OK** (presente e acionável), **PARCIAL** (presente mas incompleto/ambíguo), **FALTA** (ausente de N1 e N2).

---

## A simulação, passo a passo

Premissa de bancada: eu sou o engenheiro. Recebo os 3 artefatos N1 + o contrato YAML. Não posso ler as fontes congeladas (`tests/tiny/fontes/`) nem a doc online — só o que o kit me dá.

### Passo 0 — Superfície do CLI (parse de args)

O que preciso: nome do comando, subcomandos, flags, formato de entrada (flags? JSON posicional? linguagem natural?), e o mapeamento flag → slot do contrato.

| Insumo | Status | Evidência |
|---|---|---|
| Lista de slots a coletar (cliente, itens, quantidade...) | OK | contrato:67-188 (17 slots com veredito) |
| Quais slots só o usuário tem (pergunta legítima) | OK | contrato:103 (quantidade), contrato:291 (transição com prova de esgotamento) |
| Mapeamento slot → flag/arg do CLI | **FALTA** | contrato define slots de negócio, nunca interface de comando; N1 modela endpoints, não CLI; N3 é placeholder (`metodologia/nucleo-3/construir-testar.md:3`) |
| Protocolo de invocação multi-turno (o CLI é chamado várias vezes pelo agente; como ele referencia a sessão/estado anterior?) | **FALTA** | contrato:288 exige estado persistido "a cada transição" e diz o que o modelo recebe por turno, mas não define id de sessão, flag de retomada, nem ciclo de invocação |

**Registro:** o contrato inteiro pressupõe um executor orientado a turns (FSM com `aguardando_hitl`), mas nenhum artefato define a superfície de comando que materializa esses turns. Este é o gap estrutural nº 1: **N2 entrega o workflow, ninguém entrega o CLI**.

### Passo 1 — Transporte HTTP

| Insumo | Status | Evidência |
|---|---|---|
| Método + URL completa de cada endpoint | OK | Nó de cada modelo, ex.: `tests/tiny/modelos/incluir-pedido.md:10-12` (POST `https://api.tiny.com.br/api2/pedido.incluir.php`); GRAFO.md:11-26 |
| Auth: mecanismo | OK | "token estático como parâmetro form-encoded em toda chamada" (`incluir-pedido.md:146`; `pesquisar-contatos.md:52`) |
| Auth: de onde o CLI lê o token (env, config, flag) | **FALTA** | nenhum artefato trata de configuração/credencial do CLI |
| Envelope de request (`token`, `formato`, payload) | OK | `incluir-pedido.md:24-28` (formato enum `[json]`) |
| Serialização concreta (form-encoded com `pedido=<json>`; aninhamento `itens[].item.*`) | PARCIAL | "payload XML ou JSON form-encoded" (`incluir-pedido.md:17`) + notação de path (`incluir-pedido.md:68`); incluir-contato dá a forma explícita `{"contatos":[{"contato":{...}}]}` (`incluir-contato.md:25`). Para o pedido, o exemplo serializado existe só nas fontes congeladas (`incluir-pedido.md:182`) — fora do kit. Implementável por inferência, mas é o primeiro ponto onde o engenheiro "completa" o kit |
| Paginação (100/página, `pagina`, `numero_paginas`) | OK | `pesquisar-contatos.md:32,40`; `pesquisar-pedidos.md:39,46` |
| Regra de varredura de páginas na entity resolution (busca para na 1ª? varre todas?) | **FALTA** | modelos documentam o mecanismo, contrato não diz a política |
| Timeouts, nº de retentativas de transporte, backoff | **FALTA** | rate limit/backoff indocumentado: `LACUNAS.md:10` (L-GLOBAL-3) e contrato:388 (W-RATE-LIMIT: "backoff do CLI é conservador e não ancorado"). Nem um número em lugar nenhum |
| Regra de retry cego (só read-only) | OK | contrato:335 (canal protocolo); classificação risk por endpoint nos Metadados de cada modelo (ex.: `pesquisar-contatos.md:50` `risk: read`) |
| Comportamento HTTP-level da API (status code em erro de negócio — 200 com `status=Erro`?) | PARCIAL | inferível de `retorno.status_processamento/status` (`incluir-pedido.md:124-125`), nunca afirmado |

### Passo 2 — Entity resolution

| Insumo | Status | Evidência |
|---|---|---|
| Estratégia por slot (5 classes de fonte a–e) | OK | contrato:67-188 (cada slot com as 5 fontes checadas + veredito) |
| Campos de evidência por entidade (para montar o match) | OK | contrato:313-316; response fields em `pesquisar-contatos.md:41`, `pesquisar-produtos.md:40` |
| Blocking-keys por endpoint | OK | `match_role: blocking-key` nos modelos (`pesquisar-contatos.md:28-29`; `pesquisar-produtos.md:28-31`; `pesquisar-pedidos.md:27-34`) |
| Bandas de decisão (auto/revisão/rejeita) e regra de ambiguidade | OK | contrato:307-310 (gap top1−top2 como eixo independente) |
| **Função de score e thresholds (t_alto, t_baixo, g)** | **FALTA** | contrato:311: "Platt scaling [bancada: piso ~30 rótulos] — t_alto/t_baixo/g **calibrados fora deste contrato**". Não existe scorer, não existem rótulos, não existe threshold. O engenheiro não tem o que codar — precisa de um scorer determinístico (pesos Fellegi-Sunter por evidência) ou de uma decisão de design do N3 |
| Pós-filtro local por código exato (sem filtro exato na API) | OK (como decisão marcada) | contrato:413 (D1) + lacuna `pesquisar-produtos.md:89` (L-PSPR-3) |
| Disposições de rejeição do match | OK | contrato:318; `envelope.schema.json:216-222` (comandos `corrigir`, `trocar-candidato`, `cancelar`) |
| Payload de revisão (o que mostrar ao humano) | OK | contrato:317 (200–400 tokens, candidato + alternativos + evidências) |
| Dedupe prévia do sub-pivot por cpf_cnpj | PARCIAL | contrato:235 manda pesquisar por cpf_cnpj, mas L-PSC-1 (`pesquisar-contatos.md:86`) registra que cpf_cnpj **sozinho** sem `pesquisa` é indocumentado — e `pesquisa` é obrigatória (`pesquisar-contatos.md:27,62-65`). O engenheiro consegue montar a chamada (cpf_cnpj + pesquisa dummy?), mas a semântica exata é lacuna da API já registrada, com fallback definido (prova de esgotamento → HITL) |

### Passo 3 — Orquestração (FSM)

| Insumo | Status | Evidência |
|---|---|---|
| Estados e transições completos | OK | contrato:287-296 (6 estados, 6 transições com condições) |
| Ordem de resolução dos passos | OK (como decisão marcada) | contrato:416 (D4: cliente → lista → produto → estoque → vendedor/tabelas → histórico) |
| Obrigatoriedade da pré-checagem de estoque | OK (decisão marcada) | contrato:420 (D8) sobre recomendação documentada (`obter-estoque.md:39`) |
| Critério exato da pré-checagem (saldo ≥ quantidade? desconta saldoReservado? qual depósito?) | PARCIAL | campos existem (`obter-estoque.md:32`: saldo, saldoReservado condicional, depositos[] sem id), mas a regra de decisão não está formalizada no contrato — S2c (contrato:216-220) só diz "pré-checagem obrigatória" |
| Persistência de estado: regra | OK | contrato:288 ("a cada transição"; modelo recebe estado resumido, nunca histórico) |
| Persistência de estado: formato, local, schema | **FALTA** | nenhum artefato (arquivo? sqlite? diretório? chave de sessão?) — decisão de runtime |
| Detecção de prévia expirada ("contexto mudou") | **FALTA** | regra OK (contrato:292,380 — stale é recusada), mas o mecanismo (hash dos slots? timestamp? comparação de quê com quê?) não existe em lugar nenhum |
| Números da espera no read-after-write assíncrono | OK (decisão marcada, arbitrária declarada) | contrato:293 + contrato:422 (D10: "até 3 re-leituras com espera crescente", arbitrariedade declarada) |

### Passo 4 — Montagem de payload

| Insumo | Status | Evidência |
|---|---|---|
| Schema enxuto do pivot (o que entra, o que fica fora) | OK | contrato:257-281 (campos, tipos, origem de cada valor; `fora_do_schema` explícito) |
| Tipos, tamanhos, vocabs e requireds por campo | OK | `incluir-pedido.md:38-116` (tabelas por seção); requireds em constraints `incluir-pedido.md:172-180` |
| Formatos concretos (data dd/mm/aaaa, decimal com '.') | OK | `incluir-pedido.md:40,76` |
| Neutralizações de side effect | OK | `atualizar_cliente='N'` (contrato:243,267; default "S" em `incluir-pedido.md:61`); sem marcadores (contrato:188,244; `incluir-pedido.md:88`) |
| Payload mínimo do sub-pivot S5 | OK | contrato:232,236; requireds `incluir-contato.md:31,71-73`; `situacao='A'` é inferência marcada (D7, contrato:419) sobre vocab `incluir-contato.md:31` |
| Truncamento de strings com tamanho declarado (nome 30) | PARCIAL | D9 (contrato:421): o tipo `string(30)` é documentado (`incluir-pedido.md:53`), o comportamento de overflow **não** — e a decisão é do contrato, sem lacuna L-* correspondente no N1 (o modelo não registra "overflow indocumentado" como lacuna própria) |
| Forma JSON serializada final (ex.: wrapper `{"pedido": ...}`) | PARCIAL | ver Passo 1 — notação de path nos modelos; exemplo concreto só nas fontes congeladas |

### Passo 5 — Confirmação HITL

| Insumo | Status | Evidência |
|---|---|---|
| Conteúdo da prévia (9 itens) | OK | contrato:370-379; formalizado em `envelope.schema.json:146-225` (plano, matches, inferidos com proveniência, side_effects_neutralizados, chave_idempotencia) |
| Gate único imediatamente antes do pivot, cobrindo o sub-pivot | OK | contrato:245; proibição de gates em leituras (contrato:381) |
| Disposições aceitas | OK | `envelope.schema.json:221` (`confirmar`, `corrigir`, `trocar-candidato`, `cancelar`) |
| **Transporte da resposta do humano** (flag `--confirmar`? stdin? segunda invocação referenciando a prévia? expiração comunicada como?) | **FALTA** | o schema define o envelope da prévia e os comandos, mas não como a disposição volta para o CLI — desdobramento do gap de superfície (Passo 0) |
| Budget de tokens da prévia | OK | contrato:369 (200–400 tokens) |

### Passo 6 — Tratamento de erro

| Insumo | Status | Evidência |
|---|---|---|
| Separação em 2 canais (protocolo vs negócio) | OK | contrato:334-337; `envelope.schema.json:70-144` |
| Tabela de erros de negócio com match por (endpoint, código, padrão de mensagem) | OK | contrato:339-351 — 11 regras, todas ancoradas (`incluir-pedido.md:147-167`, `incluir-contato.md:57-69`, `obter-pedido.md:56-68`, `pesquisar-contatos.md:53-61`, `pesquisar-produtos.md:52-60`, `obter-estoque.md:45-52`) |
| Cod 30 polissêmico → mapeamento por regex de mensagem | OK | contrato:340-344 (3 padrões + fallback) |
| Fallback para erro desconhecido | OK | contrato:351 (`tiny.DESCONHECIDO` → HITL; "NUNCA classificar outcome desconhecido como vazio ou sucesso") — cobre a lacuna L-GLOBAL-1 (`LACUNAS.md:8`) |
| Parser de 2 camadas (status global E por registro) | OK | contrato:359-362; evidência `incluir-contato.md:53` (status OK + registro Erro cod 6) |
| Tolerância a divergências de schema obter×incluir | OK | contrato:363; `obter-pedido.md:90` (L-OBP-2: codigo 20/60, info_adicional, parcela sem destino) |
| Quem decide retry (CLI, nunca o modelo) + limites | PARCIAL | regra OK (contrato:352-353), mas "até **2–3** retentativas" é uma faixa, não um número — o implementador escolhe; backoff não especificado (ver Passo 1) |
| **Tabela kind → exit_code** | **FALTA** | `envelope.schema.json:84-85` declara kinds e diz "com exit_code/retryable declarados (pesquisa D §2)", mas a tabela kind→exit_code não está no schema nem no contrato — a referência (pesquisa D) está fora do kit |
| stdout vs stderr | PARCIAL | protocolo: "uma linha JSON, última linha do stderr" (`envelope.schema.json:124`); para sucesso/negócio/previa o destino (stdout) é implícito, nunca declarado |

### Passo 7 — Idempotência

| Insumo | Status | Evidência |
|---|---|---|
| Mecanismo (chave `numero_pedido_ecommerce` gerada pelo CLI + unicidade da API) | OK | contrato:297-299; base documentada: rejeição de duplicata (`incluir-pedido.md:43,164-167`) |
| Formato/geração da chave | **FALTA** | único dado é o exemplo `WF-7f3a2c` (`envelope.schema.json:213`) — sem regra de geração, tamanho ou unicidade |
| Persistência da chave entre invocações (reenvio com a MESMA chave) | **FALTA** | exigida por contrato:295 ("reenviar com a MESMA chave"), mas depende da persistência de estado que não está especificada (Passo 3) |
| Saída do estado `incerto` (busca de conteúdo antes de reenviar) | OK | contrato:295 (pedidos.pesquisar por numeroEcommerce; contatos.pesquisar para S5) |
| Fragilidade conhecida da saída do `incerto` | OK (registrada com fallback) | pesquisar-pedidos sem formato de erro documentado (L-PSP-4, `pesquisar-pedidos.md:93`) → regra: sem cod 20 explícito, outcome=erro → HITL (contrato:357,403) |
| Proteção do sub-pivot (sem unicidade documentada) | OK (mitigação, não garantia) | contrato:300 (dedupe prévia por cpf_cnpj + busca de conteúdo); risco residual declarado (L-INC-C-3, `incluir-contato.md:107`) |

### Passo 8 — Saída --json (envelope)

| Insumo | Status | Evidência |
|---|---|---|
| Schema normativo do envelope (4 outcomes) | OK | `metodologia/nucleo-2/formato/envelope.schema.json` (sucesso, erro_negocio, erro_protocolo, previa) |
| **Divergência contrato v031 ↔ schema normativo** | **FALTA reconciliar** | o contrato não usou o schema (nota_metodo contrato:15-19; D6 contrato:418). Divergências concretas: (i) contrato chama os outcomes de `sucesso`/`erro` (contrato:326,333), o schema fixa `outcome: "ok"`/`"erro"` (`envelope.schema.json:20,76`); (ii) warnings do contrato usam ids `W-VOCAB-ERRO` etc. (contrato:387-407), mas o schema exige `codigo` no pattern `^[a-z][a-z0-9_]*\.[A-Z]...` + `detalhe` obrigatório (`envelope.schema.json:34-47`) — os W-ids não casam com o pattern; (iii) payload de erro do contrato (contrato:337) omite `kind`, `message`, `retryable`, exigidos pelo schema (`envelope.schema.json:73,82-100`) |
| Dados do envelope de sucesso | OK | contrato:327 (pedido_id, numero, numero_pedido_ecommerce, situacao, total_pedido, contato_criado) — todos mapeáveis do read-after-write (`obter-pedido.md:33,42`) |
| next_steps invocáveis com caveat HITL | OK (forma) / PARCIAL (conteúdo) | contrato:329-332 + `envelope.schema.json:50-66`; mas os next_steps de escrita apontam para tarefas ("lançar estoque", "lançar contas") **sem contrato N2 próprio** — "invocável" hoje é nominal, não executável |
| Logging de trajetória (jsonl, flag train, PII) | PARCIAL | regra OK (contrato:427-428); formato das linhas, path do arquivo e política de retenção: FALTA (runtime) |

---

## Consolidação: os gaps concretos

Numerados na ordem em que travam a implementação. "Origem" = onde a lacuna deveria ser fechada.

- **G-E-1 — Superfície do CLI inexistente.** Nome do comando, subcomandos, flags, mapeamento flag→slot, formato de entrada. Origem: N3 (ninguém entrega hoje). Trava: Passo 0.
- **G-E-2 — Protocolo de sessão/continuação inexistente.** Como o agente retoma a FSM entre invocações (id de sessão, flag de retomada, como a disposição HITL volta ao CLI). Origem: N3. Trava: Passos 0, 3, 5.
- **G-E-3 — Scorer de entity resolution + thresholds ausentes.** contrato:311 declara a calibração "fora do contrato" e ela não existe em lugar nenhum; sem t_alto/t_baixo/g e sem função de score, as bandas do contrato:307-310 não executam. Origem: N3 (decisão de design: scorer determinístico por pesos de evidência) ou N2 vNext (prescrever defaults conservadores). Trava: Passo 2.
- **G-E-4 — Persistência não especificada.** Formato/local do estado da FSM, da chave de idempotência e das prévias pendentes. Origem: N3 (runtime). Trava: Passos 3, 7.
- **G-E-5 — Mecanismo de expiração de prévia indefinido.** Regra existe ("stale é recusada"), detecção não. Origem: N3, com apoio do N2 (definir o fingerprint da prévia). Trava: Passo 3.
- **G-E-6 — Reconciliação contrato v031 ↔ envelope.schema.json.** Outcomes (`sucesso` vs `ok`), ids de warning fora do pattern, payload de erro sem `kind`/`retryable`. Origem: N2 (regerar contrato lendo o schema — desfazer D6) ou adaptador no N3. Trava: Passo 8 (e 6: `retryable` é required no schema mas nasce da tabela do contrato).
- **G-E-7 — Política de transporte sem números.** Timeouts, retentativas de protocolo, backoff — L-GLOBAL-3 registrada, W-RATE-LIMIT admite "não ancorado". Origem: N3 (defaults conservadores declarados como decisão) + validação dinâmica futura. Trava: Passo 1.
- **G-E-8 — Tabela kind → exit_code ausente do kit.** Schema referencia "pesquisa D §2" sem trazer a tabela. Origem: N2-formato (incorporar ao schema ou ao contrato). Trava: Passo 6.
- **G-E-9 — Forma serializada do payload de escrita não transcrita no kit.** Modelos dão paths (`itens[].item.*`) e o summary diz form-encoded; o JSON concreto do pedido só existe nas fontes congeladas (fora do ODG). Origem: N1 (transcrever 1 exemplo de request nos modelos de escrita — incluir-contato já o faz, `incluir-contato.md:25`) ou N3 aceitar fontes congeladas como insumo. Trava: Passos 1, 4 (risco baixo: inferível).
- **G-E-10 — Regras operacionais finas ausentes:** varredura de páginas na ER (Passo 1), critério exato da pré-checagem de estoque — saldo vs saldoReservado vs depósito (Passo 3), limite exato de retries ("2–3", contrato:353), geração da chave de idempotência (Passo 7), destino stdout declarado (Passo 6), formato do jsonl de trajetória (Passo 8). Origem: N3 (decisões de implementação a registrar como D-*).
- **G-E-11 — Configuração do CLI (credencial, base URL, defaults) indefinida.** Origem: N3 (runtime/config). Trava: Passo 1.
- **G-E-12 — next_steps "invocáveis" sem alvo.** Lançar estoque/contas não têm contrato N2; o envelope promete comando executável. Origem: N2 (contratos das tarefas adjacentes) ou N3 (downgrade para "descritivo"). Não trava "criar pedido", degrada o envelope.

### O que NÃO é gap (para o N3 não re-especificar)

FSM completa com estado `incerto` e saída obrigatória por busca de conteúdo (contrato:286-300); tabela de erros polissêmica ancorada (contrato:339-351); parser de 2 camadas (contrato:359-363); schema enxuto com neutralizações (contrato:257-281); prévia com conteúdo e budget (contrato:368-381 + schema previa); mecanismo de idempotência emulada (contrato:297-300); estratégia de slots em 5 fontes com vereditos (contrato:67-188); warnings mapeados para lacunas N1 (contrato:386-407); tipos/vocabs/requireds por campo nos modelos N1; arestas com confidence e proveniência (GRAFO.md). **A camada de decisão de negócio está essencialmente completa; o que falta é a camada de máquina (superfície, sessão, persistência, números) e uma reconciliação de formato.**

---

## Implicações para o N3

### Critérios acionáveis (o que a implementação de excelência precisa fazer, derivados desta simulação)

1. Toda decisão que o kit não cobre vira **D-* registrada** (o contrato já dá o padrão: D1–D10) — o N3 precisa do mesmo mecanismo para decisões de implementação (ex.: nº de retries, formato da chave).
2. O CLI implementa a FSM do contrato **como código, não como prompt**: estados, transições e persistência são determinísticos; o modelo/agente nunca decide retry (contrato:353).
3. Toda escrita sai com chave de idempotência gerada e persistida; todo reenvio pós-falha passa pela busca de conteúdo (saída do `incerto`).
4. Erro de negócio sai na quíntupla + `retentar_com` rotulado; erro desconhecido vira `tiny.DESCONHECIDO` → HITL, nunca sucesso/vazio.
5. Gate humano único antes do pivot (cobrindo sub-pivot), prévia ≤400 tokens com proveniência dos inferidos; prévia stale recusada.
6. Envelope validado contra `envelope.schema.json` — exige resolver G-E-6 antes.
7. Entity resolution com bandas; enquanto G-E-3 não fecha, o default seguro é: match só por blocking-key exata, todo o resto → revisão humana (degrada para o comportamento já previsto no contrato:309-310).

### Insumos que a implementação precisa receber

**Do N1 (já entrega — verificado nesta simulação):**
- Nó por endpoint com method/URL completa/risk/idempotent (ex.: `incluir-pedido.md:9-20`).
- Campos request/response com tipo, tamanho, required, vocab, slot, match_role (tabelas dos modelos).
- Metadados: semantics, side_effects, errors com action, constraints, auth (`incluir-pedido.md:136-183`).
- Arestas com confidence e evidence (GRAFO.md) + lacunas consolidadas (LACUNAS.md).
- **A reforçar (G-E-9):** exemplo serializado de request nos modelos de escrita (padrão de `incluir-contato.md:25`).

**Do N2 (já entrega — verificado):**
- Escopo tipado: pivot, sub-pivots, fecho de leituras, escritas fora do kit, estornos (contrato:24-57).
- Slots × 5 fontes com vereditos e lacunas associadas (contrato:67-188).
- Passos classificados (Helland/risco) com pré-condições (contrato:194-252).
- Schema enxuto do payload + fora_do_schema (contrato:257-281).
- FSM com transições condicionadas + idempotência emulada (contrato:286-300).
- Bandas de ER + evidências por entidade + payload de revisão (contrato:305-319).
- Tabela de erros 2 canais com match polissêmico + parser 2 camadas + retries (contrato:333-363).
- Prévia (conteúdo, expiração, proibição de gates em leitura) (contrato:368-381).
- Warnings operativos W-* ↔ L-* e decisões D-* (contrato:386-422).
- Envelope normativo (`envelope.schema.json`) — **após reconciliação (G-E-6)**.

**Do N2 (precisa passar a entregar):**
- Thresholds/scorer de ER ou defaults declarados (G-E-3).
- Tabela kind → exit_code no kit (G-E-8).
- Contratos das tarefas adjacentes para next_steps executáveis, ou downgrade declarado (G-E-12).

**De runtime/N3 (ninguém entrega hoje — especificar):**
- Superfície do CLI: comandos, flags, mapeamento flag→slot (G-E-1).
- Protocolo de sessão: id, retomada, retorno da disposição HITL (G-E-2).
- Persistência: estado FSM, chaves de idempotência, prévias pendentes (G-E-4) + fingerprint de expiração (G-E-5).
- Config: credencial, base URL, defaults (G-E-11).
- Política de transporte numerada: timeouts, retries de protocolo, backoff (G-E-7).
- Decisões finas registradas como D-*: paginação na ER, critério de estoque, geração de chave, stdout, formato do jsonl de trajetória (G-E-10).

**Lacunas da própria API (já registradas no N1, com fallback definido no contrato — não bloqueiam, alimentam warnings):** L-GLOBAL-1/2/3, L-INC-5, L-PSP-4, L-INC-C-3, L-PSPR-3 etc. (`LACUNAS.md`; fallbacks em contrato:339-357,386-407).
