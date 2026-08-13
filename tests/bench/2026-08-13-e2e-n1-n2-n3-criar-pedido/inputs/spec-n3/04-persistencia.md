# Bloco 04 — Persistência: journal de runs e ledger de idempotência (TAG PER)

> **Status: v0-rascunho (2026-08-12).** Obedece às decisões globais de `00-indice.md`. Cobre INS-30 e INS-21 (chave por escrita) da matriz. Fontes: `pesquisa-D-runtime-executor.md` (§1.1, §4), `pesquisa-F2-property-fault-injection.md` (seções a/b/c/e), `pesquisa-F3-mutacao-cobertura-fuzzing.md` (§3, §4). Este bloco define o formato e as propriedades do journal; a execução dos checkers sobre ele é do bloco 08 (BAN) e o dedup do lado do servidor fake é do bloco 07 (MCK).

## Decisões de design (resolvem L-D-3 / INS-30)

A pesquisa D registrou que localização, lock, GC e versionamento do journal não têm fonte normativa (L-D-3) — são decisão de design do N3. Este bloco as assume assim:

1. **Um arquivo por run, JSONL append-only.** O formato JSONL do contrato v0.3.3 (`saidas_n2.log_trajetoria`, contrato:908-913) e o modelo de crash state da F2 (crash state = prefixo persistido; enumerar prefixos pressupõe append-only) convergem para uma linha JSON por evento, nunca reescrita. O journal de execução e o log de trajetória são o mesmo arquivo (decisão que D §4.2 deixou aberta — registrada como L-N3-PER-3 para validação em bancada).
2. **Chave por escrita, não só por run** (decisão global 3 do índice): o ledger nasce com chave por operação de escrita — pivot E sub-pivots — absorvendo a ressalva vNext do N2 (matriz, INS-21) sem mudar o formato congelado.

## Requisitos

### Formato e localização

**N3-R-PER-01 — journal JSONL append-only por run.**
O journal de um run DEVE ser um arquivo JSONL append-only: uma linha JSON por evento (abertura do run, transição de FSM, envio/resultado de efeito externo, emissão/decisão de prévia HITL, encerramento); durante o run, linhas gravadas NÃO DEVEM ser reescritas, reordenadas ou removidas.
origem: contrato v0.3.3 `saidas_n2.log_trajetoria` (JSONL); F2 (crash state = prefixo — CrashMonkey, seção b); INS-30.
tier: nucleo.
verificacao: após uma execução, cada linha do arquivo é JSON parseável e a ordem das linhas coincide com a ordem temporal dos eventos; para todo k, o arquivo truncado em k linhas é um crash state que o resume aceita ou recusa explicitamente (nunca comportamento indefinido).

**N3-R-PER-02 — conteúdo mínimo do checkpoint.**
Cada transição de estado DEVE ser persistida com, no mínimo: estado atual da FSM, slots/contexto, passos concluídos com seus resultados, chave(s) de idempotência, prévia emitida com `plano_hash`, e identidade do contrato (ver N3-R-PER-09). O conteúdo DEVE ser JSON-serializável.
origem: pesquisa D §4 (critério acionável 4; caveat XState de serialização); contrato:859; INS-30.
tier: nucleo.
verificacao: matar o processo após qualquer transição e resumir restaura estado igual ao do ponto do crash; os campos listados estão presentes em 100% dos checkpoints inspecionados.

**N3-R-PER-03 — localização do journal.**
O CLI DEVE gravar um arquivo por run em `<state_dir>/runs/<run-id>.jsonl`, onde `<state_dir>` segue a convenção de diretório de estado da plataforma (ex.: `$XDG_STATE_HOME/<cli>/` em Linux; equivalente `%LOCALAPPDATA%` em Windows) e PODE ser sobregravado por configuração/variável de ambiente (bloco 07, CFG).
origem: pesquisa D §4.2 (insumo 20 — decisão de design N3, L-D-3); INS-30.
tier: nucleo.
verificacao: um run cria o arquivo exatamente no path convencionado; com o override ativo, o arquivo é criado no diretório alternativo e nenhum resíduo fica no default.

### Write-ahead e commit

**N3-R-PER-04 — regra write-ahead com commit confirmado.**
Nenhum efeito externo DEVE ocorrer antes de a entrada de journal correspondente estar persistida com escrita e `fsync` completos; criação ou substituição de arquivo de estado DEVE usar protocolo atômico (write-to-temp + fsync + rename). Crash entre o commit e o efeito DEVE resultar, no resume, em reenvio com a mesma chave de idempotência — nunca em escrita cega sem chave.
origem: F2-8 (protocolo SQLite de atomic commit; journal-test VFS); contrato:859; pesquisa D §4.
tier: nucleo.
verificacao: wrapper de I/O da bancada (bloco 08) falha o teste se observar qualquer efeito externo antes do commit do journal; no cenário crash-após-commit, o servidor fake (bloco 07, MCK) registra no máximo 1 efeito por chave.

### Ledger de idempotência por escrita

**N3-R-PER-05 — chave por operação de escrita (pivot e sub-pivots).**
O ledger DEVE manter uma chave de idempotência por operação de escrita do plano: o prefixo `WF-<16 hex>` do run (UUIDv4 truncado, pattern `^WF-[0-9a-f]{16}$`) acrescido de um sufixo que identifica deterministicamente o passo de escrita. Cada chave DEVE ser gerada uma única vez, persistida no journal antes do primeiro envio da escrita, reusada somente em retentativas do mesmo run e NUNCA reutilizada entre runs nem entre passos de escrita distintos do mesmo run.
origem: decisão global 3 do índice; INS-21; contrato:856-859; `envelope.schema.json:232-236`; F2-1 (invariante iv).
tier: nucleo.
verificacao: toda chave emitida casa o pattern prefixo+sufixo; o resume de um run interrompido apresenta chaves bit-idênticas às pré-crash; dois runs distintos nunca compartilham prefixo; dois passos de escrita do mesmo run nunca compartilham sufixo.

### Lock, retenção e GC

**N3-R-PER-06 — lock exclusivo por run, crash-only.**
Um arquivo de run DEVE ter no máximo um processo escritor: o CLI DEVE adquirir lock exclusivo antes de abrir o journal e DEVE recusar com erro explícito um segundo attach ao mesmo run; lock deixado por processo morto (stale) DEVE ser detectado e tratado no acesso seguinte (cleanup adiado — crash-only).
origem: pesquisa D §4.2 (insumo 20); clig.dev ("crash-only", citado em D §4.1).
tier: nucleo.
verificacao: dois processos sobre o mesmo run-id → o segundo falha com erro declarado; kill -9 com lock adquirido → o resume seguinte detecta o stale e procede.

**N3-R-PER-07 — runs não-terminais intocáveis.**
Nenhum mecanismo de retenção ou limpeza PODE remover, truncar ou alterar o journal de um run em estado não-terminal da FSM.
origem: pesquisa D §4.2 (insumo 20).
tier: nucleo.
verificacao: executar a rotina de limpeza sobre um diretório contendo run pendente → o arquivo permanece bit-idêntico.

**N3-R-PER-08 — retenção de runs terminais.**
O CLI PODE oferecer GC de runs em estado terminal por TTL configurável; na v0 a ausência de GC automático é aceitável e o TTL é valor inicial a calibrar na bancada (L-N3-PER-1).
origem: pesquisa D §4.2 (insumo 20 — lacuna de design).
tier: extensao.
verificacao: com TTL configurado, runs terminais mais antigos que o TTL são removidos e runs dentro do TTL são preservados.

### Versionamento do contrato dentro do journal

**N3-R-PER-09 — identidade do contrato registrada e conferida no resume.**
A entrada de abertura do run DEVE registrar a identidade do contrato interpretado (versão declarada + hash do arquivo do contrato). No resume, divergência entre o contrato atual e o registrado DEVE produzir recusa explícita do resume — nunca interpretação silenciosa de journal de contrato incompatível (decisão de design; a alternativa "re-emitir prévia" fica como extensão possível).
origem: pesquisa D §4.2 (insumo 20; caveat de "incompatible state" do XState, D §4.1); INS-30.
tier: nucleo.
verificacao: alterar o contrato entre pause e resume → o resume falha com erro explícito que nomeia a divergência; contrato inalterado → resume normal a partir do último checkpoint.

### Crash points nomeados (fault injection)

**N3-R-PER-10 — failpoints nomeados nas fronteiras journal↔efeito.**
O runtime DEVE expor failpoints nomeados, no mínimo: `before_journal_commit`, `after_journal_commit`, `after_http_send`, `before_journal_fsync`. A ativação DEVE ser por variável de ambiente; a ação de crash DEVE ser término imediato do processo (emulação de SIGKILL — sem execução de `finally`/`atexit`; exceção não serve, pois testa erro tratável, não crash); desligados, os failpoints DEVEm ter custo e efeito zero.
origem: F2-6 (failpoints estilo fail-rs; `os._exit()` como emulação de SIGKILL); F2 seção b, implicação 1.
tier: nucleo.
verificacao: com a variável de ambiente apontando para cada failpoint, o processo morre exatamente naquele ponto (observável pelo estado do journal); sem a variável, a suíte inteira passa sem nenhum crash injetado; a enumeração 1..N da bancada (bloco 08) consegue crashar em cada failpoint individualmente.

### Invariantes do journal (propriedades testáveis)

**N3-R-PER-11 — as cinco invariantes de sistema.**
O journal e os efeitos observados DEVEM satisfazer, após cada passo de qualquer sequência de operações (incluindo crash e resume intercalados), as invariantes: (i) `estado_declarado` — o estado registrado é sempre um estado declarado na FSM do contrato; (ii) `transicoes_validas` — todo par (estado anterior, estado atual) registrado corresponde a uma aresta declarada; (iii) `write_ahead` — nenhum efeito externo ocorre sem transição precedente persistida (N3-R-PER-04); (iv) `chave_unica_por_run` — um prefixo `WF-<16 hex>` por run, sufixo único por escrita, reuso só em retentativa do mesmo run (N3-R-PER-05); (v) `sem_dupla_escrita` — para cada chave, no máximo um efeito de escrita observado no servidor fake. Cada invariante DEVE ter um checker executável e separado (implementação no bloco 08; o lado do servidor no bloco 07).
origem: F2-1 (catálogo de invariantes); contrato:537-567 (FSM), contrato:595 (dupla escrita é o acidente fatal), contrato:859 (regra da chave).
tier: nucleo.
verificacao: os cinco checkers existem e são executados sobre journal + histórico do mock após cada passo das sequências geradas pela bancada; qualquer violação é falha de certificação (gate binário "idempotência sob crash" do índice, decisão global 6).

**N3-R-PER-12 — assertions locais ligadas em produção.**
As invariantes checáveis localmente — (i) `estado_declarado`, (ii) `transicoes_validas` e a parte local de (iv) — DEVEm ser verificadas também em execução normal (não só na bancada); violação DEVE abortar o run com erro explícito, nunca continuar em estado incorreto. As invariantes (iii) e (v), que dependem de observador externo, ficam exclusivamente na bancada.
origem: F2-12 (TigerBeetle: "melhor parar do que operar em estado incorreto").
tier: nucleo.
verificacao: injetar journal corrompido (estado não declarado ou transição sem aresta) → o CLI aborta com erro explícito no carregamento/na transição, em vez de prosseguir.

### Replay determinístico

**N3-R-PER-13 — reducer puro de replay.**
O estado de um run DEVE ser reconstruível por um reducer puro sobre o journal — função determinística das linhas, sem re-executar efeitos externos nem depender de relógio, RNG ou estado de processo. Para todo journal válido, `replay(journal)` DEVE igualar o estado final registrado, e dois replays do mesmo journal DEVEM produzir o mesmo estado.
origem: F2-20 (replay estilo Temporal); pesquisa D §1.1 ("invocations recomeçam, ações não" — efeitos confirmados no journal não são re-executados).
tier: nucleo.
verificacao: property test da bancada: para todo journal gerado, `reduce(journal) == estado_final(journal)`; replay duplo bit-idêntico; o replay não emite nenhuma chamada HTTP (observável no mock).

## Rastreio de instruções

Pesquisa D: não emite instruções numeradas no formato F#-n; seus insumos e lacunas foram consumidos assim — L-D-3/insumo 20 → N3-R-PER-03/06/07/08/09; critério acionável 4 (§Implicações) → N3-R-PER-02/04; "invocations recomeçam, ações não" (§1.1) → N3-R-PER-13; abertura journal×log_trajetoria (§4.2) → decisão de design 1 + L-N3-PER-3.

Pesquisa F2:

- F2-1 (cinco invariantes) → N3-R-PER-11 (iii e iv detalhadas em PER-04/PER-05).
- F2-2 (RuleBasedStateMachine com regras crash/resume) → bloco 08 (BAN); aqui vira só o objeto sob invariante (PER-11).
- F2-3 (determinismo: HTTP/relógio/UUID injetados, seed logada) → bloco 08 (BAN) e bloco 01 (ARQ); PER assume IO injetável como pré-condição (PER-13).
- F2-4 (perfis local/CI/nightly) → bloco 08 (BAN).
- F2-5 (oráculo por explicações para `incerto`) → blocos 06 (ENG) e 08 (BAN); fora do escopo PER.
- F2-6 (failpoints nomeados, env var, `os._exit()`) → N3-R-PER-10.
- F2-7 (enumeração exaustiva de crash points, falha permanente, journal truncado) → bloco 08 (BAN); PER-01/04/10 definem o objeto enumerado.
- F2-8 (commit atômico + wrapper de ordenação write-ahead) → protocolo em N3-R-PER-04; o wrapper é bloco 08 (BAN).
- F2-9 (dedup por chave no servidor fake; histórico gravado pelo harness; checker separado) → bloco 07 (MCK, dedup) e bloco 08 (BAN, histórico/checker); PER-11 (v) é a propriedade verificada.
- F2-10 (crash como operação do workload) → bloco 08 (BAN).
- F2-11 (DST mínimo, sem simulador de eventos) → blocos 01 (ARQ) e 08 (BAN).
- F2-12 (assertions de invariante ligadas em produção) → N3-R-PER-12.
- F2-13 (bug reportado vira teste antes da correção) → bloco 08 (BAN).
- F2-14 (record-replay com vcrpy/pytest-recording) → blocos 05 (TRA) e 08 (BAN).
- F2-15 (mock programático para retry/timeouts) → bloco 05 (TRA).
- F2-16 (mock τ-style como stub de fila estrito) → bloco 07 (MCK).
- F2-17 (fidelidade do mock contra cassetes) → bloco 07 (MCK).
- F2-18 (duas camadas: enumeração estrutural + stateful aleatório) → bloco 08 (BAN).
- F2-19 (modelo-oráculo miniatura da FSM) → bloco 08 (BAN).
- F2-20 (replay determinístico do journal, reducer puro) → N3-R-PER-13.
- F2-21 (alfabeto pequeno de chaves para forçar colisão) → bloco 08 (BAN); a propriedade exercitada é PER-11 (v).

Pesquisa F3 (toda a frente é régua de certificação — bloco 08; aqui só se registram as âncoras em PER):

- F3-R-01 (branch coverage 100% na camada de decisão) → bloco 08 (BAN); o módulo journal/resume citado é o deste bloco.
- F3-R-02 (cobertura da FSM como grafo, 0/1-Switch) → bloco 08 (BAN).
- F3-R-03 (proibição de all-paths) → bloco 08 (BAN).
- F3-R-04 (mutação triada no escopo de decisão, sem gate numérico) → bloco 08 (BAN); escopo inclui journal/resume.
- F3-R-05 (proibição de teste change-detector) → bloco 08 (BAN).
- F3-R-06 (roundtrip property do envelope) → bloco 08 (BAN).
- F3-R-07 (stateful crash→resume com invariantes) → bloco 08 (BAN); as invariantes são as de N3-R-PER-11.
- F3-R-08 (contraexemplos fixados, CI derandomizado) → bloco 08 (BAN).
- F3-R-09 (fuzzing das fronteiras de parsing) → bloco 08 (BAN); o parser do journal no resume é alvo — o formato parseável/truncável é N3-R-PER-01.
- F3-R-10 (suite metamórfica MR-1..MR-5) → bloco 08 (BAN); MR-1 (replay-determinismo) e MR-5 (crash-invariância) têm suas propriedades definidas em N3-R-PER-13 e N3-R-PER-11.
- F3-R-11 (oráculo ausente vira MR ou lacuna) → bloco 08 (BAN).
- F3-R-12 (certificação por conjunção das 4 camadas) → bloco 08 (BAN).

## Lacunas

- **L-N3-PER-1 (retenção):** nenhuma fonte define TTL ou política de retenção de runs terminais — valor inicial a calibrar na bancada (N3-R-PER-08).
- **L-N3-PER-2 (sintaxe do sufixo):** o índice (decisão global 3) fixa "`WF-<16 hex>` + sufixo por escrita" sem definir a sintaxe do sufixo; assumido sufixo derivado deterministicamente do identificador do passo de escrita (N3-R-PER-05) — validar na bancada.
- **L-N3-PER-3 (journal × log de trajetória):** D §4.2 deixa aberto se o journal de execução e o `log_trajetoria` do contrato são um arquivo ou dois streams correlacionados por run-id; assumido um arquivo JSONL único por run (decisão de design 1) — validar na bancada se os campos de trajetória (turnos user/assistant/tool, flag train) cabem sem poluir o journal.
- **L-N3-PER-4 (tooling de failpoints):** Python não tem biblioteca consolidada de failpoints (L-F2-1); N3-R-PER-10 assume implementação própria mínima — fidelidade a validar na bancada.
- **L-N3-PER-5 (run singleton por tarefa):** D §4.2 pergunta "um run pendente por tarefa?" e nenhuma fonte responde; v0 não impõe singleton — o lock é por run (N3-R-PER-06), não por tarefa. Decisão pendente para v0.1.
