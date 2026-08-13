# Spec N3 v0 — Bloco 05: Transporte HTTP (TAG TRA)

> **Status: v0-rascunho (2026-08-12).** Obedece às decisões globais e ao formato de `metodologia/nucleo-3/spec/00-indice.md`. Cobre INS-31 da matriz de insumos. Fontes: `pesquisa-D-runtime-executor.md` §2 (classificação, backoff, Retry-After, timeouts, idempotência) e `pesquisa-F2-property-fault-injection.md` (d) (record-replay VCR-style) + instruções F2-14/F2-15; ancoragens normativas: `metodologia/nucleo-2/formato/envelope.schema.json` v0.2 (`x-kind-table`, `erro_protocolo`).

## Escopo do bloco

A camada de transporte é a única que fala HTTP. Suas obrigações: classificar toda resposta (ou ausência dela) numa categoria fechada **antes** de qualquer decisão de retry; executar a política de espera (backoff, Retry-After, timeouts); garantir que uma escrita nunca seja reenviada cegamente; e reportar à engine (bloco 06) um resultado estruturado — incluindo o sinal de `incerto` quando não se sabe se a escrita aconteceu. O transporte **não** emite envelope (isso é do emissor no bloco 06), **não** decide recovery de `incerto` (a `busca_conteudo` é da engine), e **não** gera nem persiste chave de idempotência (recebe a chave do ledger do bloco 04).

## Requisitos

### N3-R-TRA-01 — Classificação fechada de resposta mapeada aos kinds do envelope

O transporte DEVE classificar todo outcome de chamada HTTP numa das classes abaixo, mapeadas 1:1 aos kinds normativos da `x-kind-table` do envelope v0.2, antes de qualquer decisão de retry ou de erro:

| Outcome HTTP | Classe | Kind do envelope v0.2 | Retentável | Em escrita |
|---|---|---|---|---|
| 2xx | sucesso de protocolo → entregar ao parser de negócio | — (vira `ok` ou `erro_negocio` no parser de 2 camadas) | n/a | n/a |
| 401/403 | definitiva | `auth` (exit 3) | não | reportar como definitivo |
| 404 | definitiva | `not_found` (exit 4) | não | reportar como definitivo |
| 409 | definitiva | `conflict` (exit 7) | não | reportar como definitivo |
| demais 4xx | definitiva | `validation` (exit 11, via canal negócio/mapa_erros) | não | reportar como definitivo |
| 429 | recusa definitiva com recuo | `rate_limit` (exit 6) | sim, honrando `Retry-After` (N3-R-TRA-05) | retentável (resposta definitiva de recusa — ver N3-R-TRA-02) |
| 5xx | transitória de efeito desconhecido | `unavailable` (exit 9) | sim, com backoff (N3-R-TRA-04) — **só read-only** | `incerto` |
| timeout | sem resposta | `timeout` (exit 5) | sim, com backoff — **só read-only** | `incerto` |
| falha de rede/DNS/conexão | sem resposta ou indeterminada | `unavailable` (exit 9) | sim, com backoff — **só read-only** | `incerto`, salvo prova de não-envio (N3-R-TRA-03) |
| resposta fora do envelope esperado | definitiva | `parse` (exit 10) | não | reportar como definitivo |

origem: INS-31; pesquisa D §2.1 (tabela de classificação da literatura: Webhook Tester, AWS, MDN) + `envelope.schema.json` `x-kind-table` (kinds, exit codes, retryable normativos)
tier: nucleo
verificacao: para cada linha da tabela, um cenário de bancada (mock programático, N3-R-TRA-10) provoca o outcome e a saída classificada é assertada contra kind/exit/retryable esperados; nenhum outcome fora da tabela é admitido (outcome não listado = falha de teste, nunca classificação improvisada).

### N3-R-TRA-02 — Retry cego só para read-only; escrita com falha de protocolo vira `incerto`

O transporte DEVE executar retry local (backoff ou Retry-After) **apenas** para chamadas `classe_risco: read-only` do contrato. Em chamada de escrita (`pivot`/`pivot_proprio`), qualquer falha sem resposta definitiva de recusa (timeout, 5xx, rede indeterminada) DEVE ser reportada à engine como `incerto` — o transporte NÃO DEVE reenviar a escrita por conta própria, em nenhuma hipótese ("never naively retry"). Exceção: 429 e 4xx são respostas definitivas do servidor (a escrita não foi processada); 429 PODE ser retentado honrando N3-R-TRA-05, e 4xx é definitivo.

origem: INS-31; pesquisa D §2.1 (`envelope.schema.json:146`: "Retry cego seguro APENAS para read-only; escrita em protocolo → estado incerto"; Augment — mutações exigem "never naively retry"; Stripe — até 500 pode ter efeito salvo)
tier: nucleo
verificacao: cenário de bancada com escrita + 500/timeout/reset: assertar que nenhum segundo envio ocorre e que o resultado reportado é `incerto`; cenário read-only + mesmas falhas: assertar retentativas até o limite da tabela.

### N3-R-TRA-03 — Pior caso quando o envio é indeterminado

O transporte SÓ PODE classificar uma escrita como "não enviada" (e portanto reenviável sem `incerto`) quando a não-saída for deterministicamente comprovável na camada HTTP (falha de DNS, `connect` recusado antes de qualquer byte). Em qualquer outra condição (reset, timeout, erro após envio parcial), DEVE assumir o pior caso e reportar `incerto`.

origem: pesquisa D §2.1 (a transição `{de: qualquer, para: incerto}` modela "escrita enviada, resposta perdida"; a dúvida é o caso pior de sistemas distribuídos)
tier: nucleo
verificacao: bancada com falhas injetadas em pontos distintos do ciclo de envio (pré-connect, pós-connect, pós-envio): assertar `incerto` em todos, exceto nos comprovadamente pré-envio.

### N3-R-TRA-04 — Backoff exponencial com full jitter, tabela numerada

O retry de read-only DEVE usar backoff exponencial com **full jitter**: `espera = aleatorio(0, min(cap, base × 2^tentativa))`. Tabela inicial (valores de partida declarados — **placeholder calibrável na bancada**, vêm de fonte secundária de vendor, ver L-N3-TRA-2):

| Parâmetro | Valor inicial |
|---|---|
| tentativas máximas (incluindo a primeira) | 3 |
| base | 100 ms |
| cap | 30 s |
| jitter | full (uniforme em `[0, espera_nominal]`) |

Esgotadas as tentativas, o outcome DEVE ser reportado como erro de protocolo com o kind da classe (`timeout`/`unavailable`/`rate_limit`). A tabela DEVE ser dado de configuração do runtime, nunca constante espalhada em código.

origem: INS-31; pesquisa D §2.1 (AWS Architecture Blog — full jitter corta o trabalho pela metade em contenção; defaults de referência 3 tentativas / 100 ms / 30 s via Gravity, vendor secundário; L-D-5 manda calibrar)
tier: nucleo
verificacao: com RNG injetado (N3-R-TRA-08) e sequência 500,500,500 no mock, assertar: número exato de chamadas (= 3), cada espera dentro de `[0, min(cap, base×2^n)]`, e outcome final `unavailable` após esgotamento.

### N3-R-TRA-05 — `Retry-After` vence a política local, com clamp

Em 429 (e 503, quando presente), o transporte DEVE parsear o header `Retry-After` nas duas sintaxes padronizadas — delta em segundos e HTTP-date (exige relógio injetável, N3-R-TRA-08) — e o valor parseado VENCE a espera calculada pelo backoff local. Se o valor pedido exceder o teto local (inicial: o `cap` de N3-R-TRA-04 — decisão inicial do bloco, a validar na bancada), o transporte NÃO DEVE esperar além do teto: esgota e reporta `rate_limit`, levando o valor pedido pelo servidor em `details`. `Retry-After` ausente em 429 → aplica-se o backoff normal.

origem: INS-31; pesquisa D §2.1 (MDN — header padronizado em 429/503; `envelope.schema.json` hint de `erro_protocolo`: "Retry-After do servidor vence política local"; parse das duas sintaxes + clamp)
tier: nucleo
verificacao: casos de bancada: (a) `Retry-After: 2` → espera exata de 2 s (relógio injetado) antes da retentativa; (b) HTTP-date válido → mesmo comportamento; (c) `Retry-After: 3600` → esgotamento imediato com kind `rate_limit` e valor registrado em `details`; (d) header ausente → espera do backoff.

### N3-R-TRA-06 — Timeouts configuráveis: connect, read, total

Toda chamada HTTP DEVE ter timeout — sem timeout não existe o evento que alimenta `incerto` ("make things time out", clig.dev). O transporte DEVE expor três timeouts independentes e configuráveis (config de runtime, bloco 07-CFG): `connect`, `read` e `total` (teto da chamada inteira incluindo retentativas locais). Defaults iniciais (**sem fonte normativa — placeholder calibrável na bancada**, L-N3-TRA-1): connect 5 s, read 30 s, total 60 s.

origem: INS-31; pesquisa D §2.1 (clig.dev — timeouts configuráveis com default razoável; sem timeout não há `TIMEOUT_POS_ESCRITA`) + §2.2 (timeouts por classe de chamada são insumo de runtime)
tier: nucleo
verificacao: mock com delay superior a cada um dos três timeouts, um por vez: assertar classificação `timeout` e aborto dentro do teto; assertar que os três valores são lidos da configuração (override efetivo muda o comportamento).

### N3-R-TRA-07 — Chave de idempotência idêntica em todo reenvio da mesma operação lógica

O transporte DEVE receber a chave de idempotência da operação lógica do ledger (bloco 04, N3-R-PER-xx — `WF-<16 hex>` por run + sufixo por escrita) e enviá-la **inalterada** em todo reenvio da mesma operação — no campo de negócio definido pelo contrato (`idempotencia.chave.campo`) ou em header, quando a API o suportar. O transporte NUNCA gera, regenera ou altera a chave; chave nova só nasce de operação lógica nova, fora desta camada.

origem: pesquisa D §2.1 (Stripe — a chave sobrevive ao retry; chave única por operação lógica, persistida e reusada; quando a API não deduplica, a dedupe é `busca_conteudo` + campo de negócio — bloco 06) + §2.2
tier: nucleo
verificacao: cenário de bancada com retentativa e com resume após crash: assertar que todas as requests observadas no servidor fake da mesma operação lógica carregam byte a byte a mesma chave (histórico gravado pelo harness, bloco 08).

### N3-R-TRA-08 — Transporte atrás de interface injetável (pré-condição do replay determinístico)

A camada de transporte DEVE receber por injeção de dependência: o executor HTTP, o relógio (para `Retry-After` em HTTP-date e medição de timeouts) e o RNG (para o jitter de N3-R-TRA-04). Nenhum acesso direto a rede, relógio de sistema ou aleatoriedade global é permitido nesta camada. É pré-condição do replay determinístico da bancada (DST mínimo: falha determinística é requisito de shrinking confiável e de replay por seed).

origem: F2-3 (parcial — HTTP/relógio/RNG injetados); F2-11 (parcial — todo não-determinismo atrás de interfaces injetáveis); pesquisa D §2.2 (relógio para `Retry-After` é insumo de runtime)
tier: nucleo
verificacao: inspeção estrutural (a camada não referencia clock/RNG/socket globais) + teste: mesma seed de RNG e relógio controlado produzem exatamente a mesma sequência de esperas em dois runs.

### N3-R-TRA-09 — Record-replay do transporte (VCR-style)

Os testes de caminho feliz e de regressão de parsing contra a API real DEVEM usar record-replay estilo VCR (candidato: pytest-recording + vcrpy, ecossistema Python da decisão global 2), com: cassetes versionados e legíveis (respostas descomprimidas, `decode_compressed_response=True`); filtro global de credenciais (`filter_headers`) antes de gravar; `record_mode=none` + bloqueio de rede (`--block-network`) em CI — nenhuma request nova em CI; e procedimento explícito e documentado de regravação (modos `all`/`rewrite`) para absorver drift da API. Requests não-determinísticas (timestamp/UUID no corpo) DEVEM ser normalizadas por matcher custom ou `before_record_request`, nunca contornadas desligando matcher.

origem: F2-14; pesquisa F2 (d) (vcrpy v8.3.0; pytest-recording; armadilhas documentadas: segredos em cassete, matcher quebrado por não-determinismo, drift cassete↔API)
tier: extensao — depende de credencial da API real (bloco 09; funde-se com N3-R-BAN-52 quando promovida). No núcleo, falhas e caminho feliz se testam por mock (N3-R-TRA-10) e mock dirigido pelo ODG (bloco 07).
verificacao: em CI, run com `--record-mode=none --block-network` passa sem rede; varredura de segredo em cassetes falha o build se achar token; regravação segue o procedimento documentado e produz diff revisável (cassete descomprimido).

### N3-R-TRA-10 — Falhas de transporte se testam por mock programático, não por cassete

Timeout, connection-reset e sequências falha→sucesso NÃO são graváveis em cassete (cassete só registra pares request/response que aconteceram — L-F2-2); a matriz de classificação de N3-R-TRA-01, as retentativas de N3-R-TRA-04/05 e os timeouts de N3-R-TRA-06 DEVEM ser exercitados por mock programático: exceção como side effect (falha de transporte) e respostas sequenciais ordenadas (ex.: 500,500→200).

origem: F2-15; pesquisa F2 (d) (responses/OrderedRegistry; respx/side_effect iterável; WireMock para falha de socket real, custo justificado só se necessário)
tier: nucleo
verificacao: toda linha da tabela de N3-R-TRA-01 e todo cenário de retry/timeout deste bloco existe como teste sobre mock programático; nenhum depende de cassete nem de rede.

### N3-R-TRA-11 — Relatório estruturado à engine, incluindo o sinal `incerto`

O transporte DEVE entregar à engine (bloco 06, N3-R-ENG-xx) um resultado estruturado por chamada: classe (N3-R-TRA-01), status/headers relevantes (`Retry-After`), corpo ou exceção de transporte, e — para escrita sem resposta definitiva — o sinal `incerto` (que a engine traduz no evento da FSM, ex.: `TIMEOUT_POS_ESCRITA`). O transporte não decide recovery, não executa `busca_conteudo`, não monta envelope e não escolhe exit code; essas são responsabilidades da engine e do emissor de envelope.

origem: pesquisa D §1.2 (emissor de eventos é insumo de runtime: "o transporte traduz respostas HTTP em eventos da FSM") + §2.1
tier: nucleo
verificacao: contrato de interface testado diretamente: para cada classe de N3-R-TRA-01, o valor entregue à engine tem a forma declarada; um double de engine registra que `incerto` só chega nos casos de N3-R-TRA-02/03.

## Interfaces com outros blocos

- **Bloco 04 (PER):** fornece a chave de idempotência persistida por operação de escrita (consumida por N3-R-TRA-07) e o journal onde o histórico de envios é correlacionado ao run.
- **Bloco 06 (ENG):** consome o resultado classificado e o sinal `incerto` (N3-R-TRA-11); executa `busca_conteudo`, recovery e emissão do envelope. A `x-kind-table` (exit codes, emissão em stderr) é aplicada pelo emissor, não por esta camada.
- **Bloco 07 (CFG/MCK):** fornece credenciais/base URL (N3-R-TRA-06 lê os timeouts da config) e o mock dirigido pelo ODG; a verificação de fidelidade do mock contra cassetes (F2-17) é daquele bloco — este bloco fornece os cassetes (N3-R-TRA-09).
- **Bloco 08 (BAN):** dono dos perfis de execução, seeds/blobs de reprodução e do harness que grava o histórico de requests; este bloco só exige a testabilidade (N3-R-TRA-08/09/10).

## Rastreio de instruções

Fontes com instruções numeradas: pesquisa F2 (F2-1..F2-21). A pesquisa D §2 não numera instruções; seus critérios acionáveis de transporte (item 2 de "Implicações para o N3") foram consumidos em N3-R-TRA-01..07 e 11.

- F2-1 → não consumida aqui: invariantes de sistema da FSM/journal — bloco 08 (BAN).
- F2-2 → não consumida aqui: `RuleBasedStateMachine` com regras de crash/resume — bloco 08.
- F2-3 → **consumida parcialmente em N3-R-TRA-08** (HTTP/relógio/RNG injetáveis); reprodutibilidade de runs (seed, blob, `derandomize` em CI) — bloco 08.
- F2-4 → não consumida aqui: perfis de profundidade de PBT — bloco 08.
- F2-5 → não consumida aqui: oráculo do estado `incerto` (conjunto de explicações) — bloco 08.
- F2-6 → não consumida aqui: failpoints nomeados nas fronteiras journal↔efeito — bloco 04 (PER) / 08.
- F2-7 → não consumida aqui: enumeração exaustiva de crash points — bloco 08.
- F2-8 → não consumida aqui: commit atômico do journal e write-ahead verificado — bloco 04.
- F2-9 → não consumida aqui: servidor fake com dedup + histórico gravado pelo harness — bloco 07 (MCK) / 08.
- F2-10 → não consumida aqui: crash como operação do workload — bloco 08.
- F2-11 → **consumida parcialmente em N3-R-TRA-08** (interface injetável desta camada); a decisão global "DST mínimo, sem simulador de eventos" — bloco 01 (ARQ).
- F2-12 → não consumida aqui: assertions de invariante ligadas em produção — bloco 06 (ENG).
- F2-13 → não consumida aqui: regra cultural bug→teste — bloco 08.
- F2-14 → **N3-R-TRA-09**.
- F2-15 → **N3-R-TRA-10**.
- F2-16 → descartada: stub orientado a fila do mock da bancada τ-style é mock, não transporte — bloco 07 (MCK) / 08 (BAN).
- F2-17 → descartada: verificação de fidelidade do mock contra cassetes é responsabilidade do mock — bloco 07 (MCK); este bloco produz os cassetes (N3-R-TRA-09).
- F2-18 → não consumida aqui: duas camadas de teste da FSM — bloco 08.
- F2-19 → não consumida aqui: modelo-oráculo miniatura da FSM — bloco 08.
- F2-20 → não consumida aqui: replay determinístico do journal (reducer puro) — bloco 04 / 08.
- F2-21 → não consumida aqui: chaves sorteadas de alfabeto pequeno (Bundle) — bloco 08.

## Lacunas

- **L-N3-TRA-1 (números):** defaults concretos de timeout (connect 5 s / read 30 s / total 60 s) não têm fonte normativa em nenhuma pesquisa — valor inicial a calibrar na bancada.
- **L-N3-TRA-2 (números):** a tabela de backoff (3 tentativas, base 100 ms, cap 30 s) vem de fonte secundária de vendor via pesquisa D (L-D-5) — valor inicial a calibrar na bancada.
- **L-N3-TRA-3 (política):** a escada de degradação da pesquisa D §2.1 cita circuit breaker e retry budget percentual (~10% do QPS), sem critério de ativação nem números de fonte primária; fica fora do v0 — registrar como candidato a extensão (bloco 09) quando houver fonte.
- **L-N3-TRA-4 (política):** a cadência de regravação periódica dos cassetes (drift cassete↔API real) não tem fonte — o procedimento é exigido (N3-R-TRA-09), a periodicidade é decisão operacional a definir na bancada.
