# Spec N3 v0 — Bloco 02: Superfície do CLI (TAG SUP)

> **Status: v0-rascunho (2026-08-12).** Consolida só após bancada (`metodologia/ciclo-aperfeicoamento.md`). Decisões globais e formato de requisito: `00-indice.md`.
>
> **Escopo do bloco:** gramática de comandos e flags do CLI no vertical slice `criar-pedido`; mapeamento slot→flag a partir dos slots do contrato N2; `--json` obrigatório; modos `--agent`/`--non-interactive` com erro tipado quando input humano seria necessário; convenção de exit codes alinhada à `x-kind-table` do envelope v0.2; `--help` parsível; meta-testes de superfície com cobertura de 100% da árvore de comandos.
>
> **Fontes:** `metodologia/pesquisas/2026-08-12-nucleo3/pesquisa-A-clis-referencia.md`, `pesquisa-F1-conformidade-contrato.md`, `metodologia/nucleo-2/formato/envelope.schema.json` (v0.2), contrato de referência `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml`, matriz `matriz-insumos.md` (INS-28, 34, 35, 36).

## 0. Ponto de partida ancorado

O contrato v033 define 17 slots com `classe` tipada (`informable`, `requestable`, `inferivel`, `derivavel`) e `obrigatorio_no_pivot` (`contrato-criar-pedido.v033.yaml:71-245`); é dessa lista — e só dela — que a superfície de flags deriva. O envelope v0.2 já normatiza o que atravessa a superfície: outcomes `ok | erro | previa | dry_run`, regra de canais ("outcomes ok/previa/dry_run saem no stdout com exit 0; envelopes de erro saem em uma linha JSON na última linha do stderr com o exit code do kind") e a `x-kind-table` kind→exit_code/retryable, só-aditiva (`envelope.schema.json:13-27`). A pesquisa A fixa o divisor de mercado: o CLI agent-first trata o agente como consumidor de contrato — `--json` enforced (RAVI: mandato com meta-teste em CI), erro tipado `TTY_REQUIRED`/`CONFIRMATION_REQUIRED` com a alternativa nomeada (pscale, Supabase `NonInteractiveError`), `--help` completo o bastante para o "teste do agente cego" (RAVI), e comandos de negócio consolidados em vez de wrap 1:1 de endpoint (pesquisa A §9, §10.1).

A árvore de comandos do vertical slice v0 tem exatamente uma folha de negócio: `criar-pedido` (contrato `tiny.v2.pedido.criar`). Comandos de sessão (`--resume` e o transporte da disposição HITL) são superfície consumida aqui mas especificados no bloco 03 (SES).

## Requisitos

### N3-R-SUP-01 — Comando de negócio, não wrap de endpoint

O CLI DEVE expor comandos de negócio derivados 1:1 dos contratos N2 carregados (um comando por contrato, nome em kebab-case derivado do id/título do contrato — `tiny.v2.pedido.criar` → `criar-pedido`), e NÃO DEVE expor comandos que mapeiem 1:1 endpoints da API (ex.: `pedido-incluir`, `contatos-pesquisar`). Endpoints internos do workflow (P1–P9) são detalhe de execução, nunca superfície.

- origem: INS-28 (G-E-1); pesquisa A §9 marcador 10 e §10.1-10 (I9: workflow consolidado > endpoint; anti-pattern wrap 1:1)
- tier: nucleo
- verificacao: `<cli> --help` lista `criar-pedido` e nenhum comando cujo nome corresponda a um endpoint do ODG (`*.incluir`, `*.pesquisar`, `*.obter`); a execução de `criar-pedido` dispara o workflow completo do contrato (verificado pelo journal — bloco 04), não uma chamada isolada.

### N3-R-SUP-02 — Mapeamento slot→flag

Todo slot do contrato com `classe: informable` ou `classe: requestable` DEVE ter uma flag correspondente `--<slot>` que preenche o slot diretamente, pulando a etapa de coleta. Slots `inferivel`/`derivavel` PODEM ter flag de override (o valor fornecido vence a inferência e é registrado como tal). Slot `derivavel` com `gerado_por: cli` (ex.: `numero_pedido_ecommerce`, chave `WF-<16 hex>`) NÃO DEVE ter flag — "humano nunca é fonte de chave técnica". Para o contrato v033, o conjunto mínimo obrigatório é: `--cliente` (cliente.nome), `--cliente-codigo` (cliente.codigo), `--item` (itens[], ver N3-R-SUP-03), `--forma-pagamento`, `--situacao`, `--id-lista-preco`, `--id-vendedor` (overrides dos inferíveis).

- origem: INS-28 (G-E-1); slots do contrato v033 linhas 71-245 (classes e `gerado_por: cli` na linha 162-167)
- tier: nucleo
- verificacao: para cada slot informable/requestable do contrato, `--help` da folha documenta a flag; `--numero-pedido-ecommerce` (ou equivalente) é rejeitado com kind `usage`; execução com todas as flags de slots obrigatórios preenchidas não emite pergunta de coleta (a única parada possível é o gate HITL).

### N3-R-SUP-03 — Slots repetidos e compostos

Slots de coleção (`itens[]`) DEVEM ser aceitos por flag repetível (uma ocorrência por elemento) com subcampos nomeados obrigatórios conforme o contrato (no v033: produto, quantidade; opcionais: valor_unitario, unidade, descricao). Valor mal formado ou subcampo desconhecido DEVE falhar em parse, kind `usage`, exit 2 — a chamada não aconteceu. A sintaxe concreta dos subcampos (pares `chave=valor` vs JSON inline) é decisão de design registrada como lacuna L-N3-SUP-1; qualquer que seja, DEVE estar documentada no `--help` com exemplo executável.

- origem: INS-28; contrato v033 slots `itens[].*` (linhas 99-157); `x-kind-table` kind `usage` ("parse de argumentos... a chamada não aconteceu", `envelope.schema.json:17`)
- tier: nucleo
- verificacao: `--item` repetido 2× produz plano com 2 itens no envelope `previa`/`dry_run`; `--item` com subcampo inexistente ou quantidade não numérica sai com exit 2, envelope `erro` na última linha do stderr com kind `usage`, e nenhuma chamada HTTP é feita (asserção sobre o mock — bloco 07).

### N3-R-SUP-04 — `--json` obrigatório e separação de canais

Todo comando da árvore DEVE aceitar `--json`. Em modo máquina (flag `--json`, `--agent`/`--non-interactive`, ou stdout não-TTY), a saída estruturada é sempre o envelope: stdout contém exclusivamente um único documento JSON válido contra o `envelope.schema.json` (outcomes `ok`/`previa`/`dry_run`, exit 0) ou nada, caso de erro; envelopes de erro saem como uma linha JSON na última linha do stderr com o exit code do kind. Progresso, warnings de execução e logs NUNCA poluem stdout. No v0 não existe modo de saída humana formatada para o comando de negócio: o envelope JSON é a única saída estruturada; o único render legível permitido é o da prévia em TTY, especificado em N3-R-SES-04/05 (dono do caminho humano).

- origem: F1-3 (parcial — a propriedade de superfície); INS-35; pesquisa A §10.1-1/2 (RAVI: `--json` enforced, "stdout is reserved for the command payload only"); regra de canais normativa em `envelope.schema.json:14` (`x-kind-table.description`)
- tier: nucleo
- verificacao: em cenário de sucesso com `--json`, stdout parseia integralmente como um único documento JSON e valida contra o schema do outcome; em cenário de erro, stdout está vazio e a última linha do stderr é o envelope de erro; em ambos, nenhum bytes fora desses documentos aparece no canal errado.

### N3-R-SUP-05 — Modos `--agent` e `--non-interactive` de primeira classe

O CLI DEVE ter flags globais `--agent` e `--non-interactive` (equivalentes no v0) e DEVE detectar ambiente não-interativo (stdout/stdin sem TTY, CI) tratando-o como não-interativo mesmo sem flag. Em modo não-interactive: modo máquina é forçado (N3-R-SUP-04) e prompt interativo é PROIBIDO — qualquer situação que exigiria input humano resolve por flag, por disposição de sessão (bloco 03) ou pelo erro tipado de N3-R-SUP-06.

- origem: INS-34; pesquisa A §9 marcador 5 e §10.1-6 (Vercel: detecção de agente → non-interactive default; Supabase: `--agent` força JSON e proíbe prompt; clig.dev: prompts só com TTY)
- tier: nucleo
- verificacao: execução em PTY desligado (stdin/stdout pipe, sem flags) comporta-se como `--non-interactive`; execução com `--agent` jamais bloqueia em leitura de stdin (teste com stdin fechado: o comando termina, não pendura).

### N3-R-SUP-06 — Erro tipado quando input humano seria necessário

Quando a execução em modo não-interactive atingir ponto que exige input humano sem meio de obtê-lo — pergunta de slot `requestable` esgotada (ex.: `itens[].quantidade` ausente) ou gate HITL sem flag de bypass — o CLI DEVE terminar com erro tipado: kind `confirmation_required`, exit 8, envelope de erro na última linha do stderr cujo `hint` nomeia a alternativa executável (a flag que faltou, ex.: `--item ... quantidade=N`, ou a flag de bypass cuja política é do bloco 03, ex.: `--yes`). Retentativa idêntica sem a flag DEVE reproduzir o mesmo erro ("agente que retenta sem a flag bate num muro, não num gatilho" — `envelope.schema.json:23`).

- origem: INS-34; `x-kind-table` kind `confirmation_required` (`envelope.schema.json:23`); pesquisa A §7 (pscale `TTY_REQUIRED`: "use the JSON alternative in next_steps") e §6 (Supabase `NonInteractiveError` com `suggestion`)
- tier: nucleo
- verificacao: cenário sem TTY, sem `--yes`, com quantidade ausente: exit 8, envelope com kind `confirmation_required` e `hint` citando a flag corretiva; repetir a mesma invocação produz o mesmo exit e o mesmo kind (asserção de igualdade estrutural nos dois envelopes).

### N3-R-SUP-07 — Exit codes: a `x-kind-table` é a tabela do CLI

A convenção de exit codes do CLI DEVE ser exatamente a `x-kind-table` do envelope v0.2 (`envelope.schema.json:13-27`): 0 para `ok`/`previa`/`dry_run` (stdout); 1 internal, 2 usage, 3 auth, 4 not_found, 5 timeout, 6 rate_limit, 7 conflict, 8 confirmation_required, 9 unavailable, 10 parse, 11 validation. A tabela é só-aditiva: código existente nunca muda de significado nem de número; kind novo entra com código novo. Todo exit não-zero DEVE vir acompanhado do envelope de erro do kind correspondente. (Decisão consciente: a tabela do envelope — entregue por INS-24 — prevalece sobre `sysexits`; a coerência pedida por F1-5 é com esta tabela, não com classes BSD. Divergência de numeração registrada, não acidental.)

- origem: F1-5 (adaptado: tabela = `x-kind-table`, não sysexits — ver L-F1-4 resolvida pelo envelope v0.2); INS-35 (A I17); G-E-8
- tier: nucleo
- verificacao: para cada kind alcançável no vertical slice (no mínimo: usage, auth, confirmation_required, timeout, unavailable, validation), cenário da bancada declara o exit esperado e o harness assere o código real e o kind do envelope — nenhum exit fora da tabela, nenhum exit 0 em falha (contraexemplo Turso "not logged in" com exit 0, pesquisa A §3).

### N3-R-SUP-08 — `--dry-run` na folha de escrita

A folha de negócio com pivot de escrita DEVE aceitar `--dry-run`: executa tudo até a fronteira do pivot (todas as leituras, montagem do plano), não envia NENHUMA escrita, emite outcome `dry_run` no stdout com exit 0 e declara a fronteira no campo `fronteira` (forma normativa: `$defs/dry_run`, `envelope.schema.json:260-270`).

- origem: `$defs/dry_run` do envelope v0.2 (L-D-2 entregue); pesquisa A §10.1-5 (dry-run disponível em mutação; Railway `config plan` como referência de plano-sem-escrita)
- tier: nucleo
- verificacao: execução com `--dry-run` contra o mock: outcome `dry_run` valida no schema, exit 0, e o mock registra zero chamadas aos endpoints de escrita (P7/P8) — asserção sobre o log do mock; o `plano` emitido é estruturalmente igual ao da execução com gate HITL (mesmo `plano_hash` para mesmos slots).

### N3-R-SUP-09 — `--help` parsível em 100% dos nós (teste do agente cego)

Todo nó da árvore (raiz e cada folha) DEVE responder a `--help` com exit 0 e saída não-vazia contendo, no mínimo: sinopse de uso, tabela de flags (nome, tipo, obrigatoriedade, default, constraint e o slot do contrato que alimenta), exemplos executáveis e tabela ON ERROR (kind/código → causa → correção). O help da folha de negócio DEVE ser suficiente para um agente sem contexto operar o comando corretamente só lendo-o ("teste do agente cego", RAVI). O help em si NÃO é envelope JSON — é documento legível; a introspecção máquina-legível é N3-R-SUP-11.

- origem: F1-4; INS-36 (parte núcleo: help rico — I19); pesquisa A §8 (RAVI: help como contrato comportamental, 14-16 seções canônicas, "bloqueia entrega se falhar") e §10.1-8
- tier: nucleo
- verificacao: meta-teste itera todos os nós: `--help` exit 0, saída não-vazia, e contém as seções obrigatórias (asserção por marcadores de seção); cobertura = 100% dos nós da árvore; o teste falha se uma flag aceita pelo parser não estiver documentada no help (cruzamento parser × help).

### N3-R-SUP-10 — Meta-testes de superfície com cobertura total, enforced

A bancada DEVE incluir meta-testes de superfície que caminham a árvore completa de comandos (a partir de `--help` ou de índice máquina-legível) e, para cada folha executável, asseveram: (i) em modo máquina, stdout é um único JSON válido que valida contra o schema do outcome correspondente; (ii) exit 0 ou código documentado na `x-kind-table`; (iii) stderr não vaza para stdout; (iv) `--help` conforme N3-R-SUP-09. Cobertura DEVE ser 100% das folhas; falha de cobertura ou de conformidade DEVE quebrar a build (modelo RAVI `json-coverage.test.ts`). O harness genérico que executa esses meta-testes é especificado no bloco 08 (BAN).

- origem: F1-3, F1-4 (parte de verificação); INS-35 (A I17: meta-testes de conformidade); pesquisa A §8 (RAVI: mandato `--json` enforced em CI)
- tier: nucleo
- verificacao: introduzir propositalmente uma folha sem `--json` conforme (teste de mutação da superfície) faz o meta-teste falhar; relatório da bancada registra cobertura = folhas testadas / folhas descobertas = 100%.

### N3-R-SUP-11 — Introspecção máquina-legível offline (extensão)

O CLI PODE ter comando de introspecção `schema` que emite, sem auth e sem rede, documento máquina-legível descrevendo a árvore: comandos, flags por comando (tipo, slot, constraint, default), outcomes e kinds. Se existir, o documento DEVE validar contra um schema próprio versionado e DEVE ser cruzado com a árvore real em meta-teste (toda folha introspetada existe e responde; toda folha existente é introspetável). Ausência do comando não viola o núcleo v0.

- origem: F1-6; INS-36 (parte extensão: introspecção rica); contrato v033 `saidas_n2.introspeccao_gerada` ("comando `schema` (funciona sem auth/rede)", linhas 914-916); pesquisa A §7 (pscale `agent-guide`), §2 (gh `--json` sem argumento lista campos)
- tier: extensao
- verificacao: `<cli> schema` offline (rede bloqueada no teste) sai exit 0 com JSON que valida contra o meta-schema de introspecção; meta-teste de cruzamento passa sem divergência em nenhuma direção.

### N3-R-SUP-12 — Seleção de campos e completions (extensão)

O CLI PODE oferecer seleção/projeção de campos da saída (estilo `--json <campos>`/`--jq` do gh) e completions de shell geradas. Nenhum requisito de núcleo depende delas; em v0 a saída é o envelope integral, sempre.

- origem: INS-36 (parte extensão); pesquisa A §2 (gh `--json`/`--jq`/completions), §5 (Railway completions)
- tier: extensao
- verificacao: se implementada a projeção, o documento projetado segue válido contra o subschema correspondente ou declara content-type próprio; completions instaladas não alteram exit codes nem saídas (regressão por SUP-04/07).

## Interfaces com outros blocos

- **Bloco 03 (SES):** dono de `--resume <run-id>`, do id de run e do transporte da disposição HITL (`confirmar|corrigir|trocar-candidato|cancelar`), e da política de bypass do `--yes` por banda de risco (L-D-4). Este bloco apenas reserva as flags na gramática global (N3-R-SUP-05/06 referenciam, não definem a política).
- **Bloco 04 (PER):** journal e ledger que N3-R-SUP-01/08 usam como evidência de execução; fingerprint/`plano_hash` consumido por N3-R-SUP-08.
- **Bloco 06 (ENG):** emissor de envelope e self-check de schema em runtime (F1-1/F1-2) — a superfície assume que todo envelope que chega ao stdout já passou pelo gate do emissor; execução da fronteira do `--dry-run` é da engine.
- **Bloco 07 (CFG/MCK):** credenciais via env/arquivo, nunca em flag (A I21) — a gramática deste bloco deliberadamente não tem flag de segredo; o mock fornece as asserções de "nenhuma chamada de escrita" de N3-R-SUP-03/08.
- **Bloco 08 (BAN):** harness dos meta-testes (N3-R-SUP-10) e cenários que declaram exit esperado (N3-R-SUP-07); RTM gerada por script (F4).
- **Bloco 01 (ARQ):** política de compatibilidade só-aditiva do envelope, da qual N3-R-SUP-07 é projeção na superfície.

## Rastreio de instruções

Instruções da pesquisa F1 (fonte deste bloco):

- **F1-1** (self-check de schema antes de emitir) → bloco 06 (ENG, emissor de envelope). Não é superfície: é propriedade do emissor; a superfície consome o resultado (N3-R-SUP-04 assume envelope válido). Roteada, não descartada.
- **F1-2** (violação de schema = erro interno, nada na stdout) → bloco 06 (ENG); coerente com N3-R-SUP-04/07 (stdout vazio em erro, kind `internal`, exit 1). Roteada.
- **F1-3** (meta-teste: árvore completa, JSON válido, schema do outcome, stderr não vaza) → **N3-R-SUP-10** (e a propriedade de canal em N3-R-SUP-04).
- **F1-4** (`--help` exit 0, não-vazio, 100% dos nós) → **N3-R-SUP-09** (formato) e **N3-R-SUP-10** (cobertura).
- **F1-5** (tabela de exit codes documentada; cenário declara exit esperado, harness assere) → **N3-R-SUP-07**, com adaptação registrada: a tabela normativa é a `x-kind-table` do envelope v0.2 (INS-24 entregue), não `sysexits`; a cláusula "cenário declara exit esperado" é executada pelo harness do bloco 08.
- **F1-6** (introspecção offline valida contra schema próprio + cruzamento com a árvore) → **N3-R-SUP-11** (tier extensão, por decisão de fatiamento do índice: introspecção rica é v0.1+).
- **F1-7, F1-8, F1-9, F1-10** (goldens: versionados, comparação semântica, determinismo/redaction, regeneração explícita) → bloco 08 (BAN: goldens da bancada). Fora do escopo SUP; roteadas.
- **F1-11 a F1-16** (suíte de conformidade: dados declarativos, tiers, auto-verificação, relatório reproduzível, versionamento pinado, granularidade) → bloco 08 (BAN). Roteadas.
- **F1-17** (mock dirigido pelo ODG + interações como artefatos de contrato) → bloco 07 (MCK) e 08 (BAN). Roteada.
- **F1-18** (gate binário de release estilo can-i-deploy) → bloco 08 (BAN). Roteada.

Insumos da matriz atribuídos a este bloco (índice §Blocos):

- **INS-28** (superfície: comandos, flags, slot→flag) → N3-R-SUP-01, 02, 03.
- **INS-34** (detecção de ambiente + não-interativo de primeira classe + erro TTY_REQUIRED-like) → N3-R-SUP-05, 06.
- **INS-35** (códigos do CLI + exit codes + meta-testes de conformidade) → N3-R-SUP-04, 07, 10. O catálogo de códigos de erro do CLI é o conjunto de kinds da `x-kind-table` (já normativo); código de domínio por erro de negócio é formato N2, não deste bloco.
- **INS-36** (descobribilidade) → parte núcleo: N3-R-SUP-09 (help rico); parte extensão: N3-R-SUP-11 (introspecção), N3-R-SUP-12 (completions/projeção). AGENTS.md/skill gerados junto com o CLI (I20) → bloco 09 (extensões).

Pesquisa A (sem instruções numeradas; critérios §10.1 consumidos como origem): §10.1-1 → SUP-04; §10.1-2 → SUP-04; §10.1-4 → SUP-07; §10.1-5 → SUP-08; §10.1-6 → SUP-05/06; §10.1-8 → SUP-09; §9.10/§10.1-10 → SUP-01. Critérios §10.1-3 (envelope com próximo passo), 7 (idempotência), 9 (paginação), 11 (artefatos de ecossistema): fora da superfície — roteados a ENG/BAN (envelope/next_steps), PER/ENG (idempotência), 09-extensoes (paginação de comandos de leitura não existe no slice; ecossistema).

## Lacunas

- **L-N3-SUP-1 (sintaxe de slots repetidos/compostos):** nenhuma fonte normatiza a sintaxe concreta de `--item` (pares `chave=valor`, JSON inline, ou flags prefixadas). Valor inicial a calibrar na bancada com o consumidor-alvo (LLM pequena 0.8B — legibilidade e taxa de erro de formatação como métricas).
- **L-N3-SUP-2 (convenção de nome de flag para slots aninhados):** o mapeamento `cliente.codigo` → `--cliente-codigo` (kebab-case, `.`/`[]` removidos) é convenção adotada neste bloco sem fonte normativa; se a bancada mostrar colisão ou ambiguidade, a convenção é revista e a decisão registrada (ADR ou nota neste bloco).
- **L-N3-SUP-3 (forma da introspecção máquina-legível):** o mercado oferece duas formas — `--help --json` por nó (metabase-cli) e comando dedicado (`pscale agent-guide`, `schema` do contrato v033). Este bloco adota o comando `schema` (único candidato com âncora no contrato), mas a forma definitiva é decisão de design da extensão, a validar quando N3-R-SUP-11 for promovida.
