# Pesquisa D — Peças do runtime executor (engenharia)

**Data:** 2026-08-12
**Frente:** D do estudo pré-N3 ("o que é implementação de excelência de CLI agent-first")
**Método:** pesquisa web (fontes acessadas de fato, citadas inline) + análise ancorada nos artefatos locais do projeto (contrato N2 v0.1, envelope normativo, pipeline N1).
**Escopo:** o memory-bank identificou as peças de runtime: controlador FSM, transporte, geradores (render/Arazzo/introspecção), persistência, linter (`memory-bank/activeContext.md:28`). Esta frente pesquisa como implementar cada uma com excelência e, para cada peça, **o que ela precisa RECEBER do contrato N2 / do ODG N1** para funcionar — insumo direto do gap-check seguinte.

---

## 0. Ponto de partida ancorado

O contrato N2 já é quase um executável em potencial. No exemplo canônico (`metodologia/nucleo-2/formato/contrato-pedido-criar.v0.1.yaml`):

- **FSM declarada em dados**: estados `coletando → resolvendo → aguardando_hitl → executando → verificado`, mais `incerto` alcançável "de qualquer" estado em "timeout/falha de rede após envio de escrita" (linhas 420–450). Nota explícita: "Persistida a cada transição (enum + avancar; o journal sem engine)" (linha 422) — ou seja, **o formato do estado existe, a engine não**.
- **Recuperação de `incerto` por pivot**, com `busca_conteudo` (endpoint + parâmetro blocking-key) e regras ("achou → adota o id; não achou → reenvia com a MESMA chave") (linhas 452–481).
- **Classificação de passos por risco**: `classe_risco` (read-only/write) × `helland` (retriable/pivot/pivot_proprio) × `gate` (linhas 259–378), com gates nomeados e cobertura (linhas 383–394).
- **Idempotência emulada**: campo-chave `numero_pedido_ecommerce`, formato `WF-<uuid curto>`, regra de reenvio com a mesma chave (linhas 649–658).
- **Retry decidido por tabela do CLI, nunca pelo modelo** (linhas 626–630); **erro em 2 canais** com `retentar_com` de aplicabilidade rotulada (linhas 555–577; normativo em `metodologia/nucleo-2/formato/envelope.schema.json:70-144`).
- **Prévia única (gate HITL)** com conteúdo obrigatório, comandos `[confirmar|corrigir|trocar-candidato|cancelar]` e **expiração** (contrato linhas 632–647; `envelope.schema.json:146-225`).

Conclusão de partida: o N2 entrega a *política*; a pesquisa abaixo define a *engenharia* de cada peça que a executa.

---

## 1. Controlador FSM executável (com estado `incerto`)

### 1.1 O que a excelência exige

**FSM como dados, não como código espalhado.** A FSM do contrato (estados, transições, condições) deve ser carregada do YAML e interpretada por uma engine genérica — a mesma engine serve qualquer contrato. XState é a referência mainstream: máquina declarativa (estados, transições com guardas, ações entry/exit), ator que a executa, e — decisivo para nós — **snapshot serializável** ([Stately, Persistence](https://stately.ai/docs/persistence)).

**O estado `incerto` é transversal.** No contrato, a transição `{ de: qualquer, para: incerto }` (linha 449) modela o caso pior de distributed systems: a escrita foi enviada e a resposta se perdeu — o mundo pode ou não ter mudado. A excelência aqui não é "tratar erro", é **nunca reenviar escrita cegamente**: a saída de `incerto` passa obrigatoriamente por `busca_conteudo` (read com blocking-key) antes de qualquer reenvio (contrato linhas 452–463). Isso é o padrão documentado para workflows de agentes: mutações exigem idempotency key e "never naively retry" ([Augment, Async AI agent workflows — Tool Execution Failures](https://www.augmentcode.com/guides/async-ai-agent-workflows)).

**Guardas e eventos explícitos.** Cada transição do contrato tem `condicao` ("plano aprovado", "P9 confirma"). A engine precisa de: (a) eventos tipados (`RESOLVIDO`, `PREVIA_EMITIDA`, `APROVADO`, `REJEITADO`, `PIVOT_ENVIADO`, `PIVOT_CONFIRMADO`, `TIMEOUT_POS_ESCRITA`, `BUSCA_CONTEUDO_ACHOU/NAO_ACHOU`); (b) guardas que avaliam a condição contra o contexto; (c) recusa de evento inválido no estado atual (transição não declarada = erro de programação, não comportamento). XState dá isso nativamente; numa engine própria mínima (a FSM tem 6 estados), uma tabela `{(estado, evento) → (estado', ação)}` + validação basta — mas a tabela deve ser **gerada do contrato**, não escrita à mão.

**Invocations recomeçam, ações não.** Na restauração de uma máquina persistida, "actions will not be re-executed, because they are assumed to have been already executed. However, invocations will be restarted" ([Stately, Persistence](https://stately.ai/docs/persistence)). Tradução para o nosso runtime: chamadas HTTP modeladas como *invocations* de um estado são refeitas no resume; efeitos já confirmados (registrados no journal) não. Isso só é seguro se o transporte garantir idempotência — acoplamento direto com a peça 2.

### 1.2 O que o controlador precisa RECEBER

Do contrato N2:
- `fsm.estados` + `fsm.transicoes` (com `condicao` por transição) — contrato linhas 422–450.
- `recuperacao_incerto[]`: por pivot, `busca_conteudo.endpoint` + `parametro` + `regra[]` (achou/não-achou/escala-HITL) — linhas 453–481.
- Classificação por passo: `helland: retriable|pivot|pivot_proprio` e `gate` — é o que decide se `TIMEOUT_POS_ENVIO` vai para retry cego (read-only) ou para `incerto` (write) — linhas 259–378.
- `retry.decisor: cli_por_tabela` e `retry.budget` ("2–3 tentativas com correção; esgotou → HITL") — linhas 626–630.
- `mapa_erros[]`: (endpoint, codigo_api, padrão de mensagem) → `codigo_n2`, `retentar_com.aplicabilidade`, `acao` — linhas 581–624. Sem ele, a transição `executando → verificado | incerto | aguardando_hitl` não tem como classificar o outcome.

Do ODG N1:
- Erros documentados por endpoint (`errors` nos modelos) que alimentam o `mapa_erros` — ex.: cod 30 "já existe" (contrato linha 339 citando `M:incluir-pedido.md:errors`).
- Arestas `produces` para derivar `next_steps` no sucesso (contrato linha 545).

De runtime (não vem de N1/N2 — registrar como insumo de runtime):
- Emissor de eventos (o transporte traduz respostas HTTP em eventos da FSM).
- Interpretador de `condicao` (as condições hoje são strings em prosa, ex.: "plano aprovado" — **lacuna de formato**: o contrato não define linguagem de guarda executável; o runtime terá que mapear condições por nome convenção, ou o N2 precisa tipar as condições).

---

## 2. Transporte HTTP com retry seguro e idempotência

### 2.1 O que a excelência exige

**Dois canais, dois comportamentos.** O envelope normativo já separa: canal protocolo ("nada aconteceu: timeout, 5xx, DNS") vs canal negócio ("retorno.status='Erro'") (`envelope.schema.json:122-144`). No transporte isso vira: **classificar a resposta antes de decidir retry**. A tabela de classificação consolidada na literatura: 2xx = sucesso; 429 = rate limit (honrar `Retry-After`); 5xx/timeout = transitório; 4xx (exceto 429) = falha de payload/auth que retry não repara ([Webhook Tester, Retry best practices — tabela de classificação](https://webhooktest.net/blog/webhook-retry-best-practices)).

**Retry cego só para read-only; escrita em protocolo → `incerto`.** Regra já normativa no projeto (`envelope.schema.json:124`: "Retry cego seguro APENAS para read-only; escrita em protocolo → estado incerto"). A escada de degradação recomendada em produção: (1) retry com backoff exponencial + jitter para 5xx/timeout; (2) honrar `Retry-After` em 429; (3) circuit breaker; (4) cache para read-only; (7) dead-letter/HITL após esgotamento ([Augment, Graceful Degradation Ladder](https://www.augmentcode.com/guides/async-ai-agent-workflows)).

**Backoff com jitter é o padrão, não backoff puro.** O artigo clássico da AWS mostra com simulação que backoff exponencial sem jitter mantém "rajadas" de retries sincronizados; **full jitter** (`sleep = random_between(0, min(cap, base * 2^attempt))`) corta o trabalho total pela metade em contenção ([AWS Architecture Blog, Exponential Backoff And Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)). Defaults de referência para cliente: 3 tentativas, base 100ms, cap 30s, jitter ±25%, retry budget ~10% do QPS ([Gravity, AI Agent Fallback and Retry Playbook](https://gravity.fast/blog/ai-agent-fallback-and-retry/) — blog de vendor, usar como referência secundária, não normativa).

**`Retry-After` vence a política local.** Header padronizado (segundos ou HTTP-date) usado em 429 e 503 ([MDN, Retry-After](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After)); o envelope já prevê isso no `hint` de `erro_protocolo` ("Retry-After do servidor vence política local", `envelope.schema.json:139`). O transporte precisa parsear as duas sintaxes e fazer clamp contra um teto local.

**Idempotency-Key: o cliente gera, a chave sobrevive ao retry.** O padrão da indústria (Stripe): chave gerada pelo cliente (UUID v4), enviada em todo retry da *mesma operação lógica*; o servidor deduplica e devolve o resultado original — inclusive erros 500 salvos ([Stripe, Idempotent requests](https://docs.stripe.com/api/idempotent_requests)). Há draft IETF do header `Idempotency-Key` para tornar POST/PATCH tolerantes a falha ([IETF draft-ietf-httpapi-idempotency-key-header](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/)). **Mas o projeto já constatou: "a API raramente ajuda"** (contrato linha 651) — Tiny não aceita `Idempotency-Key`; a idempotência é **emulada** com campo de negócio (`numero_pedido_ecommerce`, duplicata rejeitada cod 30) + busca de conteúdo (contrato linhas 649–658). A lição transferível: chave única **por operação lógica**, persistida no journal, reusada em todo reenvio; quando a API não deduplica, a dedupe é `busca_conteudo` + campo de negócio. Em workflows de agente, a chave canônica é `(run_id, step_index, action_type)` ([Augment](https://www.augmentcode.com/guides/async-ai-agent-workflows)) — para o CLI, `WF-<uuid>` por execução de tarefa cumpre o mesmo papel (decisão D-7, contrato linha 691).

**Timeout configurável e fail-fast.** clig.dev: "Make things time out. Allow network timeouts to be configured, and have a reasonable default so it doesn't hang forever" ([clig.dev — Robustness](https://clig.dev/)). Sem timeout, não existe o evento `TIMEOUT_POS_ESCRITA` que alimenta `incerto`.

### 2.2 O que o transporte precisa RECEBER

Do contrato N2:
- `classe_risco` por passo (read-only vs write) — decide retry cego vs `incerto` (linhas 259–378).
- `retry.decisor/budget/backoff` — política nominal (linhas 626–630); hoje "conservador por tabela" (D-6) **sem números** — lacuna: a tabela concreta é insumo de runtime.
- `idempotencia.chave.campo` + `formato` + `reenvio` (linhas 649–658).
- `mapa_erros[].retentar_com` com `aplicabilidade: machine_applicable|needs_confirmation` — o transporte aplica o patch machine-applicable automaticamente e congela nos needs_confirmation (linhas 588–617; `envelope.schema.json:101-117`).
- `payload_pivot.envelope` (ex.: `[token, formato_json, pedido]`) — como montar a chamada (linhas 398–401).

Do ODG N1:
- Endpoint (URL/método) e parâmetros de envelope por modelo.
- `errors` documentados por endpoint (códigos + padrões de mensagem) — base do parser de 2 camadas (envelope global × status por registro, contrato linhas 562–566).
- **Lacuna herdada L-GLOBAL-3: rate limits indocumentados** (contrato linha 679) → o transporte precisa de tabela default própria e tratar 429/`Retry-After` dinamicamente.

De runtime:
- Credenciais/token (nunca em flag — clig.dev: segredos via arquivo/stdin/env, [clig.dev](https://clig.dev/)).
- Tabela concreta de backoff (base, cap, max tentativas, jitter) + timeouts por classe de chamada.
- Gerador de UUID para a chave; relógio para `Retry-After` em HTTP-date.

---

## 3. HITL em CLI: confirmação por política de risco

### 3.1 O que a excelência exige

**Confirmação graduada por risco, não binária.** clig.dev define 3 níveis: *mild* (mudança local pequena — pode nem perguntar), *moderate* (mudança remota/bulk — pedir confirmação; oferecer dry-run), *severe* (deletar algo complexo — dificultar a confirmação acidental: digitar o nome do recurso, ou flag `--confirm="nome"` para continuar scriptável) ([clig.dev — Confirm before doing anything dangerous](https://clig.dev/)). Isso casa com a política de 4 bandas do N2 (Jurafsky, validada na v0.3.2 — `memory-bank/activeContext.md:9`; pesquisa local `metodologia/pesquisas/2026-08-11-nucleo2/pesquisa-L-politica-confirmacao.md`) e com a classificação Helland do contrato (`retriable` = sem gate; `pivot` = gate único; `pivot_proprio` = gate próprio — contrato linhas 383–394).

**Gate único consolidado (plan→apply), não prompt por chamada.** O contrato já normatiza: prévia única de 200–400 tokens cobrindo todos os pivots do plano (linhas 632–647) — o humano aprova o plano, não cada chamada. O envelope `previa` é normativo (`envelope.schema.json:146-225`), com `expira_em`: "qualquer mudança de contexto/slot invalida a prévia" — análogo ao terraform recusar plan stale. **Implicação de engenharia frequentemente esquecida: a aprovação precisa estar ligada ao hash do plano**; qualquer mutação de slot (retry que troca candidato, cod 31 exigindo campo novo) invalida a aprovação anterior (contrato linha 646).

**Prompt interativo só com TTY; sempre caminho não-interativo.** clig.dev: prompts só se stdin é terminal; `--no-input` desliga tudo e exige flags; "Never require a prompt" ([clig.dev — Interactivity](https://clig.dev/)). Para um CLI **agent-first** isso é ainda mais estrito: o consumidor primário é um agente (não-TTY). O gate HITL não pode ser um prompt bloqueante; é um **envelope `previa` emitido e um workflow que congela** até chegar evento `APROVADO`/`REJEITADO` — o padrão assíncrono documentado: persistir o estado antes da espera humana e reidratar quando a decisão chega, sem processo vivo segurando o wait ([Augment — Human-in-the-Loop Async Approval Patterns](https://www.augmentcode.com/guides/async-ai-agent-workflows)). Equivalente local: LangChain registra 4 decisões de middleware (`approve`, `edit`, `reject`, `respond`) — mapeiam quase 1:1 nos `comandos` do nosso envelope (`confirmar`, `corrigir`, `trocar-candidato`, `cancelar`).

**Flags de escape padrão:** `--yes`/`--force` (assume aprovação — para bandas baixas e scripts), `--dry-run` (peça 5), `--no-input` (falha rápido em vez de pendurar). Guarda de mercado: já existe tooling que *impõe* dry-run antes de apply e bloqueia destrutivos sem confirmação (`dry-run-required`, `destructive-confirmation-gate` no agentlint — [GitHub mauhpr/agentlint](https://github.com/mauhpr/agentlint)), sinal de que a política risco→confirmação é convenção emergente.

### 3.2 O que a peça HITL precisa RECEBER

Do contrato N2:
- `gates` (posição, cobertura, motivo) — linhas 383–394.
- `previa.conteudo_obrigatorio` (itens que o render da prévia DEVE conter: matches + evidências, inferidos com proveniência, side effects neutralizados, lacunas assumidas, chave de idempotência, comandos) — linhas 634–646; estrutura normativa em `envelope.schema.json:152-225` (`plano.pivots`, `matches`, `inferidos`, `side_effects_neutralizados`, `lacunas_assumidas`, `chave_idempotencia`, `comandos`, `expira_em`).
- `entity_resolution.bandas` + `disposicoes_rejeicao` (rejeitar_tudo/corrigir_slot/trocar_candidato) — viram comandos da prévia (linhas 484–535).
- `regra_falha` de slots deriváveis (ex.: estoque insuficiente → needs_confirmation, nunca decisão silenciosa — linha 199).

De runtime:
- Detector de TTY e flags (`--yes`, `--no-input`, `--dry-run`).
- **Quem aprova**: em modo agente, o orquestrador (LLM/humano upstream) responde ao envelope `previa`; em modo humano direto, prompt. Política de bandas → o que `--yes` pode pular (nunca `pivot_proprio` com `idempotencia: desconhecida_critica`? — decisão de design a registrar no N3; o contrato marca o risco, não a política de bypass).
- Mecanismo de hash/versão do plano para expiração da prévia.

---

## 4. Persistência de estado e resume de workflow interrompido

### 4.1 O que a excelência exige

**Checkpoint a cada transição, resume do último passo bom.** Durable execution = persistir contexto de execução (variáveis, pilha, histórico) após cada passo determinístico; crash → replay a partir do último passo completado, não do início — com a ressalva de que efeitos colaterais do passo interrompido devem ser idempotentes ou reconciliados ([Diagrid, Durable Execution FAQ](https://www.diagrid.io/faq/durable-execution/how-does-durable-execution-persist-workflow-state-across-crashes)). Chat history sozinha não basta: recovery só-por-chat atinge 8–13% de correção vs 100% com checkpoint semântico (Crab/Terminal-Bench, citado em [Augment — State Checkpointing Strategies](https://www.augmentcode.com/guides/async-ai-agent-workflows)).

**Duas arquiteturas de referência, com trade-offs medidos** ([Augment — tabela comparativa](https://www.augmentcode.com/guides/async-ai-agent-workflows)):
- **Snapshot por passo** (LangGraph `BaseCheckpointSaver`): estado completo serializado a cada nó; recuperação no nó exato; custo de storage alto; exactly-once de tool calls é responsabilidade do desenvolvedor.
- **Event history + replay determinístico** (Temporal): log append-only de transições + resultados de atividades; replay reconstrói o estado sem re-executar side effects; exactly-once garantido pelo framework; operação pesada (cluster).

Para um **CLI local**, a versão mínima honesta é o snapshot por transição em arquivo (o "journal" que o contrato já nomeia, linha 422): JSON por execução (`estado_atual`, `contexto/slots`, `passos_concluídos[]` com resultados, `chave_idempotência`, `plano_aprovado_hash`, `histórico de eventos`). XState dá as duas pontas prontas: `actor.getPersistedSnapshot()` / `createActor(machine, { snapshot })`, e event sourcing alternativo via inspection API, com caveats explícitos: estado deve ser JSON-serializável; mudança na máquina pode tornar snapshot antigo incompatível ([Stately, Persistence](https://stately.ai/docs/persistence)).

**Crash-only e reexecutável.** clig.dev: "Make it recoverable — hit ↑ + Enter e continua de onde parou"; "Make it crash-only — cleanup adiado para o próximo run" ([clig.dev — Robustness](https://clig.dev/)). Para o CLI agent-first: `comando --resume <run-id>` (ou resume automático do único run pendente) é a interface; o journal é o mecanismo.

**Resume atravessa o gate HITL.** O caso `aguardando_hitl` é exatamente o "checkpoint, interrupt, resume": o run pode esperar horas por aprovação humana sem processo vivo ([Augment — HITL Async Approval](https://www.augmentcode.com/guides/async-ai-agent-workflows)). O estado persistido precisa incluir a prévia emitida + seu hash, para que a decisão tardia ainda valide o plano certo.

### 4.2 O que a persistência precisa RECEBER

Do contrato N2:
- `fsm` (para saber de qual estado reidratar e quais eventos são válidos a partir dele) — linhas 422–450.
- `saidas_n2.log_trajetoria`: formato JSONL, "ligado desde o primeiro run", campos de turnos + outcome verificável (linhas 707–712) — o journal de execução e o log de trajetória podem ser o mesmo arquivo ou dois streams correlacionados por run-id (decisão de design N3).
- `idempotencia.chave` — a chave gerada deve estar no journal, senão o resume gera chave nova e duplica a escrita (linhas 649–658).
- `previa` + regra de expiração — para revalidar aprovação no resume (linha 646).

De runtime:
- Localização e formato do journal (ex.: `~/.local/state/<cli>/runs/<run-id>.json` — **lacuna**: nenhuma fonte normativa local define isso; registrar como decisão de design N3).
- Serialização do contexto (slots, candidatos de ER, prévias) — tudo JSON-serializável.
- Política de versão do contrato no journal (se o contrato mudou entre pause e resume, recusar ou re-emitir prévia — análogo ao caveat de "incompatible state" do XState).
- Lock/GC de runs: um run pendente por tarefa? TTL de runs abandonados? (lacuna de design, sem fonte — registrar).

---

## 5. Dry-run

### 5.1 O que a excelência exige

**Convenção consolidada:** `-n, --dry-run`: "Do not run the command, but describe the changes that would occur" ([clig.dev — Arguments and flags](https://clig.dev/)). clig.dev também recomenda dry-run como oferta nos casos de risco *moderate* ("Consider giving the user a way to 'dry run' the operation so they can see what'll happen before they commit to it").

**Relação com a prévia:** no nosso desenho, `--dry-run` e o envelope `previa` são primos — ambos executam toda a fase read-only (resolução de slots, entity resolution, pré-checagens) e param antes do pivot. A diferença de contrato: a prévia **congela esperando decisão** (é um gate); o dry-run **termina** reportando o plano (é uma inspeção). Implementação de excelência: o dry-run é a prévia com saída terminal — mesma montagem de plano, mesmo conteúdo obrigatório, outcome diferente. Isso evita duas montagens de plano divergentes (fonte clássica de bug: "o dry-run disse X, o apply fez Y").

**Fronteira exata da simulação:** tudo `helland: retriable` executa de verdade (read-only é seguro e necessário — sem as buscas, o plano é fictício); nada `pivot`/`pivot_proprio` é enviado. O dry-run deve declarar o que **não** foi verificado (ex.: "validação final do payload depende do servidor — constraints Requires só validadas no envio"), porque dry-run client-side não prova aceitação server-side.

### 5.2 O que o dry-run precisa RECEBER

- Do contrato N2: a fronteira `gate` por passo (linhas 383–394), `previa.conteudo_obrigatorio` (linhas 634–646), `side_effects_neutralizados` (o que *seria* enviado já neutralizado — linhas 327–335).
- De runtime: flag `--dry-run` na superfície de comando; outcome de envelope dedicado ou reúso do `previa` com flag (decisão de formato N3 — o `envelope.schema.json` hoje não tem outcome dry-run; **lacuna de formato a registrar**).

---

## 6. Geradores (render / Arazzo / introspecção) e linter

Estas peças já existem em embrião no projeto — a excelência aqui é **projeção da fonte única, nunca edição do render** (regra do projeto, ADR 0004).

- **Render (ODG → Markdown por domínio):** implementado em `pipeline/render.py`, orquestrado por `pipeline/run.py:91`. Critério: determinístico (mesmo YAML → mesmo Markdown), idempotente, e descartável (deletar a pasta e re-renderizar deve ser no-op de conteúdo). No N3, o análogo é contrato N2 → SKILL.md da tarefa / help text (`saidas_n2.introspeccao_gerada`, contrato linhas 713–718).
- **Export Arazzo:** pesquisa dedicada já feita (`metodologia/pesquisas/2026-08-11-nucleo2/pesquisa-F-arazzo-export.md`, §6.2: "Arazzo é EXPORT, nunca formato interno"). O contrato já declara o mapeamento: steps com operationId, retry nativo nos read-only, extensões `x-n2-pivot|x-n2-hitl|x-n2-er-band|x-n2-compensation` (contrato linhas 695–706). O gerador precisa RECEBER: `passos[]` completos (chamada, helland, gate, idempotência), `fsm`, `recuperacao_incerto` e a tabela de extensões.
- **Introspecção (`schema` command):** deve funcionar **sem auth e sem rede** (contrato linha 715) — gerado em build-time do contrato, não consultado na API.
- **Linter:** existe para o ODG (`pipeline/lint.py:1-9`): integridade referencial, partição MECE, tabela de confidence por `evidence.kind` (`pipeline/lint.py:16-25`), `validated` exige `runtime-trace`. **O N3 precisa do equivalente para contratos N2**: validar que todo `gate` referenciado existe em `gates`, todo `busca_conteudo.endpoint` existe no ODG, todo `codigo_n2` respeita o pattern `dominio.MOTIVO` (`envelope.schema.json:36`), toda transição da FSM tem estados declarados, `retentar_com.patch.executar` aponta endpoints modelados. Insumo: o contrato + o ODG (para checagem cruzada) + `envelope.schema.json` (validação estrutural).

---

## 7. Síntese por peça — o que cada uma RECEBE

| Peça | Do contrato N2 | Do ODG N1 | De runtime |
|---|---|---|---|
| Controlador FSM | `fsm`, `recuperacao_incerto`, `helland`/`gate` por passo, `mapa_erros`, `retry.budget` | `errors` por endpoint, arestas `produces` | emissor de eventos; guardas executáveis (lacuna de formato) |
| Transporte | `classe_risco`, `retry.*`, `idempotencia.*`, `retentar_com`, `payload_pivot.envelope` | URL/método/envelope, `errors` (parser 2 camadas), rate limits (lacuna L-GLOBAL-3) | credencial, tabela de backoff concreta, timeouts, UUID/relógio |
| HITL | `gates`, `previa.conteudo_obrigatorio`, `entity_resolution.disposicoes`, `regra_falha` | — | TTY/flags, aprovador, hash do plano, política de bypass do `--yes` |
| Persistência | `fsm`, `log_trajetoria` spec, `idempotencia.chave`, regra de expiração da prévia | — | path/formato do journal, GC/lock de runs, versionamento de contrato |
| Dry-run | fronteira `gate`, `previa.conteudo_obrigatorio`, `side_effects_neutralizados` | — | flag; outcome dedicado (lacuna de formato) |
| Geradores + linter | `passos`, `fsm`, `extensoes_x_n2`, `introspeccao_gerada` | ODG inteiro (render, checagem cruzada) | templates; regras de lint do contrato (a definir) |

---

## Implicações para o N3

### Critérios acionáveis de excelência (por peça)

1. **FSM:** engine única dirigida pelo contrato (FSM como dados); eventos tipados; transição não declarada = erro; `incerto` nunca sai para reenvio sem `busca_conteudo`; side effects modelados como invocations reexecutáveis só se idempotentes ([Stately](https://stately.ai/docs/persistence), [Augment](https://www.augmentcode.com/guides/async-ai-agent-workflows)).
2. **Transporte:** classificar resposta antes de retry (429/5xx/4xx); backoff exponencial com **full jitter** (base~100ms, cap~30s, ~3 tentativas como ponto de partida); `Retry-After` parseado (segundos e HTTP-date) e vencendo a política local com clamp; timeout configurável sempre; retry cego só read-only; chave de idempotência por operação lógica, persistida e reusada; emulação via campo de negócio + busca de conteúdo quando a API não deduplica ([AWS](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/), [MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After), [Stripe](https://docs.stripe.com/api/idempotent_requests), [IETF draft](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/)).
3. **HITL:** confirmação graduada por banda de risco (mild/moderate/severe ↔ Helland); gate único consolidado com prévia de 200–400 tokens; aprovação atrelada a hash do plano (expiração); prompt só com TTY; `--yes`/`--no-input`/`--dry-run` sempre disponíveis; modo agente = envelope `previa` + freeze, nunca prompt bloqueante ([clig.dev](https://clig.dev/), [Augment HITL](https://www.augmentcode.com/guides/async-ai-agent-workflows)).
4. **Persistência:** journal JSON por run, checkpoint a cada transição; conteúdo mínimo = estado FSM + slots/contexto + passos concluídos com resultados + chave de idempotência + prévia emitida com hash; resume por `--resume <run-id>`; crash-only; versão do contrato no journal ([Diagrid](https://www.diagrid.io/faq/durable-execution/how-does-durable-execution-persist-workflow-state-across-crashes), [Stately](https://stately.ai/docs/persistence), [clig.dev](https://clig.dev/)).
5. **Dry-run:** mesma montagem de plano da prévia (uma só implementação), fronteira exata nos passos `pivot`; declara o que não foi verificado server-side ([clig.dev](https://clig.dev/)).
6. **Geradores/linter:** render determinístico e regenerável; Arazzo como export com `x-n2-*`; `schema` offline; linter de contrato N2 com checagem cruzada contra o ODG (espelhando `pipeline/lint.py`).

### Lista de insumos que a implementação precisa receber (alimenta o gap-check)

**Do N1 (ODG `odg.yaml` + modelos):**
1. Endpoint concreto por chamada (URL, método, parâmetros de envelope — ex.: `[token, formato_json, pedido]`).
2. Erros documentados por endpoint (códigos + padrões de mensagem) — base do parser de 2 camadas e do `mapa_erros`.
3. Arestas `produces`/`consumes` com confidence — para `next_steps` invocáveis no envelope de sucesso.
4. Constraints por endpoint (Requires, relational) — validação pré-envio e warnings.
5. Rate limits / headers de throttling — **hoje lacuna L-GLOBAL-3**; se N1 não entregar, runtime usa tabela default + `Retry-After` dinâmico.

**Do N2 (contrato da tarefa):**
6. `fsm.estados` + `fsm.transicoes` — com ressalva: `condicao` hoje é prosa; precisa virar guarda nomeada/executável (gap de formato).
7. `recuperacao_incerto[]` por pivot (endpoint de busca, parâmetro blocking-key, regras achou/não-achou/escala).
8. `passos[]` com `classe_risco`, `helland`, `gate`, `compensacao`, `idempotencia`, `side_effects_neutralizados`.
9. `gates` (posição, cobertura) + `previa.conteudo_obrigatorio` + regra de expiração.
10. `idempotencia.chave` (campo, formato, regra de reenvio).
11. `retry.decisor/budget/backoff` + `mapa_erros[]` (codigo_api × padrão → codigo_n2, retentar_com com aplicabilidade).
12. `payload_pivot` (schema enxuto + constraints_respeitadas).
13. `entity_resolution` (bandas, evidências, disposições de rejeição, payload de revisão).
14. `envelope.schema.json` (normativo; inclui outcomes) + `saidas_n2` (spec do log de trajetória, export Arazzo, introspecção).
15. `lacunas[]` ativas do contrato — o runtime precisa expô-las como warnings/caveats (ex.: `idempotencia: desconhecida_critica` → HITL forçado).

**De runtime (N1/N2 não podem fornecer):**
16. Credenciais/token (via env/arquivo/stdin, nunca flag).
17. Tabela concreta de retry (base, cap, jitter, max tentativas, timeouts) — o contrato diz "conservador por tabela" (D-6) sem números.
18. Gerador de chave (UUID) e relógio (Retry-After em HTTP-date).
19. Detector de TTY + flags de controle (`--yes`, `--no-input`, `--dry-run`, `--resume`, `--json`).
20. Journal: diretório, formato, lock, GC e versionamento de contrato (decisão de design — sem fonte normativa local hoje).
21. Aprovador HITL (humano interativo ou orquestrador agente) + política de bypass por banda.
22. Interpretador de guardas da FSM (enquanto `condicao` for prosa) — ou tipagem das condições no formato N2 (decisão a cobrar do N2).

### Lacunas registradas nesta frente

- **L-D-1 (formato):** `fsm.transicoes[].condicao` é prosa ("plano aprovado", "P9 confirma") — sem linguagem de guarda executável, o controlador depende de mapeamento por convenção.
- **L-D-2 (formato):** `envelope.schema.json` não tem outcome para dry-run (hoje `oneOf`: sucesso | erro_negocio | erro_protocolo | previa).
- **L-D-3 (design):** localização, lock, GC e versionamento do journal de runs não têm fonte normativa (nem local nem web consultada dita padrão para CLI local) — decisão de design N3.
- **L-D-4 (política):** o que `--yes` pode pular por banda de risco (ex.: `pivot_proprio` com `idempotencia: desconhecida_critica`) não está normatizado no contrato nem no envelope.
- **L-D-5 (números):** tabela concreta de backoff/timeout não existe em nenhum artefato (contrato D-6 adia para "tabela do CLI"); os números citados nesta pesquisa (base 100ms / cap 30s / 3 tentativas) vêm de fonte secundária de vendor — calibrar na bancada.

---

## Fontes

Web (acessadas em 2026-08-12):
- [Stately — XState Persistence](https://stately.ai/docs/persistence)
- [Augment — How Async AI Agent Workflows Survive Failures](https://www.augmentcode.com/guides/async-ai-agent-workflows)
- [Stripe — Idempotent Requests](https://docs.stripe.com/api/idempotent_requests)
- [IETF — draft-ietf-httpapi-idempotency-key-header](https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/)
- [AWS Architecture Blog — Exponential Backoff And Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/)
- [MDN — Retry-After](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Retry-After)
- [clig.dev — Command Line Interface Guidelines](https://clig.dev/)
- [Webhook Tester — Retry Best Practices](https://webhooktest.net/blog/webhook-retry-best-practices)
- [Diagrid — Durable Execution FAQ](https://www.diagrid.io/faq/durable-execution/how-does-durable-execution-persist-workflow-state-across-crashes)
- [Gravity — AI Agent Fallback and Retry Playbook](https://gravity.fast/blog/ai-agent-fallback-and-retry/) (vendor, referência secundária)
- [GitHub — mauhpr/agentlint](https://github.com/mauhpr/agentlint) (sinal de mercado para guardas dry-run/confirmação)

Locais:
- `metodologia/nucleo-2/formato/contrato-pedido-criar.v0.1.yaml` (linhas citadas inline)
- `metodologia/nucleo-2/formato/envelope.schema.json` (linhas citadas inline)
- `pipeline/lint.py:1-25`, `pipeline/run.py:77-91`
- `memory-bank/activeContext.md:9,28`
- `metodologia/pesquisas/2026-08-11-nucleo2/pesquisa-F-arazzo-export.md` (§6.2)
- `metodologia/pesquisas/2026-08-11-nucleo2/pesquisa-L-politica-confirmacao.md`
