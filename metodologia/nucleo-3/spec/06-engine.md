# Bloco 06 — Engine (TAG ENG)

> Spec N3 v0-rascunho. Escopo: controlador da FSM (contrato como dados), avaliador de guardas tipadas, scorer de ER default conservador, executor de `retentar_com`, emissor de envelope validado, consulta ao ledger antes de escrita, tratamento do estado `incerto`. Fontes: pesquisa D §1, F2, F3, contrato N2 v0.3.3 (`tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml`), `envelope.schema.json` v0.2. Matriz: INS-39.
>
> Fronteiras: formato/localização do journal e do ledger são do bloco 04 (PER); classificação de respostas HTTP, backoff e `Retry-After` são do bloco 05 (TRA); exit codes e flags são do bloco 02 (SUP); freeze/disposição HITL são do bloco 03 (SES); mock e suíte de conformidade são dos blocos 07/08. Este bloco consome essas peças por interface, nunca as redefine.

## 1. Controlador FSM (contrato como dados)

**N3-R-ENG-01** — A engine DEVE ser genérica e dirigida pelo contrato: estados (`fsm.estados`), transições com guardas (`fsm.transicoes`), `recuperacao_incerto`, `mapa_erros`, `entity_resolution`, `retry` e `idempotencia` são carregados do YAML do contrato como dados; nenhum estado, transição ou regra de negócio pode estar escrito no código da engine. A mesma engine serve qualquer contrato sem alteração de código.
- origem: D §1.1 ("FSM como dados, não como código espalhado"; tabela gerada do contrato, não à mão); INS-39
- tier: nucleo
- verificacao: executar a engine com o contrato v033 e com um contrato sintético de topologia distinta (estados/transições diferentes); ambos rodam sem mudança de código. Mutação de dado: editar uma transição no YAML muda o comportamento observado sem tocar a engine.

**N3-R-ENG-02** — Na carga do contrato, a engine DEVE validar estruturalmente a FSM e recusar o contrato antes de qualquer execução quando: (a) transição referencia estado não declarado; (b) `quando:` usa guarda fora de `vocabulario_guardas` (vocabulário fechado, nunca prosa); (c) há colisão — a mesma guarda saindo duas vezes do mesmo estado (regra anti-colisão: dois destinos que se distinguem por contexto exigem guarda nova no vocabulário, não `nota` em prosa).
- origem: contrato v033:535-539 (guardas tipadas, vocabulário fechado); SKILL projetar-workflow-agent-first, Passada 1 item 4 (regra anti-colisão); matriz §3.3 (INS-16 entregue)
- tier: nucleo
- verificacao: três fixtures de contrato inválido (estado não declarado; guarda fora do vocabulário; par (estado, guarda) duplicado) → carga falha com erro que nomeia o elemento violador; nenhum run é iniciado.

**N3-R-ENG-03** — Evento sem transição declarada no estado atual DEVE ser tratado como erro de programação, não como comportamento: a engine aborta com erro `kind: internal` (x-kind-table, exit 1) e journal íntegro; é proibido ignorar o evento ou escolher transição por heurística.
- origem: D §1.1 ("transição não declarada = erro de programação, não comportamento")
- tier: nucleo
- verificacao: injetar `escrita_confirmada` em `coletando` → aborto com `internal`, nenhuma transição registrada, estado persistido inalterado.

## 2. Avaliador de guardas tipadas

**N3-R-ENG-04** — A engine DEVE implementar o vocabulário fechado de guardas do N2 v0.3.3 — `humano_confirmou, humano_rejeitou, slots_completos, escrita_confirmada, timeout_sem_resposta, busca_encontrou, busca_vazia, busca_inconclusiva` — como predicados determinísticos sobre o contexto de runtime (slots, disposição HITL, classificação do transporte, outcome da busca de conteúdo). A avaliação é função pura do contexto: mesmo contexto, mesmo veredito.
- origem: contrato v033:538; SKILL Passada 1 item 4; D §1.2 (item 22 — interpretador de guardas)
- tier: nucleo
- verificacao: property test por guarda: para contextos gerados, avaliação repetida N vezes produz o mesmo veredito; cada guarda tem ao menos um caso verdadeiro e um falso.

**N3-R-ENG-05** — A engine DEVE distinguir `busca_vazia` de `busca_inconclusiva`: `busca_inconclusiva` é levantada quando o pivot não tem `busca_conteudo` modelada em `recuperacao_incerto` (ex.: P10/P11 — escala HITL, D-5); `busca_vazia` só quando a busca modelada executou e retornou zero resultados. A confusão entre as duas é a regressão que a emenda v0.3.3 matou — a engine não pode reintroduzi-la.
- origem: contrato v033:567 (nota da emenda), contrato v033:893 (D-5); SKILL Passada 1 item 4
- tier: nucleo
- verificacao: (a) timeout pós-envio em pivot sem busca modelada → transição `incerto → aguardando_hitl`, zero reenvio; (b) timeout em pivot com busca (P8) e busca retornando zero → `incerto → executando` com reenvio; (c) em nenhum cenário um pivot sem busca modelada toma o ramo `busca_vazia`.

**N3-R-ENG-06** — A engine DEVE derivar os eventos da FSM da classificação do transporte (bloco 05, N3-R-TRA-xx) combinada à classe Helland do passo: falha de protocolo após envio em passo `pivot`/`pivot_proprio` ⇒ guarda `timeout_sem_resposta` (→ `incerto`); em passo `retriable` ⇒ retentativa do transporte sem transição de estado; erro de negócio (canal 2) ⇒ classificação via `mapa_erros` (N3-R-ENG-11).
- origem: D §1.2 (helland decide retry cego vs `incerto`); contrato v033 (`helland` por passo); envelope.schema.json x-kind-table `timeout` ("escrita → estado `incerto`")
- tier: nucleo
- verificacao: timeout injetado em leitura (P1) → estado inalterado, retentativa do transporte; mesmo timeout em escrita (P8) → estado `incerto` persistido.

## 3. Estado `incerto`: busca de conteúdo antes de reescrever

**N3-R-ENG-07** — A saída de `incerto` DEVE passar obrigatoriamente por busca de conteúdo: é proibido reenvio cego de escrita. A engine executa a `busca_conteudo` do pivot (endpoint + parâmetro blocking-key declarados em `recuperacao_incerto`, valor = chave `WF-<16 hex>` do run) e aplica as regras do contrato: `busca_encontrou` → adota o id encontrado e segue para `verificado`; `busca_vazia` → reenvia a escrita com a MESMA chave; `busca_inconclusiva` → escala HITL (bloco 03).
- origem: contrato v033:553-567, 570-578; D §1.1 ("nunca reenviar escrita cegamente")
- tier: nucleo
- verificacao: sobre mock com dedup: (a) registro presente → engine adota o id, nenhuma escrita reenviada; (b) registro ausente → exatamente um reenvio, cuja request carrega a mesma chave do envio original; (c) pivot sem busca modelada → HITL, nenhum reenvio.

**N3-R-ENG-08** — No resume, a engine DEVE reidratar o estado da FSM do journal (bloco 04) e observar a regra "invocations recomeçam, ações não": efeitos já confirmados (registrados no journal) nunca reexecutam; chamadas HTTP não confirmadas são refeitas como invocations do estado reidratado.
- origem: D §1.1 (Stately, Persistence — ações não reexecutam, invocations recomeçam)
- tier: nucleo
- verificacao: crash após P8 confirmado e antes de P9 → resume não reenvia P8 (mock registra 1 efeito) e executa P9; o estado reidratado é sempre um estado declarado da FSM.

## 4. Ledger e chave de idempotência

**N3-R-ENG-09** — Antes de enviar qualquer escrita (passo `pivot` ou `pivot_proprio`), a engine DEVE consultar o ledger de idempotência (bloco 04, N3-R-PER-xx) pela chave da operação — `WF-<16 hex>` do run + sufixo por escrita (decisão global 3 do índice). Se o ledger registra efeito confirmado para a chave, a engine NÃO reenvia: recupera o resultado pela busca de conteúdo (N3-R-ENG-07) e prossegue.
- origem: decisão global 3 (00-indice.md); INS-39; contrato v033:863 (reenvio sempre com a mesma chave após busca)
- tier: nucleo
- verificacao: crash entre envio confirmado e commit do journal → resume consulta o ledger, não reenvia, e o mock registra no máximo 1 efeito por chave (invariante `sem_dupla_escrita`, F2).

**N3-R-ENG-10** — A chave de idempotência DEVE seguir a regra v0.3.3: formato `WF-<16 hex>` (UUIDv4 truncado, pattern `^WF-[0-9a-f]{16}$`), gerada UMA vez por run no primeiro passo de escrita, persistida no journal, reutilizada em TODA retentativa do mesmo run e NUNCA reutilizada entre runs.
- origem: contrato v033:856-861; envelope.schema.json `$defs/plano.chave_idempotencia`; SKILL Passada 1 item 4
- tier: nucleo
- verificacao: property test sobre sequências crash→resume: a chave é idêntica antes/depois de qualquer resume do run (invariante `chave_unica_por_run`, F2); dois runs distintos produzem chaves distintas que casam o pattern.

## 5. Scorer de ER (default conservador)

**N3-R-ENG-11** — O scorer de ER DEVE implementar o default conservador v0.3.3: banda `auto_aceita` SÓ com match exato de blocking-key única — exatamente 1 candidato e zero alternativos; todo o resto (match parcial, múltiplos candidatos, ausência de blocking-key) → `revisao_humana`; zero resultados documentado como erro → banda `rejeita` com outcome `vazio-significativo`. Sem thresholds numéricos enquanto `entity_resolution.calibracao.status = bancada` (Platt scaling é bancada futura, não número inventado).
- origem: contrato v033:599-607, 634-637; SKILL Passada 1 item 5; matriz §3.3 (INS-14 entregue)
- tier: nucleo
- verificacao: fixtures por ponto de aplicação (cliente P1, produto P3): 1 candidato por blocking-key exata → auto; 2 candidatos → revisão; 1 candidato por match parcial sem blocking-key → revisão; zero resultados com cod 20 → `vazio-significativo`.

**N3-R-ENG-12** — O scorer DEVE aplicar, antes da decisão de banda, os pós-filtros e vetos declarados no contrato: pós-filtro de igualdade exata de `codigo` no CLI para produto (D-1 — só o pós-filtro exato habilita `auto_aceita`); veto de auto-aceitação de registro `Excluido` (desempate por `situacao`); match na variação quando `tipoVariacao=P` (nunca no pai). A forma executável dessas regras é lacuna de formato (L-N3-ENG-1): a engine implementa as três regras do contrato v033 e recusa silenciosamente qualquer generalização não tipada.
- origem: contrato v033:609-624, 889 (D-1)
- tier: nucleo
- verificacao: candidato único com `situacao=Excluido` → revisão humana (nunca auto); SKU que casa só por busca parcial sem pós-filtro exato → revisão; produto `tipoVariacao=P` → match cobrado na variação, auto-aceitação no pai é impossível.

## 6. Executor de `retentar_com`

**N3-R-ENG-13** — Erros de negócio (canal 2) DEVEM ser classificados pelo `mapa_erros` carregado como dados, resolvendo código polissêmico por (endpoint, `codigo_api`, `padrao_mensagem`). Erro sem entrada correspondente DEVE mapear para `generico.ERRO_NAO_MAPEADO` (`kind: internal`, `retentar_com: null`) e escalar HITL com `codigo_api` e mensagem opaca anexados em `details` — nunca descarte silencioso.
- origem: contrato v033:757-830 (incl. linha de fallback); D §1.2 (mapa_erros alimenta a transição)
- tier: nucleo
- verificacao: fixtures de resposta: cod 30 "já existe" em pedidos.incluir → `pedido.DUPLICADO`/`conflict`; cod 30 "sem estoque" → `pedido.ESTOQUE_INSUFICIENTE`/`validation`; mensagem fora de padrão → `generico.ERRO_NAO_MAPEADO` com `details` preenchidos.

**N3-R-ENG-14** — O executor de `retentar_com` DEVE seguir a aplicabilidade rotulada: `machine_applicable` → aplica o patch e retenta automaticamente, dentro do budget do contrato ("2–3 tentativas com correção; esgotou → HITL"); `needs_confirmation` → congela e emite para HITL, nunca aplica; `retentar_com: null` → nunca retenta, segue a `acao` declarada no mapa. Patch com placeholder não resolvível deterministicamente (ex.: `<novo valor confirmado>`) DEVE ser tratado como `needs_confirmation`, independentemente do rótulo. Toda retentativa que altera slot (troca de candidato, campo novo) invalida a prévia: `plano_hash` novo, aprovação anterior sem efeito.
- origem: contrato v033:666-670 (retry/budget), 767-805 (patches), 850 (expiração); envelope.schema.json:123-141 (`retentar_com`); D §2.2
- tier: nucleo
- verificacao: `CLIENTE_NAO_ENCONTRADO` (machine_applicable) → patch executado e 1 retentativa automática; `ESTOQUE_INSUFICIENTE` (needs_confirmation) → zero retentativa automática; budget esgotado → HITL; retentativa com troca de candidato → `plano_hash` distinto do emitido na prévia anterior; `DUPLICADO` (null) → nenhuma retentativa, ação "obter o pedido existente".

## 7. Emissor de envelope (gate de runtime)

**N3-R-ENG-15** — TODA saída do CLI DEVE passar por validação contra `envelope.schema.json` v0.2 antes de ser emitida, em qualquer outcome do `oneOf` (`ok`, `erro`, `previa`, `dry_run`, `erro_protocolo`). O validador DEVE ser compilado uma única vez na inicialização e reusado em toda emissão. Falha de validação é bug interno: a engine aborta com erro `kind: internal` em vez de emitir envelope inválido — envelope fora do schema nunca chega ao consumidor.
- origem: INS-39; envelope.schema.json v0.2; SKILL gate de envelope (causa-raiz D6); decisão global 6 (gate binário "envelope válido em 100% das saídas")
- tier: nucleo
- verificacao: property test — envelopes gerados em cenários aleatórios validam 100%; mutante que omite campo obrigatório é barrado pelo gate (nenhum envelope inválido observável); custo de validação por emissão sem recompilação (instrumentação de init).

**N3-R-ENG-16** — O emissor DEVE rotear os outcomes conforme a x-kind-table normativa: `ok`/`previa`/`dry_run` saem no stdout com exit 0; envelopes de erro saem em uma linha JSON na última linha do stderr; `retryable` é declarado pela tabela do CLI, nunca inferido de mensagem. Os exit codes por kind são superfície (bloco 02, N3-R-SUP-xx) — a engine os consome da tabela, não os redefine.
- origem: envelope.schema.json:13-28 (x-kind-table, descrição normativa de canais)
- tier: nucleo
- verificacao: por outcome: stdout/stderr e exit code conferem a tabela; stderr de erro é JSON parseável de uma linha na última linha; `retryable` de cada kind igual ao da tabela.

## 8. Determinismo, invariantes e instrumentação

**N3-R-ENG-17** — Todo não-determinismo da engine DEVE entrar por dependência injetada: relógio, gerador de UUID (origem da chave `WF-`), HTTP e filesystem. A engine não lê relógio, rede ou variáveis de ambiente diretamente nos caminhos de decisão. (Face runtime do "DST mínimo"; o driver determinístico e os perfis de seed são do bloco 08.)
- origem: F2 instrução 11 (DST mínimo), F2 instrução 3 (determinismo pré-requisito de shrinking)
- tier: nucleo
- verificacao: dois runs com as mesmas dependências fake (relógio fixo, UUID sequencial, HTTP roteirizado) produzem journal e envelopes idênticos; auditoria de código: nenhuma chamada a relógio/rede fora das interfaces injetadas.

**N3-R-ENG-18** — A engine DEVE manter assertions de invariante ligadas também em produção ("melhor parar do que operar em estado incorreto"), checadas a cada transição: (i) estado atual ∈ estados declarados; (ii) (estado, guarda) tem transição declarada; (iii) write-ahead — nenhum efeito de escrita externo ocorre sem a transição precedente já persistida no journal (bloco 04). Violação aborta com `internal` antes de qualquer efeito adicional.
- origem: F2 instrução 12 (TigerBeetle), F2 instrução 1 (catálogo de invariantes), F2 instrução 8 (ordenação write-ahead)
- tier: nucleo
- verificacao: fault injection corrompendo o estado interno → aborto antes de efeito; wrapper de I/O da bancada (bloco 08) confirma que toda escrita HTTP de pivot tem transição precedente no journal, em 100% das sequências geradas.

**N3-R-ENG-19** — A engine DEVE expor failpoints nomeados nas fronteiras decisão↔efeito — mínimo: `before_journal_commit`, `after_journal_commit`, `after_http_send`, `before_journal_fsync` — ativados por variável de ambiente, com ação de crash via `os._exit()` (emula SIGKILL por não executar `finally`/`atexit`) e custo zero quando desligados.
- origem: F2 instrução 6 (fail-rs; SQLite crash testing; `os._exit` vs exceção)
- tier: nucleo
- verificacao: cada failpoint ativado por env var mata o processo no ponto nomeado (observável pelo estado do journal + efeitos no mock); sem a env var, nenhum comportamento se altera (diff de journal/envelope contra run sem failpoints = vazio).

**N3-R-ENG-20** — A engine DEVE entregar ao journal (bloco 04) um registro por transição executada — (estado_origem, guarda, estado_destino, referência ao passo) — suficiente para (a) a bancada medir cobertura da FSM como grafo (0-Switch/1-Switch) e (b) reconstruir o estado final por replay puro do journal.
- origem: F3-R-02 (cobertura da FSM como grafo — exige instrumentação na engine); F2 instrução 20 (replay determinístico estilo Temporal)
- tier: nucleo
- verificacao: o journal de um run lista todas as transições com guarda; `reduce(replay(journal)) == estado_final(journal)` vale para todo journal gerado (property); a bancada (bloco 08) confirma que toda aresta do contrato é exercitável a partir desses registros.

---

## Rastreio de instruções

**Pesquisa D §1** (sem numeração F# — critério acionável 1, "FSM", de "Implicações para o N3"): consumida integralmente — FSM como dados (ENG-01), eventos tipados e transição não declarada = erro (ENG-02/03), `incerto` nunca sai sem `busca_conteudo` (ENG-05/07), invocations recomeçam/ações não (ENG-08), insumos N1/N2 enumerados em §1.2 (ENG-01/06/13). Lacuna de formato L-D-1 (guardas em prosa) está resolvida no N2 v0.3.3 — o que era lacuna virou contrato (vocabulário fechado); a herdeira é L-N3-ENG-1 (evidências de ER ainda em prosa).

**Pesquisa F2** (instruções 1–21):

| Instrução | Destino |
|---|---|
| F2-1 (invariantes de sistema) | parcial: ENG-18 (face runtime, assertions); face suíte `@invariant` → bloco 08 (BAN) |
| F2-2 (RuleBasedStateMachine) | descartada neste bloco: suíte de testes, escopo do bloco 08 |
| F2-3 (determinismo/injeção, seed) | parcial: ENG-17 (injeção); logging de seed/blob → bloco 08 |
| F2-4 (perfis de profundidade) | descartada neste bloco: escopo do bloco 08 |
| F2-5 (oráculo de `incerto` por explicações) | descartada neste bloco: oráculo de teste, escopo do bloco 08 |
| F2-6 (failpoints nomeados) | ENG-19 |
| F2-7 (enumeração de crash points) | descartada neste bloco: harness, escopo do bloco 08 |
| F2-8 (commit atômico + write-ahead) | parcial: ENG-18 (invariante de ordenação na engine); protocolo temp+fsync+rename → bloco 04 (PER); wrapper verificador → bloco 08 |
| F2-9 (fake com dedup; histórico externo) | descartada neste bloco: mock → bloco 07 (MCK); harness/checker → bloco 08 |
| F2-10 (crash como operação do workload) | descartada neste bloco: driver de teste, escopo do bloco 08 |
| F2-11 (DST mínimo, sem simulador) | parcial: ENG-17 (injeção de dependências); decisão "sem simulador" e driver → blocos 01/08 |
| F2-12 (assertions ligadas em produção) | ENG-18 |
| F2-13 (bug vira teste antes da correção) | descartada neste bloco: regra de processo da bancada, escopo do bloco 08 |
| F2-14 (record-replay VCR) | descartada neste bloco: escopo do bloco 08 |
| F2-15 (mock programático p/ retry) | descartada neste bloco: escopo do bloco 08 (com 05/TRA como consumidor) |
| F2-16 (stub de fila estilo botocore) | descartada neste bloco: mock da bancada, escopo do bloco 07 (MCK) |
| F2-17 (fidelidade mock × cassetes) | descartada neste bloco: escopo dos blocos 07/08 |
| F2-18 (duas camadas: grafo + stateful) | parcial: ENG-20 (instrumentação que a camada estrutural consome); as camadas em si → bloco 08 |
| F2-19 (modelo-oráculo miniatura) | descartada neste bloco: artefato de teste, escopo do bloco 08 |
| F2-20 (replay determinístico do journal) | parcial: ENG-20 (registro de transição que viabiliza o replay); a propriedade de teste → bloco 08; formato do journal → bloco 04 |
| F2-21 (colisões de chave por alfabeto pequeno) | descartada neste bloco: estratégia de geração, escopo do bloco 08 |

**Pesquisa F3** (F3-R-01 a F3-R-12): frente de régua de certificação — escopo do bloco 08 (BAN), exceto as implicações de instrumentação na engine:

| Instrução | Destino |
|---|---|
| F3-R-01 (cobertura branch 100% na camada de decisão) | descartada neste bloco: régua de suíte, escopo do bloco 08 (a "camada de decisão" alvo inclui esta engine) |
| F3-R-02 (cobertura da FSM como grafo) | parcial: ENG-20 (instrumentação na engine); medição e critério → bloco 08 |
| F3-R-03 (proibição de all-paths) | descartada neste bloco: disciplina de relatório, escopo do bloco 08 |
| F3-R-04 (mutação triada no escopo de decisão) | descartada neste bloco: escopo do bloco 08 (engine está no escopo de mutação) |
| F3-R-05 (proibição de change-detector) | descartada neste bloco: disciplina de revisão, escopo do bloco 08 |
| F3-R-06 (envelope roundtrip property) | parcial: ENG-15 (gate de runtime que a property exercita); a property em si → bloco 08 |
| F3-R-07 (stateful crash→resume) | descartada neste bloco: escopo do bloco 08 |
| F3-R-08 (regressão fixada, CI determinístico) | descartada neste bloco: escopo do bloco 08 |
| F3-R-09 (fuzzing das fronteiras de parsing) | descartada neste bloco: parsers alvo são dos blocos 04/05; régua → bloco 08 |
| F3-R-10 (suite metamórfica MR-1..5) | descartada neste bloco: escopo do bloco 08 (MR-4/MR-5 exercitam ENG-15/18/19) |
| F3-R-11 (oráculo ausente vira MR ou lacuna) | descartada neste bloco: disciplina da bancada, escopo do bloco 08 |
| F3-R-12 (certificação por conjunção) | descartada neste bloco: rubrica, escopo do bloco 08 |

Nenhuma instrução das fontes ficou sem destino.

---

## Lacunas

- **L-N3-ENG-1 (formato):** `entity_resolution.evidencias.<dominio>.regras` e `ambiguidade.regra` são prosa no contrato v033 (desempate por `situacao`, gap top1−top2, pós-filtro D-1). A engine implementa as regras concretas do contrato vigente por convenção (ENG-12); a tipagem das regras de evidência é pendência de formato do N2 — mesma natureza da L-D-1, que as guardas já resolveram.
- **L-N3-ENG-2 (formato):** a executabilidade de `retentar_com.patch` não é tipada — placeholders (`<nome>`, `<novo valor confirmado>`) e a `regra` em prosa do cod 31 (contrato v033:794-795) deixam ao runtime decidir o que é `machine_applicable` de fato. Política inicial declarada em ENG-14 (placeholder não resolvível → `needs_confirmation`); a tipagem é candidata a vNext do N2.
- **L-N3-ENG-3 (design):** o formato do sufixo por escrita da chave de idempotência (decisão global 3 — `WF-<16 hex>` por run + sufixo por sub-pivot) não está definido em nenhum artefato; valor inicial a definir com o bloco 04 e calibrar na bancada.
- **L-N3-ENG-4 (comportamento):** o contrato não declara o que acontece quando a própria `busca_conteudo` falha em protocolo dentro de `incerto` (timeout na busca). Política inicial a validar na bancada: a busca é read-only, segue o retry do transporte (bloco 05); esgotado o retry, o run permanece em `incerto` e escala HITL — nunca reenvio sem busca concluída.
- **L-N3-ENG-5 (números):** o budget "2–3 tentativas com correção" (contrato v033:668) é faixa, não inteiro; a engine precisa de um número concreto — valor inicial a calibrar na bancada (herda L-D-5/INS-22, cuja parte de backoff é do bloco 05).

---

## Interfaces assumidas com outros blocos

- **Bloco 04 (PER):** journal (checkpoint por transição, formato, lock) e ledger de idempotência consultado em ENG-09; registros de transição de ENG-20 são persistidos lá. Este bloco não define formato nem localização.
- **Bloco 05 (TRA):** classificação de resposta (2xx/429/5xx/4xx/timeout), backoff/jitter, `Retry-After`, timeouts. ENG-06 consome a classificação como evento; a engine não classifica HTTP.
- **Bloco 03 (SES):** freeze em `aguardando_hitl`, recebimento da disposição (`confirmar|corrigir|trocar-candidato|cancelar`) e validação do `plano_hash` na aprovação. A engine emite o evento e consome a disposição; o canal é do SES.
- **Bloco 02 (SUP):** exit codes por kind (x-kind-table), flags (`--yes`, `--dry-run`, `--resume`). ENG-16 referencia, não redefine.
- **Bloco 07 (MCK):** servidor fake com dedup por chave — pré-condição das verificações de ENG-07/09/10.
- **Bloco 08 (BAN):** consome ENG-17..20 (injeção, assertions, failpoints, registros de transição) como superfície de teste; detém todas as instruções F2/F3 de suíte remetidas no rastreio.
