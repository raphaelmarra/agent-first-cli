# Pesquisa F2 — Property-based testing, fault injection e replay determinístico

**Data:** 2026-08-12
**Frente:** F2 do estudo pré-N3, dentro da Pesquisa F ("como garantir, profissionalmente e de forma saturada, que o CLI do N3 foi corretamente implementado?")
**Método:** pesquisa web (fontes acessadas de fato, citadas inline) + ancoragem nos artefatos locais do projeto (contrato N2 v0.3.3, envelope v0.2, journal/FSM do runtime).
**Escopo:** cinco perguntas — (a) property-based testing (Hypothesis, fast-check) aplicado a FSM persistida; (b) fault injection / crash testing em processos CLI; (c) deterministic simulation testing (FoundationDB, TigerBeetle) e versão mínima para CLI pequeno; (d) record-replay de transporte HTTP (padrão VCR); (e) model-based testing (stateful testing do Hypothesis) como ponte FSM→testes.
**Formato-espelho:** `pesquisa-D-runtime-executor.md` (mesma data, mesma pasta).

---

## 0. Ponto de partida ancorado

O que esta frente precisa verificar já está declarado como política nos artefatos N2 — falta a engenharia de teste:

- **Regra write-ahead do journal:** `idempotencia.chave.geracao` — "UMA vez por run, no primeiro passo de escrita; persistida no journal; reutilizada em TODA retentativa do mesmo run; NUNCA reutilizada entre runs" (`tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml:859`). Isso é uma invariante de sistema, não um caso de teste: vale para qualquer interleaving de crash/resume.
- **FSM declarada em dados** com estado `incerto` e saída obrigatória por busca de conteúdo: `executando → incerto (timeout_sem_resposta)`, `incerto → verificado (busca_encontrou)`, `incerto → executando (busca_vazia, reenvia com a MESMA chave)`, `incerto → aguardando_hitl (busca_inconclusiva)` (contrato linhas 537–567). A guarda `busca_inconclusiva` nasceu de auditoria justamente porque a FSM era não-determinística — a bancada precisa impedir regressão desse tipo.
- **Dupla escrita é o acidente fatal:** `incerto` em `lancar-estoque`/`lancar-contas` escala direto para HITL porque "reenvio cego arrisca dupla baixa/duplo título" (contrato linha 595; D-5, linha 893). O teste mais caro da bancada é provar que nenhuma sequência de crash/resume/timeout produz duas escritas com efeito duplo.
- **Bancada τ-style com mock de API** já é direção consolidada (`memory-bank/activeContext.md:20,29` — INS-40..42 da matriz; "bancada τ-style com mock dirigido pelo ODG").

Conclusão de partida: o objeto sob teste é uma FSM persistida com efeitos externos idempotentes-emulados. A literatura tem um repertório maduro e diretamente transferível — property-based testing, stateful/model-based testing, crash-state enumeration (SQLite, CrashMonkey), fault injection por failpoints, e record-replay de HTTP — mas **nenhuma fonte trata especificamente de CLI single-process com journal JSON**; a frente registra onde a transferência é direta e onde é adaptação nossa (lacunas ao final).

---

## (a) Property-based testing aplicado a FSM persistida

### O que a literatura responde

**PBT testa propriedades (fórmulas universalmente quantificadas), não exemplos — e encolhe contra-exemplos automaticamente.** Origem: QuickCheck (Claessen & Hughes, ICFP 2000); Hypothesis é a implementação de referência em Python, fast-check o equivalente em JS/TS. O ciclo documentado: gerar entradas aleatórias, checar a propriedade; na falha, *shrink* até o caso mínimo — "akin to delta-debugging" ([Mysteries of Dropbox](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf), [Hypothesis — Stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html)). Para o CLI, a unidade de teste deixa de ser "cenário feliz/triste" e passa a ser "propriedade que vale para qualquer sequência de operações + crashes".

**Invariantes de FSM se expressam nativamente como `@invariant()`, checado após cada regra executada.** O Hypothesis roda funções `@invariant()` depois de cada regra, em qualquer sequência gerada; aceitam `precondition()`; não acessam `Bundle`s — estado relevante vai em atributos da instância ([Hypothesis — Stateful tests, seção Invariants](https://hypothesis.readthedocs.io/en/latest/stateful.html)). Catálogo de invariantes derivadas 1:1 das regras do contrato N2:
- `estado_declarado`: `journal["estado"] ∈ estados declarados da FSM` (lido do disco a cada passo, não de cache em memória).
- `transicoes_validas`: todo par `(estado_anterior, estado_atual)` do journal ∈ arestas declaradas — diretamente inspirado na auditoria que pegou a FSM não-determinística antes da emenda `busca_inconclusiva`.
- `write_ahead`: nenhum efeito HTTP registrado sem entrada de transição precedente no journal (ordenação journal-antes-do-efeito — contrato linha 859).
- `chave_unica_por_run`: uma chave `WF-<16 hex>` por run, reusada em toda retentativa, nunca reusada entre runs (contrato linha 859).
- `sem_dupla_escrita`: para cada chave, no máximo 1 efeito observado no servidor fake — a propriedade que protege contra "dupla baixa/duplo título" (contrato linha 595).

**A literatura de crash-consistency valida exatamente essas propriedades.** A linha Wisconsin (ALICE, Pillai et al., OSDI'14) formalizou crash consistency como "manter invariantes através de crash" com a metodologia: construir os estados de crash possíveis, rodar a recuperação sobre cada um, checar o resultado ([ALICE](https://research.cs.wisc.edu/wind/Publications/alc-queue15.pdf)); CrashMonkey (OSDI'18) reduziu a teste black-box *bounded* explorando subconjuntos e permutações de operações entre pontos de persistência ([paper](https://www.cs.utexas.edu/~vijay/papers/osdi18-crashmonkey.pdf)); CCFS (FAST'17) descreve explicitamente ALICE como "model-based testing strategy" para aplicações ([CCFS](https://research.cs.wisc.edu/wind/Publications/ccfs-tos17.pdf)). "Resume após crash nunca duplica escrita idempotente" é, formalmente, uma propriedade de crash consistency de aplicação.

**O estado `incerto` tem técnica nomeada em PBT: "observed events" vs "conjectured events".** O paper do Dropbox trata sistemas black-box não-determinísticos construindo *explicações* — intercalações de eventos conjecturados (ações ocultas) com observados — e aceita o teste se **alguma** explicação é válida na FSM de referência; provam que o número de explicações é finito e a validade decidível ([Mysteries of Dropbox, §III–IV](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf)). Aplicação direta ao `incerto` ("escrita enviada, resposta perdida"): o oráculo não afirma se a escrita aconteceu — mantém o conjunto de estados possíveis e verifica que o resume (busca de conteúdo → reenvio com a mesma chave) é válido em alguma explicação.

**Shrinking só funciona bem se a falha for determinística.** O shrinking do Hypothesis é integrado à geração (preserva invariantes dos geradores por construção — [MacIver, integrated shrinking](https://hypothesis.works/articles/integrated-shrinking/); teoria em MacIver & Donaldson, ECOOP 2020) e imprime o contra-exemplo stateful como um **programa Python mínimo copiável**. O Dropbox, lidando com não-determinismo real, precisou re-rodar cada teste 20× durante o shrinking para evitar falsos negativos que produziriam contra-exemplos não-mínimos ([Mysteries of Dropbox, §VI](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf)). Consequência: HTTP, clock e UUID **mockados/injetados** nos testes stateful — falha determinística é pré-requisito de shrinking bom, e é o mesmo requisito do DST mínimo (seção c).

**Números e reprodutibilidade têm knobs oficiais.** Defaults: `max_examples=100`, `stateful_step_count=50` (até 5.000 transições por run); a própria doc avisa que o default "may miss uncommon bugs" e sugere dezenas de milhares de exemplos para varredura profunda; reprodução via `@seed(x)`/`--hypothesis-seed`, `derandomize=True` no perfil `ci` (automático quando `CI` existe), `@reproduce_failure(version, blob)` para o caso exato (impresso com `print_blob=True`, default em CI), e database de exemplos (`.hypothesis/examples`) que re-executa falhas anteriores em `Phase.reuse` ([Hypothesis — settings](https://hypothesis.readthedocs.io/en/latest/settings.html), [database](https://hypothesis.readthedocs.io/en/latest/database.html)). Receita para o N3: perfil local rápido (100×50), perfil nightly pesado (1000+ exemplos, 100 passos), CI com `derandomize` + `print_blob`; falha em CI vira blob colado num `@reproduce_failure` local, depois `@example` permanente se for regressão real.

### Implicações para a bancada N3

1. As cinco invariantes acima viram `@invariant()` num `RuleBasedStateMachine` — são o núcleo da suíte de propriedades.
2. Regras `crash()` (mata em ponto arbitrário) e `resume()` (relê o journal do disco) intercaláveis com as regras de negócio — o Hypothesis explora as intercalações que nenhum roteiro manual cobriria.
3. Falhas 100% determinísticas (HTTP/clock/UUID injetados) para shrinking confiável; seed + blob registrados em todo run.
4. Três perfis de execução (local/CI/nightly) com números documentados, database de exemplos versionada.

---

## (b) Fault injection / crash testing em processos CLI

### O que a literatura responde

**Não existe "chaos monkey para processo único" — o padrão documentado é o laço de enumeração de crash points, não amostragem aleatória.** O modelo de referência é o crash testing do SQLite: o harness spawna um processo filho que executa a operação e crasha no meio de uma escrita; o pai depois verifica que a operação "ou completou ou foi totalmente revertida". O TH3 faz o dual: snapshot do estado após N operações de I/O, injeta dano característico de power loss, e **avança o ponto do snapshot a cada iteração até a operação completar — enumeração exaustiva de pontos de crash** ([How SQLite Is Tested — §3.3 Crash Testing](https://sqlite.org/testing.html)). Para o CLI, cujo "crash state" é um arquivo JSON por run, a enumeração é trivial: os crash points são as fronteiras entre passos da FSM (mais a variante de journal truncado/corrompido).

**O laço canônico roda duas vezes: falha única e falha permanente.** O SQLite aplica o mesmo laço "falhe na N-ésima operação, incremente até passar" a OOM e erros de I/O, e o repete na variante de falha permanente — que pega **crash-durante-recuperação** (a recuperação que ela mesma falha, "compound failure") ([sqlite.org/testing.html §3.1–3.4](https://sqlite.org/testing.html)). Tradução: a bancada deve testar crash→resume, crash→resume→crash-no-resume→resume, e erro HTTP persistente no passo reexecutado.

**CrashMonkey/ACE (OSDI'18): crash state = prefixo persistido; enumerar prefixos, não adivinhar.** O sistema gera todos os crash states legais (todo prefixo do workload persistido, com reordenações permitidas pelo modelo de persistência), reinicia de cada um e checa consistência — achou 26 bugs, alguns com 10+ anos, em filesystems Linux considerados testados ([paper OSDI'18](https://www.cs.utexas.edu/~vijay/papers/osdi18-crashmonkey.pdf), [repo utsaslab/crashmonkey](https://github.com/utsaslab/crashmonkey)). O antecessor ALICE (Pillai et al., OSDI'14) achou vulnerabilidades de crash em aplicações — incluindo bancos de dados — enumerando reordenamentos legais das escritas ([USENIX OSDI'14](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/pillai)). Aplicado ao CLI: para cada prefixo de execução, materializar o journal nesse estado (incluindo variante truncada), executar resume, e verificar no servidor fake: nenhuma escrita duplicada, nenhum estado inválido.

**Failpoints (pontos de injeção nomeados no código) são o padrão de fato em sistemas de storage.** O crate `fail` (TiKV): instrumentação com ações `return`/`panic`/`sleep`/`pause`, modificadores de probabilidade e contagem (`50%return`, `1panic`), ativados por env var `FAILPOINTS` ou programaticamente, custo zero quando desligado ([docs.rs/fail](https://docs.rs/fail/latest/fail/), [tikv/fail-rs](https://github.com/tikv/fail-rs)). Em Go, `pingcap/failpoint` injeta via reescrita de código ([github.com/pingcap/failpoint](https://github.com/pingcap/failpoint)). **Python não tem equivalente consolidado** — o mais próximo é `python-fiu` (binding do libfiu, nicho, [libfiu](https://blitiri.com.ar/p/libfiu/)); a prática idiomática é um failpoint caseiro (~30 linhas: pontos nomeados, ativados por env var, ações `raise`/`exit`/`sleep`). Detalhe decisivo: **`os._exit()` emula SIGKILL melhor que exceção**, porque não roda `finally`/`atexit` — exceção testa erro tratável, não crash.

**O dual persistência↔efeito externo é o problema clássico do outbox: a única solução honesta é at-least-once + idempotência.** Não dá para atomizar "gravar no journal" e "enviar o POST" — o Transactional Outbox existe exatamente por isso ([microservices.io — Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html)); com entrega at-least-once, o consumidor deve deduplicar por ID ([microservices.io — Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html)); exactly-once delivery é impossível e idempotência é a resposta real ([Tyler Treat — blog, secundário](https://bravenewgeek.com/you-cannot-have-exactly-once-delivery/)). Mapeamento direto: crash antes do envio → resume reenvia; crash entre resposta recebida e journal commitado → resume reenvia e a **chave `WF-<16 hex>` deduplica**. Consequência de teste: o servidor fake da bancada **precisa implementar dedup por chave** — senão não há o que verificar.

**Jepsen: a arquitetura transferível para processo único é generator→history→checker, com a falha como parte do workload.** Um teste Jepsen: clientes executam operações geradas; cada operação registra invoke/ok/fail/info num **histórico**; o *nemesis* injeta falhas (incluindo `kill -9`) agendado pelo mesmo generator; ao final, um *checker* verifica o histórico contra o modelo de consistência ([github.com/jepsen-io/jepsen](https://github.com/jepsen-io/jepsen), [jepsen.io](https://jepsen.io/)). Transferências: (1) tratar **crash como mais uma operação do workload**, decidida pelo driver, não um acidente; (2) gravar o **histórico de operações externamente** — o CLI não pode gravar o próprio histórico confiavelmente, ele morre; (3) checker separado e simples: invariantes sobre journal + efeitos observados no servidor fake (ex.: "para cada chave de idempotência, no máximo 1 efeito").

**A escrita do journal precisa de protocolo de commit atômico, e a ordenação é testável mecanicamente.** SQLite documenta o protocolo (journal escrito e sincronizado antes de tocar o arquivo principal) e mantém um **"journal-test VFS" que dispara assertion se algo for escrito no arquivo principal antes de estar sincronizado no journal** ([sqlite.org/testing.html §8.5](https://sqlite.org/testing.html), [Atomic Commit in SQLite](https://sqlite.org/atomiccommit.html)). Para o CLI: journal gravado via write-to-temp + fsync + rename atômico; o harness pode usar um wrapper de filesystem que falha o teste se a ordenação write-ahead for violada — é invariante mecânica, não caso de teste.

### Implicações para a bancada N3

1. Failpoints nomeados no runtime (`before_journal_commit`, `after_journal_commit`, `after_http_send`, `before_journal_fsync`…), ativados por env var, ação `exit` via `os._exit()` para crash real.
2. Laço de enumeração: para N=1..max, crashar no N-ésimo failpoint, resumir, verificar invariantes; repetir com falha permanente (crash no resume) e com journal truncado/corrompido como crash state.
3. Servidor fake com dedup por chave de idempotência + histórico de requests gravado pelo harness (nunca pelo CLI).
4. Checker separado: "para cada chave WF-, no máximo 1 efeito no servidor"; "estado final do journal é estado declarado da FSM".
5. Wrapper de I/O do journal verificando ordenação write-ahead (temp→fsync→rename antes de qualquer efeito).

---

## (c) Deterministic simulation testing (DST) — o que é, quando vale a pena, versão mínima

### O que a literatura responde

**Definição primária (FoundationDB): o sistema inteiro — cluster, rede, disco, relógio, RNG — roda numa simulação determinística single-threaded, com seed; todo não-determinismo é abstraído atrás de interfaces.** Determinismo "permite perfeita repetibilidade"; o tempo simulado avança ~10:1 sobre o real; falhas de máquina/rede/datacenter são injetadas "em intervalos muito curtos" ([FoundationDB — Simulation and Testing](https://apple.github.io/foundationdb/testing.html), [paper SIGMOD 2021 §4](https://www.foundationdb.org/files/fdb-paper.pdf), [Will Wilson, Strange Loop 2014](https://www.thestrangeloop.com/2014/testing-distributed-systems-w-slash-deterministic-simulation.html)). Custo real: **dois anos construindo o simulador e a linguagem Flow antes de começar o banco** — o custo do DST é a disciplina arquitetural total, não o simulador. Complemento: o macro `BUGGIFY` ativa (só em simulação) caminhos raros mas possíveis, transformando código defensivo morto em código exercitado — é a versão probabilística do failpoint.

**TigerBeetle: a métrica de cobertura é temporal, e o par simulação×assertions é o núcleo.** "3,3 segundos de simulação VOPR = 39 minutos de teste em tempo real; uma hora = um mês; um dia = 2 anos", fuzzing contínuo 24/7; milhares de assertions de invariantes ligadas até em produção ("melhor parar do que operar em estado incorreto") + checkers no simulador ([TigerBeetle — DST docs](https://docs.tigerbeetle.com/about/vopr/), [TIGER_STYLE.md](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/TIGER_STYLE.md)). A lição transferível para o CLI não é o simulador de rede (não há cluster): é (a) assertions de invariante na FSM/journal ligadas sempre, (b) checker separado do artefato sob teste, (c) fuzz de seeds contínuo, não one-shot.

**sled (Tyler Neely): a receita mínima de DST cabe num post e descreve quase exatamente o nosso CLI.** (1) lógica como **máquina de estados pura** separando IO de algoritmo; (2) eventos numa fila de prioridade por tempo de entrega; (3) o simulador atrasa/descarta/reordena deterministicamente via PRNG com seed; (4) após cada resposta, checar propriedades; (5) em falha, **minimizar o seed do workload**. Neely: simuladores "dão implementações nas quais o Jepsen não acha bugs"; 1 teste Jepsen = 5 min, milhares de workloads simulados = 1 segundo ([sled — simulation testing guide](https://sled.rs/simulation.html)).

**SQLite é o modelo mais transferível para projeto pequeno — e não usa DST; usa harness massivo + fault injection exaustiva.** 155,8 KSLOC de código vs ~590× isso em testes; crash/power-loss via VFS instrumentado (seção b); regra cultural: **bug reportado não está corrigido até existir teste que o exibe** ([sqlite.org/testing.html](https://sqlite.org/testing.html)).

**Quando vale a pena:** consenso das fontes — DST exige que **toda** fonte de não-determinismo (rede, disco, relógio, RNG, scheduling) passe por interfaces injetáveis e que a concorrência seja single-threaded determinística; retrofit é doloroso (Turmoil, MadSim existem por isso; a Antithesis — fundada pelos autores do simulador do FDB — vende isso como plataforma, sinal de custo DIY alto — vendor, [antithesis.com/docs](https://antithesis.com/docs/resources/deterministic_simulation_testing/); [stevana — introduction to simulation testing](https://stevana.github.io/introduction_to_simulation_testing.html), engenharia de referência). Para um **CLI single-process** não há scheduler nem rede entre nós: as únicas fontes de não-determinismo são relógio, RNG, HTTP e fs. O "DST mínimo" degenera para **injeção de dependências + driver determinístico + PBT com seed + fault injection nos failpoints** — exatamente o que sled prescreve e SQLite faz sem chamar de DST. Veredito: **não construir simulador de eventos discretos para o N3; construir o harness de crash enumeration com IO injetado**. Se o sistema virar multi-processo, DST passa a pagar. Convergência da indústria: Jepsen 0.3.10 suporta seed determinístico e roda dentro da Antithesis ([jepsen.io](https://jepsen.io/)) — reprodução por seed virou requisito; todo run da bancada deve logar seed/sequência de faults.

### Implicações para a bancada N3

1. Todo não-determinismo do runtime (relógio, UUID, HTTP, fs) atrás de interfaces injetáveis desde o primeiro commit — é barato no nascimento, caro em retrofit.
2. Seed/sequência de faults logada em todo run, com replay exato por seed.
3. Assertions de invariante na engine FSM/journal ligadas sempre (incluindo produção), checker separado.
4. Fuzz de seeds contínuo na bancada (milhares de workloads simulados por segundo vs minutos por cenário end-to-end).

---

## (d) Record-replay de transporte HTTP (padrão VCR)

### O que a literatura responde

**O padrão VCR é consolidado há 15+ anos: gravar uma vez, replayar sem rede, matcher configurável, bloqueio de HTTP fora do roteiro.** A gem Ruby VCR grava interações num "cassete" (YAML/JSON) na primeira execução e replaya nas seguintes; se a API mudar, apaga-se o cassete e regrava; todo HTTP não permitido explicitamente é bloqueado ([vcr/vcr README](https://github.com/vcr/vcr)). Record modes canônicos: `once`, `new_episodes`, `none`, `all` ([docs VCR — record modes](https://benoittgt.github.io/vcr/#/record_modes)).

**vcrpy é o port Python ativo e completo** (v8.3.0, 2026-07): suporta `requests` e `httpx`/`httpcore`/`aiohttp`; record modes idênticos ao Ruby — `none` "garante que nenhuma request HTTP nova será feita"; matchers embutidos (`method`, `scheme`, `host`, `port`, `path`, `query`, `body`, `headers`, `uri`) e customizáveis; filtros de dados sensíveis (`filter_headers`, `filter_query_parameters`, `filter_post_data_parameters`, `before_record_request/response`); `decode_compressed_response=True` deixa o cassete legível; `allow_playback_repeats=True` permite replayar a mesma resposta N vezes; `record_on_exception=False` não grava cassete de teste falho; `CannotOverwriteExistingCassetteException` mostra qual matcher divergiu ([vcrpy docs](https://vcrpy.readthedocs.io/en/latest/) — usage, advanced, debugging). **betamax está efetivamente dormente** (último push 2024-05, só `requests` — [repo](https://github.com/betamaxpy/betamax)) e **httpretty** tem manutenção parada e bugs com urllib3 moderno/timeouts ([repo + issues #482/#430](https://github.com/gabrielfalcao/HTTPretty)) — evitar ambos.

**pytest-recording é a adoção de menor atrito em pytest:** marker `pytest.mark.vcr`, `--record-mode`, modo `rewrite` (regrava do zero), **bloqueio de rede** (`--block-network`), config global via fixture `vcr_config`; default de record mode é `none` ([pytest-recording README](https://github.com/kiwicom/pytest-recording)). Duas flags em CI (`--record-mode=none --block-network`) garantem determinismo e zero rede.

**Limitação estrutural: timeout e connection-reset não são graváveis.** Cassete só registra pares request/response que aconteceram — não há resposta para serializar num timeout (inferência da estrutura documentada do vcrpy; reforçada pelo bug de timeouts do httpretty). Falhas de transporte são domínio de mock programático ou servidor falso.

**Mock programático cobre o que cassete não cobre — e é mais legível para fluxos de erro:** `responses` (mantido pela Sentry, para `requests`) tem **exceção como body** (simula falha de transporte) e `registries.OrderedRegistry` (respostas em sequência — o exemplo oficial é exatamente 500,500,500→200 com retry) ([responses README](https://github.com/getsentry/responses)). `respx` (para `httpx`, ativo) tem `side_effect` aceitando exceção (`httpx.ConnectError`) ou **iterável de respostas/exceções consumidos em ordem**, e aceita `WSGIHandler`/`ASGIHandler` como side effect — dá para montar uma mini-app que imita o Tiny com estado atrás do router ([respx guide](https://lundberg.github.io/respx/guide/)). A matriz de classificação de retry (429/5xx retentável, 4xx fatal) testa-se melhor assim do que caçando erros na API real para gravar.

**Servidor falso standalone para corrupção de transporte real:** WireMock documenta delays fixos/aleatórios, **chunked dribble delay** ("útil para testar timeouts determinísticos") e falhas de conexão (`EMPTY_RESPONSE`, `MALFORMED_RESPONSE_CHUNK`, `RANDOM_DATA_THEN_CLOSE`, `CONNECTION_RESET_BY_PEER`), com a motivação explícita de "injetar comportamento defeituoso difícil de produzir sob demanda no serviço real" ([WireMock — Simulating Faults](https://wiremock.org/docs/simulating-faults/)). Custo: processo externo + porta — justifica-se apenas se a bancada precisar de falha de socket real.

**Precedentes em CLIs de referência apontam para "stub de transporte com roteiro verificado":** o GitHub CLI mantém `pkg/httpmock` próprio com registry de stubs, fixtures e **verificação de stubs consumidos** ([cli/cli](https://github.com/cli/cli/blob/trunk/AGENTS.md)); stripe-cli manda mockar HTTP com **servidor real em-process** (`httptest.NewServer`) em vez de biblioteca de patch ([stripe-cli CLAUDE.md](https://github.com/stripe/stripe-cli/blob/master/CLAUDE.md)); e o **botocore Stubber** é o precedente mais alinhado: fila FIFO de respostas/erros, validação de `expected_params` contra a chamada, erro se chamadas saírem de ordem, e `assert_no_pending_responses()` garantindo que tudo foi consumido ([botocore.stub docs](https://botocore.amazonaws.com/v1/documentation/api/latest/reference/stubber.html)) — estrutura idêntica a um roteiro τ-bench: script de interações esperadas, verificação estrita, erro em desvio.

**Armadilhas documentadas:** (1) dados sensíveis em cassetes — a própria doc do vcrpy abre a seção de filtros com o caso de authorization ([vcrpy — advanced](https://vcrpy.readthedocs.io/en/latest/advanced.html)); (2) requests não-determinísticas (timestamps/UUIDs) quebram o matcher default — saída: matcher custom ou normalização via `before_record_request` ([vcrpy — debugging](https://vcrpy.readthedocs.io/en/latest/debugging.html)); (3) drift cassete↔API real — solução oficial: deletar e regravar, com modos de regravação dedicados (`all`, `rewrite`) ([vcr/vcr README](https://github.com/vcr/vcr), [pytest-recording](https://github.com/kiwicom/pytest-recording)). Cassete não substitui determinismo interno — clock/UUID injetados no CLI continuam necessários.

### Implicações para a bancada N3

1. Camada feliz + regressão de parsing do Tiny real: **pytest-recording + vcrpy**, `record_mode=none` + `--block-network` em CI, `filter_headers` global no `conftest.py`, `decode_compressed_response=True`, cassetes versionados com regravação periódica explícita.
2. Matriz de classificação de retry, sequências falha→sucesso e timeouts: **mock programático** (`responses`/`OrderedRegistry` ou `respx`/`side_effect` iterável, conforme a lib HTTP escolhida) — não cassete.
3. Mock da bancada τ-style como **stub orientado a fila** estilo botocore Stubber: roteiro de interações esperadas, verificação de parâmetros (incluindo a chave `WF-<16 hex>`), erro em desvio de ordem, assert de fila consumida.
4. Regra de higiene: varredura de token em cassetes no CI antes de commit; cassete legível (descomprimido) para diff revisável.
5. Fidelidade do mock programável validada contra os cassetes gravados do Tiny real (cassetes como gabarito, mock como motor dos cenários).

---

## (e) Model-based testing (stateful testing) como ponte FSM→testes

### O que a literatura responde

**A API oficial do Hypothesis stateful mapeia 1:1 para a nossa FSM.** `RuleBasedStateMachine`: `@rule(**estrategias)` são passos candidatos; em cada ponto uma regra aleatória *aplicável* executa; `@initialize()` roda antes de qualquer regra; `precondition(fn)` filtra regras inaplicáveis antes da escolha (muito mais eficiente que `assume()` dentro da regra); `Bundle("nome")` é coleção nomeada de valores reutilizáveis entre regras (`target=b` empilha, `x=b` sorteia, `x=consumes(b)` sorteia e remove); `run_state_machine_as_test(factory)` dispensa infra de TestCase ([Hypothesis — Stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html)). Mapeamento: cada transição da FSM do contrato vira uma `@rule` com `precondition` espelhando a aresta declarada; `aguardando_hitl` vira regra `fornecer_decisao_humana`; `crash()`/`resume()` são regras comuns intercaláveis.

**O padrão modelo-como-oráculo está no exemplo canônico da própria documentação.** O exemplo `DatabaseComparison` roda cada operação contra o sistema real e contra um modelo em memória, e a regra `values_agree` compara os dois — divergência = bug ([Hypothesis — Stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html)). A regra de ouro (doc fast-check): "the model should not be a carbon copy of the system but a simplified representation... avoid testing the code by comparing it to itself" ([fast-check — Model-based testing](https://fast-check.dev/docs/advanced/model-based-testing/)). Para o N3: implementar a FSM do contrato em miniatura (~30 linhas: estados + arestas, sem HTTP nem parsing) no teste; cada regra aplica a transição no modelo *e* no CLI real (via journal em tmpdir); invariantes comparam.

**A arquitetura industrial de referência usa DUAS máquinas: uma trivial para gerar, uma estrita para oracular.** "Mysteries of Dropbox" (Hughes, Pierce, Arts, Norell, ICST 2016): uma FSM trivial gera sequências aleatórias de operações; uma FSM determinística serve de monitor/oráculo validando observações via explicações; black-box, sem instrumentação do sistema sob teste; achou perda real de dados no Dropbox e ownCloud ([paper](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf), [registro Chalmers](https://research.chalmers.se/en/publication/232551)). Linhagem: Arts et al., "Testing telecoms software with Quviq QuickCheck" (2006) e Hughes, "Experiences with QuickCheck: Testing the Hard Stuff and Staying Sane" (2016) ([quviq-testing.pdf](https://www.cs.tufts.edu/~nr/cs257/archive/john-hughes/quviq-testing.pdf)); port Haskell: [quickcheck-state-machine](https://hackage.haskell.org/package/quickcheck-state-machine). Desenho recomendado para o N3: regras "burras" geram qualquer sequência de chamadas + crashes; toda a validade fica no oráculo (modelo da FSM + invariantes).

**fast-check é o espelho conceitual se algum dia houver componente TS:** comandos com `check(model)` (precondição), `run(model, real)`, `toString()`; `fc.commands()` tem shrinker especializado que encolhe só os comandos realmente executados; replay exige `{seed, path}` + `replayPath` — o que reforça: reprodutibilidade de sequências exige registrar o que foi **executado**, não só o que foi gerado (análogo ao journal do CLI) ([fast-check — Model-based testing](https://fast-check.dev/docs/advanced/model-based-testing/)).

**Sequências aleatórias (stateful) vs enumeração de caminhos (graph traversal): usar os dois, em camadas.** A tradição MBT clássica (Utting & Legeard, "Practical Model-Based Testing", 2010) gera testes *offline* por cobertura estrutural do grafo — ex.: caminho mínimo que visita toda transição (transition tour, algoritmo do carteiro chinês) ([descrito em Springer](https://link.springer.com/content/pdf/10.1007/s11219-021-09565-y.pdf), [slides Chalmers](https://www.cse.chalmers.se/edu/year/2012/course/DIT848/files/08-ModelJUnit.pdf)). PBT stateful é o oposto: geração online e aleatória, não garante cobertura de arestas, mas explora profundidade, dados concretos e intercalações. Para uma FSM de ~6 estados: (1) teste barato de **cobertura estrutural** — enumera caminhos, garante que toda aresta declarada é exercitável e toda transição executada é declarada (detecta grafo malformado, o bug que a auditoria já pegou uma vez); (2) Hypothesis stateful para o espaço estendido (dados × arestas × pontos de crash × ordens de resume), que é inenumerável. Regra prática: grafo puro → traverse; grafo + dados + falhas → stateful aleatório.

**O padrão journal+resume do CLI é isomorfo a durable execution — e a disciplina de teste é replay.** Temporal formaliza: durable execution re-executa o código e reconstrói o estado a partir do histórico; o replay test verifica que o código atual continua determinístico frente ao histórico gravado — mismatch vira `WorkflowNonDeterministicError` ([Temporal — Durable Execution, Python SDK](https://learn.temporal.io/tutorials/python/background-check/durable-execution/)). Propriedade derivada para o N3, testável com PBT puro: `∀ journal: reduce(replay(journal)) == estado_final(journal)` — o reducer que reconstrói estado do journal é determinístico.

**Bundles resolvem o problema de exercitar idempotência.** A doc nota que Bundles fazem o Hypothesis "choose the same keys and values for multiple operations" ([Hypothesis — Stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html)) — exatamente o que se quer: sortear chaves de negócio de um alfabeto pequeno (`st.sampled_from(["pedido-1", "pedido-2", "pedido-3"])`) força colisões frequentes de chave, exercitando de verdade a propriedade "resume nunca duplica escrita idempotente".

### Implicações para a bancada N3

1. Duas camadas de teste da FSM: enumeração estrutural de arestas (barata, toda vez) + stateful aleatório (profundo, perfis local/nightly).
2. Modelo-oráculo miniatura da FSM (~30 linhas, gerado do contrato, não cópia da implementação) comparado com o journal real a cada passo.
3. Regras burras geram sequências (incluindo crash/resume/decisão humana); validade toda no oráculo + invariantes — arquitetura Dropbox.
4. Propriedade de replay determinístico do journal (reducer puro) como invariante dedicada.
5. Chaves de idempotência sorteadas de alfabeto pequeno (Bundle) para forçar colisões.

---

## Instruções candidatas a requisito N3-R

Formato: instrução normativa e testável → achado que a ancora (seção + fonte).

**Invariantes e property-based testing**

1. A bancada DEVE verificar como invariantes de sistema (não casos de teste), após cada passo de qualquer sequência gerada: (i) o estado do journal é sempre um estado declarado da FSM; (ii) toda transição registrada corresponde a uma aresta declarada; (iii) nenhum efeito HTTP ocorre sem transição precedente persistida no journal (write-ahead); (iv) exatamente uma chave de idempotência por run, reusada em toda retentativa do run e nunca entre runs; (v) para cada chave, no máximo um efeito de escrita observado no servidor fake. → (a) catálogo de invariantes; [Hypothesis stateful — invariants](https://hypothesis.readthedocs.io/en/latest/stateful.html); contrato v0.3.3 linhas 537–567, 595, 859.
2. A bancada DEVE implementar essas invariantes como `@invariant()` de um `RuleBasedStateMachine` do Hypothesis, com regras intercaláveis de negócio, `crash()`, `resume()` e decisão humana simulada. → (a), (e); [Hypothesis stateful](https://hypothesis.readthedocs.io/en/latest/stateful.html).
3. Todo run de teste DEVE ser determinístico e reproduzível: HTTP, relógio e geração de UUID injetados como dependências; seed (e blob `@reproduce_failure`) logados em toda falha; CI com `derandomize`. → (a) shrinking exige determinismo; [Mysteries of Dropbox §VI](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf); [Hypothesis settings](https://hypothesis.readthedocs.io/en/latest/settings.html); (c) [sled simulation guide](https://sled.rs/simulation.html).
4. A bancada DEVE ter perfis de profundidade documentados: local rápido (defaults 100×50), nightly profundo (≥1000 exemplos, ≥100 passos), com database de exemplos re-executando falhas anteriores. → (a); [Hypothesis settings](https://hypothesis.readthedocs.io/en/latest/settings.html), [database](https://hypothesis.readthedocs.io/en/latest/database.html).
5. O oráculo de teste para o estado `incerto` DEVE manter o conjunto de estados possíveis do servidor (escrita aplicada / não aplicada) e aceitar o comportamento se válido em alguma explicação — nunca afirmar unilateralmente o efeito de uma escrita cuja resposta se perdeu. → (a); [Mysteries of Dropbox §III–IV](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf).

**Crash testing / fault injection**

6. O runtime DEVE conter failpoints nomeados nas fronteiras journal↔efeito (antes do commit do journal, após o commit, após o envio HTTP, antes do fsync do resultado), ativados por variável de ambiente, com ação de crash via `os._exit()` (que emula SIGKILL por não executar `finally`/`atexit`). → (b); [fail-rs](https://docs.rs/fail/latest/fail/), [sqlite.org/testing.html §3.3](https://sqlite.org/testing.html).
7. A bancada DEVE enumerar crash points exaustivamente — para N=1..max, crashar no N-ésimo failpoint, resumir e verificar as invariantes — incluindo as variantes: falha permanente (crash durante o resume) e journal truncado/corrompido como crash state. → (b); [sqlite.org/testing.html §3.1–3.4](https://sqlite.org/testing.html), [CrashMonkey OSDI'18](https://www.cs.utexas.edu/~vijay/papers/osdi18-crashmonkey.pdf).
8. O journal DEVE ser gravado por protocolo de commit atômico (write-to-temp + fsync + rename), e a bancada DEVE incluir um wrapper de I/O que falha o teste se qualquer efeito externo ocorrer antes do commit do journal (ordenação write-ahead verificada mecanicamente). → (b); [sqlite.org/atomiccommit.html](https://sqlite.org/atomiccommit.html), [§8.5 journal tests](https://sqlite.org/testing.html).
9. O servidor fake da bancada DEVE implementar deduplicação por chave de idempotência e o histórico de requests DEVE ser gravado pelo harness (não pelo CLI); um checker separado verifica invariantes sobre journal + efeitos observados. → (b) outbox/idempotent consumer + Jepsen generator→history→checker; [microservices.io — Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html), [jepsen](https://github.com/jepsen-io/jepsen).
10. Crash DEVE ser modelado como operação do workload gerada pelo driver de teste (decidida pelo gerador), não como acidente externo ao teste. → (b); [jepsen](https://github.com/jepsen-io/jepsen).

**Determinismo e assertions (DST mínimo)**

11. O CLI NÃO DEVE adotar simulador de eventos discretos na v0; DEVE adotar o "DST mínimo": todo não-determinismo (relógio, RNG/UUID, HTTP, fs) atrás de interfaces injetáveis desde o primeiro commit + driver determinístico + PBT com seed + fault injection por failpoints. → (c); [sled](https://sled.rs/simulation.html), [sqlite.org/testing.html](https://sqlite.org/testing.html), [FoundationDB testing](https://apple.github.io/foundationdb/testing.html).
12. A engine FSM/journal DEVE manter assertions de invariante ligadas em produção ("melhor parar do que operar em estado incorreto"), além dos checkers de bancada. → (c); [TigerBeetle TIGER_STYLE](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/TIGER_STYLE.md), [DST docs](https://docs.tigerbeetle.com/about/vopr/).
13. Toda falha de bug encontrada em uso DEVE virar teste que a exibe antes da correção ser considerada feita (regra cultural SQLite). → (c); [sqlite.org/testing.html](https://sqlite.org/testing.html).

**Transporte: replay e mock**

14. Os testes de caminho feliz e de parsing/regressão contra o Tiny real DEVEM usar record-replay (pytest-recording + vcrpy) com `record_mode=none` e `--block-network` em CI, `filter_headers` global para credenciais, respostas descomprimidas (`decode_compressed_response`) e cassetes versionados com procedimento explícito de regravação. → (d); [vcrpy](https://vcrpy.readthedocs.io/en/latest/), [pytest-recording](https://github.com/kiwicom/pytest-recording).
15. Os testes de classificação de retry, sequências falha→sucesso e timeouts DEVEM usar mock programático (exceção como side effect, respostas sequenciais ordenadas) — não cassetes (timeout não é gravável). → (d); [responses](https://github.com/getsentry/responses), [respx](https://lundberg.github.io/respx/guide/).
16. O mock da bancada τ-style DEVE ser um stub orientado a fila com verificação estrita: roteiro de interações esperadas, validação de parâmetros de cada request (incluindo a chave `WF-<16 hex>`), erro em desvio de ordem e assert de fila totalmente consumida ao final. → (d); [botocore Stubber](https://botocore.amazonaws.com/v1/documentation/api/latest/reference/stubber.html).
17. A fidelidade do mock programável DEVE ser verificada contra cassetes gravados da API real (cassetes como gabarito, mock como motor dos cenários). → (d); [vcrpy](https://vcrpy.readthedocs.io/en/latest/), [WireMock — simulating faults](https://wiremock.org/docs/simulating-faults/).

**Model-based testing**

18. A bancada DEVE ter duas camadas complementares de teste da FSM: (i) enumeração estrutural — toda aresta declarada é exercitável e toda transição executada é declarada; (ii) stateful aleatório para o espaço dados × arestas × crashes × resumes. → (e); [Utting & Legeard via Springer](https://link.springer.com/content/pdf/10.1007/s11219-021-09565-y.pdf), [Hypothesis stateful](https://hypothesis.readthedocs.io/en/latest/stateful.html).
19. O modelo-oráculo da FSM no teste DEVE ser uma miniatura gerada do contrato (estados + arestas, sem HTTP/parsing), deliberadamente mais simples que a implementação — nunca cópia do código sob teste. → (e); [fast-check — model-based](https://fast-check.dev/docs/advanced/model-based-testing/), [Hypothesis DatabaseComparison](https://hypothesis.readthedocs.io/en/latest/stateful.html).
20. A bancada DEVE verificar a propriedade de replay determinístico do journal: reconstruir o estado a partir do journal gravado produz sempre o mesmo estado final (reducer puro, estilo replay do Temporal). → (e); [Temporal — Durable Execution](https://learn.temporal.io/tutorials/python/background-check/durable-execution/).
21. As estratégias de geração DEVEM sortear chaves de idempotência de um alfabeto pequeno (Bundle/amostragem), forçando colisões frequentes — sem colisão, a propriedade de não-duplicação não é exercitada. → (e); [Hypothesis stateful — nota sobre Bundles](https://hypothesis.readthedocs.io/en/latest/stateful.html).

---

## Lacunas registradas nesta frente

- **L-F2-1 (tooling):** Python não tem biblioteca consolidada de failpoints (equivalente a fail-rs/pingcap-failpoint); `python-fiu` é nicho e não verificada hands-on. A prescrição (failpoint caseiro ~30 linhas) é adaptação nossa do padrão, não prática documentada de referência em Python.
- **L-F2-2 (inferência):** "timeout não é gravável em cassete" é inferência da estrutura documentada request/response do vcrpy — nenhuma doc diz isso explicitamente (reforço indireto: httpretty issue #430).
- **L-F2-3 (domínio):** nenhuma fonte trata especificamente de crash/PBT para CLI single-process com journal JSON local — a transferência (SQLite, CrashMonkey, sled, Temporal) é análoga mas é adaptação; os failpoints concretos e o formato do crash state do journal são decisão de design N3 sem fonte normativa.
- **L-F2-4 (números):** não há fonte que calibre quantos exemplos/seeds são "saturação" para um sistema deste tamanho; os perfis sugeridos (100×50 local, 1000×100 nightly) são defaults/sugestões da doc do Hypothesis — calibrar na bancada.
- **L-F2-5 (escopo):** a combinação "stateful testing dirigindo subprocessos que morrem de verdade" (Hypothesis orquestrando `os._exit` + resume) não foi encontrada documentada como padrão; o Hypothesis orquestra a máquina, mas o crash real em subprocesso separado é desenho nosso derivado de SQLite (harness externo) + Jepsen (histórico externo). Alternativa (crash simulado in-process) tem fidelidade menor — decisão de design N3.
- **L-F2-6 (fidelidade):** não há fonte normativa para "quão fiel o mock do Tiny precisa ser" (gabarito de cassete vs comportamento programável); a estratégia híbrida (cassete como gabarito, mock como motor) é composição nossa de práticas documentadas separadamente.

---

## Fontes

Web (acessadas em 2026-08-12):

*PBT e model-based:*
- [Hypothesis — Stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html) · [Settings](https://hypothesis.readthedocs.io/en/latest/settings.html) · [Database](https://hypothesis.readthedocs.io/en/latest/database.html)
- [MacIver — Integrated shrinking](https://hypothesis.works/articles/integrated-shrinking/); MacIver & Donaldson, ECOOP 2020 (via [arXiv 2602.18545](https://arxiv.org/html/2602.18545))
- [Hughes, Pierce, Arts, Norell — Mysteries of Dropbox, ICST 2016](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf) ([registro Chalmers](https://research.chalmers.se/en/publication/232551))
- [Hughes — Experiences with QuickCheck (2016)](https://www.cs.tufts.edu/~nr/cs257/archive/john-hughes/quviq-testing.pdf) ([registro](https://research.chalmers.se/en/publication/232550)); [quickcheck-state-machine (Hackage)](https://hackage.haskell.org/package/quickcheck-state-machine)
- [fast-check — Model-based testing](https://fast-check.dev/docs/advanced/model-based-testing/)
- Utting & Legeard, Practical Model-Based Testing (2010), via [Springer](https://link.springer.com/content/pdf/10.1007/s11219-021-09565-y.pdf) e [slides Chalmers](https://www.cse.chalmers.se/edu/year/2012/course/DIT848/files/08-ModelJUnit.pdf)
- [Temporal — Durable Execution (Python SDK)](https://learn.temporal.io/tutorials/python/background-check/durable-execution/)

*Crash consistency e fault injection:*
- [SQLite — How SQLite Is Tested](https://sqlite.org/testing.html) · [Atomic Commit in SQLite](https://sqlite.org/atomiccommit.html)
- [Mohan et al. — CrashMonkey/ACE, OSDI'18](https://www.cs.utexas.edu/~vijay/papers/osdi18-crashmonkey.pdf) ([repo](https://github.com/utsaslab/crashmonkey))
- [Pillai et al. — ALICE, OSDI'14](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/pillai) ([PDF Wisconsin](https://research.cs.wisc.edu/wind/Publications/alc-queue15.pdf)) · [CCFS, FAST'17](https://research.cs.wisc.edu/wind/Publications/ccfs-tos17.pdf) · [ACM TACO — fsync failures](https://dl.acm.org/doi/fullHtml/10.1145/3450338)
- [fail-rs (docs.rs)](https://docs.rs/fail/latest/fail/) · [tikv/fail-rs](https://github.com/tikv/fail-rs) · [pingcap/failpoint](https://github.com/pingcap/failpoint) · [libfiu](https://blitiri.com.ar/p/libfiu/)
- [Jepsen — repo](https://github.com/jepsen-io/jepsen) · [jepsen.io](https://jepsen.io/) · [Kingsbury — Jepsen 11, Deconstruct 2019](https://www.deconstructconf.com/2019/kyle-kingsbury-jepsen-11-once-more-unto-the-breach)
- [microservices.io — Transactional Outbox](https://microservices.io/patterns/data/transactional-outbox.html) · [Idempotent Consumer](https://microservices.io/patterns/communication-style/idempotent-consumer.html) · [Stripe — Idempotent requests](https://docs.stripe.com/api/idempotent_requests)

*DST:*
- [FoundationDB — Simulation and Testing](https://apple.github.io/foundationdb/testing.html) · [paper SIGMOD 2021](https://www.foundationdb.org/files/fdb-paper.pdf) · [Wilson, Strange Loop 2014](https://www.thestrangeloop.com/2014/testing-distributed-systems-w-slash-deterministic-simulation.html)
- [TigerBeetle — DST docs](https://docs.tigerbeetle.com/about/vopr/) · [TIGER_STYLE.md](https://github.com/tigerbeetle/tigerbeetle/blob/main/docs/TIGER_STYLE.md) · [blog VOPR](https://tigerbeetle.com/blog/2023-07-11-we-put-a-distributed-database-in-the-browser/)
- [sled — simulation testing guide](https://sled.rs/simulation.html)

*Record-replay HTTP e mocks:*
- [vcr/vcr (Ruby)](https://github.com/vcr/vcr) · [VCR record modes](https://benoittgt.github.io/vcr/#/record_modes)
- [vcrpy docs](https://vcrpy.readthedocs.io/en/latest/) (usage, advanced, debugging) · [release v8.3.0](https://github.com/kevin1024/vcrpy/releases/tag/v8.3.0) · [pytest-recording](https://github.com/kiwicom/pytest-recording)
- [betamax](https://github.com/betamaxpy/betamax) (dormente) · [httpretty](https://github.com/gabrielfalcao/HTTPretty) (manutenção parada — issues [#482](https://github.com/gabrielfalcao/HTTPretty/issues/482), [#430](https://github.com/gabrielfalcao/HTTPretty/issues/430))
- [responses](https://github.com/getsentry/responses) · [respx](https://lundberg.github.io/respx/guide/)
- [WireMock — Simulating Faults](https://wiremock.org/docs/simulating-faults/) · [mountebank](https://www.mbtest.org/) · [mockoon](https://github.com/mockoon/mockoon)
- [cli/cli — pkg/httpmock](https://github.com/cli/cli/blob/trunk/AGENTS.md) · [stripe-cli CLAUDE.md](https://github.com/stripe/stripe-cli/blob/master/CLAUDE.md) · [botocore Stubber](https://botocore.amazonaws.com/v1/documentation/api/latest/reference/stubber.html)

Secundárias (vendor/blog — marcadas):
- [Tyler Treat — You Cannot Have Exactly-Once Delivery](https://bravenewgeek.com/you-cannot-have-exactly-once-delivery/) (blog)
- [Antithesis — DST docs](https://antithesis.com/docs/resources/deterministic_simulation_testing/) (vendor) · [s2.dev — DST](https://s2.dev/blog/dst) (vendor)
- [stevana — Introduction to simulation testing](https://stevana.github.io/introduction_to_simulation_testing.html) (blog de engenharia) · [awesome-deterministic-simulation-testing](https://github.com/ivanyu/awesome-deterministic-simulation-testing) (curadoria)
- [Warpstream — DST](https://www.warpstream.com/blog/deterministic-simulation-testing-for-our-entire-saas) (vendor) · [asatarin/testing-distributed-systems](https://github.com/asatarin/testing-distributed-systems) (curadoria) · [Bitovi — Replay testing Temporal](https://www.bitovi.com/blog/replay-testing-to-avoid-non-determinism-in-temporal-workflows) (blog)

Locais:
- `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml` (linhas citadas inline: 537–567 FSM, 595 dupla escrita, 859 chave)
- `metodologia/pesquisas/2026-08-12-nucleo3/pesquisa-D-runtime-executor.md` (formato-espelho; peças de runtime que esta frente testa)
- `memory-bank/activeContext.md:20,29` (bancada τ-style, INS-40..42)
