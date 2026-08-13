# Bloco 07 — Config/credenciais (CFG) + Mock dirigido pelo ODG (MCK)

> **Status: v0-rascunho (2026-08-12).** Obedece às decisões globais de `00-indice.md`. Cobre INS-32 (config e credenciais) e INS-38 (mock/simulador de API) da matriz de insumos. Fontes: pesquisa A (I21), pesquisa F5 (harness/estado/determinismo), matriz-insumos.md.

## Escopo

**CFG:** como o CLI lê credenciais e configuração — env/arquivo/stdin, nunca flag; redaction de segredos em toda saída e artefato; base URL e defaults configuráveis; precedência única e declarada.

**MCK:** o mock de API da bancada — dirigido pelo `odg.yaml` (endpoints, constraints, erros catalogados), fixtures de estado inicial, determinismo (ids sequenciais, sem relógio real) como pré-condição da comparação por hash, stub de falhas injetáveis dirigido por cenário. O mock é componente da bancada (bloco 08), mas o contrato comportamental dele é especificado aqui; o orquestrador, o avaliador e a rubrica são do bloco 08 (BAN).

## Requisitos CFG

### N3-R-CFG-01 — Credencial entra por env/arquivo/stdin, nunca por flag

O CLI DEVE aceitar credenciais exclusivamente por (a) variável de ambiente canônica, (b) arquivo de configuração fora do diretório versionado, ou (c) stdin em pipe. É PROIBIDO aceitar segredo como flag/argumento de linha de comando (segredo em argv vaza em process list e shell history — evidência Vercel: `VERCEL_TOKEN` recomendado sobre `--token` explicitamente "para não vazar em process list"; anti-pattern "segredo em flag/env" nomeado pelo RAVI).

- origem: I21 (pesquisa A), INS-32
- tier: nucleo
- verificacao: inspeção da superfície (help/parse de args) não contém flag que aceite credencial; autenticação bem-sucedida por cada uma das 3 fontes; tentativa de passar token como argumento posicional/flag resulta em erro `usage` (exit 2), não em autenticação.

### N3-R-CFG-02 — Credencial ausente falha como `auth`, com hint que nomeia a fonte

Na ausência de credencial em qualquer fonte, o CLI DEVE falhar antes de qualquer chamada de rede com envelope `erro_protocolo` de `kind: auth` (exit 3, normativo na `x-kind-table` do `envelope.schema.json`) cujo `hint` nomeia a variável de ambiente canônica e as alternativas aceitas. É PROIBIDO solicitar segredo por prompt interativo — em modo não-interativo isso seria deadlock, e em modo humano treina vazamento em histórico.

- origem: INS-32, I21; `envelope.schema.json` x-kind-table (`auth`, exit 3)
- tier: nucleo
- verificacao: run sem credencial em nenhuma fonte → exit 3, última linha do stderr é JSON válido contra o schema com `kind: auth`, `hint` contém o nome da env var canônica; assert de que nenhuma request saiu (log do mock vazio).

### N3-R-CFG-03 — Redaction total de segredos

Nenhum valor de credencial DEVE aparecer, em nenhuma forma (integral, parcial, codificada), em: stdout, stderr, envelopes JSON, logs de debug, journal (bloco 04, N3-R-PER-xx), log de requests do mock (N3-R-MCK-06) e trajetórias persistidas da bancada (bloco 08). Posições onde o segredo é estruturalmente necessário (ex.: parâmetro form-encoded do Tiny — INS-8: "token estático como parâmetro em toda chamada") DEVEM ser mascaradas por placeholder fixo (ex.: `***`) no momento do registro, não por pós-processamento best-effort.

- origem: I21 (padrão Railway `plan`, redaction de valores sensíveis em saídas), INS-32
- tier: nucleo
- verificacao: run completa com credencial-canário de formato único (ex.: `CANARY-<32 hex>`) exercitando sucesso, erro de negócio e erro de protocolo; assert de ausência da string canário em todos os artefatos listados, incluindo representações URL-encoded e escapadas.

### N3-R-CFG-04 — Base URL configurável

A base URL da API DEVE ser configurável (env/arquivo), sobrepondo a URL documentada no ODG, sem exigir alteração de contrato N2 ou do `odg.yaml`. É o mecanismo que aponta o CLI para o mock na bancada (INS-38) e para endpoints de homologação.

- origem: INS-32, INS-38
- tier: nucleo
- verificacao: run com base URL apontada para o mock → 100% das requests registradas no log do mock têm o host do mock; nenhuma request ao host documentado no ODG.

### N3-R-CFG-05 — Precedência de config única e declarada

Todo parâmetro configurável (credencial, base URL, timeouts, defaults operacionais) DEVE obedecer a uma cadeia de precedência única, declarada na documentação do CLI e idêntica para todos os parâmetros: **flag (somente parâmetros não-sensíveis) > variável de ambiente > arquivo de configuração > default embutido**. Parâmetro sem fonte normativa para o valor default (ex.: números de backoff/timeout — L-D-5, domínio do bloco 05) usa valor inicial a calibrar na bancada, declarado como tal.

- origem: INS-32
- tier: nucleo
- verificacao: para cada parâmetro configurável, matriz de teste 2-a-2 dos níveis (setar níveis X e Y com valores distintos, assert de que o valor efetivo é o do nível de maior precedência); leitura do default quando nenhum nível seta o parâmetro.

### N3-R-CFG-06 — Introspecção da config efetiva (com redaction)

O CLI PODE expor um comando de inspeção que mostra a configuração efetiva resolvida (valor + fonte de cada parâmetro), com segredos sempre redigidos conforme N3-R-CFG-03.

- origem: INS-32 (derivação; análogo ao `railway config`)
- tier: extensao
- verificacao: comando imprime cada parâmetro com sua fonte (flag/env/arquivo/default); credencial aparece mascarada; assert de ausência do canário na saída.

## Requisitos MCK

### N3-R-MCK-01 — Mock dirigido pelo ODG

O mock DEVE ser gerado/configurado a partir do `odg.yaml` (fonte única do N1 — ADR 0004): catálogo de endpoints (método HTTP + path — INS-1), parâmetros e constraints IDL por campo (tipo, required, formato — INS-3), classificação `risk: read|write` por endpoint (INS-2) e forma do envelope de resposta da API. É PROIBIDO hardcodar comportamento de endpoint fora do ODG: comportamento que a doc não registra não existe no mock — vira lacuna (decisão global 5).

- origem: INS-38 (C §6.2), INS-1, INS-2, INS-3
- tier: nucleo
- verificacao: dado o `odg.yaml` do caso Tiny, o mock sobe sem configuração adicional por endpoint; request válida a cada endpoint do grafo retorna resposta na forma documentada; endpoint não presente no ODG → 404 do mock.

### N3-R-MCK-02 — Erros catalogados reproduzidos por condição

Para cada erro documentado no ODG (código + condição — INS-4), o mock DEVE emiti-lo quando a condição é provocada pela request: violação de constraint (campo required ausente, tipo/formato inválido) → erro de validação documentado; violação de unicidade (ex.: `numero_pedido_ecommerce` duplicado → cod 30 no Tiny) → erro de conflito documentado. A resposta de erro DEVE reproduzir a estrutura da API (código + mensagem no envelope da API, não HTTP genérico), pois é ela que alimenta o `mapa_erros` do engine (bloco 06, N3-R-ENG-xx).

- origem: INS-38, INS-4
- tier: nucleo
- verificacao: para cada erro catalogado dos endpoints exercitados na bancada, cenário que provoca a condição → resposta com o código documentado; request idêntica sem a condição → sucesso. Erros cuja condição a doc não especifica ficam fora (herdam L-GLOBAL-1 do N1 — ver L-N3-MCK-1).

### N3-R-MCK-03 — Fixtures de estado inicial, estado fresco por run

O estado do mock DEVE ser um conjunto de coleções JSON em disco (fixtures), e cada run DEVE receber estado fresco: instância nova do mock por `(cenário, trial)`, construída por recarga das fixtures + aplicação das ações de setup declaradas no cenário. É PROIBIDO reuso de estado entre runs e snapshot/restore in-memory (o reset é recarga do disco — modelo τ-bench `Env.reset()` / τ² `WorkUnit`).

- origem: F5-2
- tier: nucleo
- verificacao: dois runs do mesmo cenário partem de hash de estado idêntico; run que escreve não altera as fixtures em disco (assert de hash das fixtures antes/depois); cenário com setup declarativo → estado inicial reflete as ações de setup.

### N3-R-MCK-04 — Determinismo do mock (pré-condição da bancada)

O mock DEVE ser determinístico: ids de recursos criados sequenciais ou derivados de seed semeada; timestamps vindos de um relógio controlado pelo harness, nunca do relógio real; nenhuma fonte de aleatoriedade não semeada. Consequência verificável: a mesma sequência de requests produz o mesmo estado final bit-a-bit (hash canônico igual). Sem isto, a comparação gold↔predito por hash do estado inteiro (bloco 08) é impossível — a literatura não oferece mecanismo para ids não-determinísticos; mock determinístico é pré-condição, não opção (L-F5-3).

- origem: F5-16, L-F5-3
- tier: nucleo
- verificacao: replay da mesma sequência de requests em dois mocks frescos → serialização canônica (chaves ordenadas) + hash idênticos, incluindo ids e timestamps dos registros criados.

### N3-R-MCK-05 — Stub de falhas injetáveis dirigido por cenário

O mock DEVE suportar injeção de falhas declarada no cenário (dados, não código): por endpoint e por ocorrência (ex.: "1ª chamada a `pedido.incluir` → 500; 2ª → sucesso"), nos tipos **429** (com header `Retry-After` em segundos ou HTTP-date), **500/5xx**, **timeout** (resposta que nunca chega, disparando o timeout do cliente — bloco 05) e **duplicata de efeito** (escrita aplicada com resposta perdida — o caso que gera o estado `incerto` do workflow). A injeção DEVE ser determinística: mesma seed/cenário → mesma sequência de falhas. Quantidades e distribuições além do declarado (ex.: taxa aleatória de falha) ficam fora do v0 — valor inicial a calibrar na bancada.

- origem: INS-38 + F5 (harness como pré-condição de `(a)`; números de transporte a calibrar — INS-31/L-D-5); escopo atribuído ao bloco
- tier: nucleo
- verificacao: cenário com injeção de 429 → CLI observa `Retry-After` (log do mock registra o header enviado); cenário com timeout pós-escrita → log mostra a escrita aplicada e o CLI entra em `incerto`; re-execução do cenário reproduz a mesma sequência de falhas na mesma ordem.

### N3-R-MCK-06 — Log de requests e declaração read/write

O mock DEVE registrar por run o log completo de requests (método, path, payload, headers não-sensíveis — credencial mascarada conforme N3-R-CFG-03), e cada endpoint DEVE declarar se muta estado (derivado de `risk: read|write` do ODG — INS-2). O log é o insumo do replay do ambiente predito e do diagnóstico de falhas (bloco 08); só writes entram no replay (modelo `mutates_state` do τ²).

- origem: F5-19, INS-2
- tier: nucleo
- verificacao: run com leituras e escritas → log contém todas as requests na ordem, cada uma rotulada read/write conforme o ODG; assert de ausência do canário de credencial no log (com N3-R-CFG-03); replay filtrado por write contém exatamente as requests de escrita.

## Rastreio de instruções

Fonte pesquisa A: **I21** → N3-R-CFG-01, N3-R-CFG-02, N3-R-CFG-03.

Fonte matriz: **INS-32** → N3-R-CFG-01..06. **INS-38** → N3-R-MCK-01, MCK-02, MCK-05.

Fonte pesquisa F5 (24 instruções — as do harness/orquestrador/avaliação pertencem ao bloco 08; aqui só as que tocam mock/estado/determinismo):

- F5-01 (componentes desacoplados) → bloco 08 (BAN); o mock é um dos componentes, contrato comportamental em N3-R-MCK-01.
- **F5-02** (estado fresco por run) → N3-R-MCK-03.
- F5-03 (cenário como dados) → bloco 08; MCK-03/MCK-05 consomem os campos de setup e injeção desse formato.
- F5-04, F5-05, F5-06, F5-07 (guardas, validação de envelope, persistência de runs, re-scoring) → bloco 08; fora do escopo CFG/MCK.
- F5-08..F5-13 (simulador HITL, personas, ablação No-User) → bloco 08 (e bloco 03 para o canal HITL do CLI); fora do escopo.
- F5-14, F5-15, F5-17, F5-18 (hash do estado, gold por replay, auto-validação, efeitos colaterais) → bloco 08; N3-R-MCK-04 é a pré-condição de determinismo que elas assumem.
- **F5-16** (ids/timestamps determinísticos) → N3-R-MCK-04.
- **F5-19** (log de requests, mutates_state) → N3-R-MCK-06.
- F5-20..F5-24 (pass^k, custo, juiz, reprodutibilidade) → bloco 08; fora do escopo.

## Lacunas

- **L-N3-CFG-1 (formato):** nome da env var canônica, local e formato do arquivo de configuração não têm fonte normativa (INS-32 é insumo ausente em todas as fontes). Decisão de design N3 a registrar na Fase 2; o requisito fixa o comportamento (fontes, precedência, nunca flag), não os nomes.
- **L-N3-MCK-1 (cobertura):** o catálogo de erros do ODG é parcial por lacuna da própria doc da API (L-GLOBAL-1 do N1). O mock só reproduz o catalogado; comportamento da API real fora do catálogo é desconhecido por construção — mitigação (validação contra API real) é extensão v0.1+ (`09-extensoes.md`).
- **L-N3-MCK-2 (formato):** a sintaxe declarativa da injeção de falhas no cenário (campos, gramática de "n-ésima chamada") não existe em nenhuma fonte — desenho próprio, a definir junto ao formato de cenário do bloco 08.
- **L-N3-MCK-3 (insumo):** parcialmente resolvida (2026-08-12): `casos/tiny/odg/odg.yaml` existe (197 nós, gerado pelo pipeline do N1), mas é **estrutural** — nós/arestas/lacunas, sem os metadados enriquecidos v3.1 (catálogo de erros, constraints por campo), que vivem nos modelos Markdown de `tests/tiny/modelos/`. A bancada v0 usa os dois; o enriquecimento do `odg.yaml` pelo pipeline é melhoria do N1, fora do escopo aqui.

## Interfaces com outros blocos

- **Bloco 04 (PER):** journal e ledger são alvos de redaction (N3-R-CFG-03); o mock não persiste journal.
- **Bloco 05 (TRA):** consome a injeção de N3-R-MCK-05 para exercitar backoff/`Retry-After`/timeout; números de backoff são dele.
- **Bloco 06 (ENG):** consome as respostas de erro de N3-R-MCK-02 via `mapa_erros`.
- **Bloco 08 (BAN):** instancia o mock por `(cenário, trial)` (N3-R-MCK-03), depende do determinismo (N3-R-MCK-04) para a comparação por hash e do log de requests (N3-R-MCK-06) para replay e diagnóstico.
