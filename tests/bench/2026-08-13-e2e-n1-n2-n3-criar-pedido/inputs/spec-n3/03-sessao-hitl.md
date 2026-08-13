# Spec N3 v0 — Bloco 03: Sessão e HITL (TAG SES)

> **Status: v0-rascunho (2026-08-12).** Regras globais, formato de requisito e fatiamento núcleo/extensão: `00-indice.md`. Cobre INS-29 e INS-33 da matriz de insumos.
>
> **Escopo:** protocolo de sessão multi-turno (run-id, `--resume`, estados da sessão), emissão da prévia e retorno da disposição, expiração da prévia via `plano_hash`, política de bypass do `--yes` por banda de risco, HITL scriptado para bancada.
>
> **Fontes:** `metodologia/pesquisas/2026-08-12-nucleo3/pesquisa-D-runtime-executor.md` §3/§4; `pesquisa-F5-harness-bancada-runtime.md`; contrato N2 v0.3.3 (`tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml` — FSM, gates, prévia); `metodologia/nucleo-2/formato/envelope.schema.json` v0.2.

## Posição do bloco (interfaces, não duplicação)

- **Bloco 02 (SUP):** dono da sintaxe concreta de comandos/flags, exit codes e da detecção de ambiente (TTY/CI/agente — INS-34). Este bloco fixa a **semântica** de `--resume`, da disposição e do `--yes`; a grafia exata é de SUP.
- **Bloco 04 (PER):** dono do journal — onde run-id, estado da sessão, prévia emitida com `plano_hash`, versão do contrato e chave de idempotência são persistidos, mais lock/GC de runs (N3-R-PER-xx). Este bloco consome essas garantias.
- **Bloco 06 (ENG):** dono das transições da FSM do contrato e da emissão do envelope validado contra o schema. Este bloco define **quando** a sessão congela e o que a destrava.
- **Bloco 08 (BAN):** dono do orquestrador, do simulador e das personas. Este bloco define o **canal scriptado** que a bancada dirige.

## Requisitos

### N3-R-SES-01 — Identificador de run

Todo run DEVE receber, no momento da criação, um identificador único no formato `WF-<16 hex>`; o run-id É a raiz da chave de idempotência do run (a chave tem o mesmo valor; sufixos por operação de escrita são do bloco 04) e DEVE constar no journal e em toda prévia emitida (`plano.chave_idempotencia`).

- origem: D §2 (chave canônica por execução de tarefa), D §4.2; INS-29; decisão global 3 do índice; `envelope.schema.json` `$defs/plano.chave_idempotencia`
- tier: nucleo
- verificacao: dois runs consecutivos da mesma tarefa produzem ids distintos casando `^WF-[0-9a-f]{16}$`; o run-id aparece no journal e no campo `chave_idempotencia` da prévia.

### N3-R-SES-02 — Retomada com `--resume`

O CLI DEVE aceitar `--resume <run-id>` e retomar do último checkpoint persistido, nunca do início; efeitos já registrados no journal não são re-executados. Run-id inexistente é erro `usage`; run não pendente é erro estruturado sem efeito. O CLI PODE oferecer resume automático quando existe exatamente um run pendente da tarefa; com mais de um pendente, DEVE recusar o resume automático e listar os run-ids candidatos.

- origem: D §4.1 (clig.dev: recoverable, crash-only; "invocations recomeçam, ações não"); INS-29
- tier: nucleo
- verificacao: matar o processo após a emissão da prévia e rodar `--resume <run-id>` → a execução continua do estado congelado, sem re-enviar nenhuma escrita registrada; `--resume` com id inexistente falha com exit do kind `usage`.

### N3-R-SES-03 — Estados da sessão (ciclo de vida do run)

Todo run DEVE carregar um estado de sessão dentre `em_andamento | aguardando_disposicao | concluido | abortado | falho`, persistido a cada mudança (mecanismo do bloco 04). Somente `em_andamento` e `aguardando_disposicao` são resumíveis. O estado da sessão é distinto do estado da FSM do contrato — aquele diz se o run está vivo e por quê parou; esta diz em que ponto do workflow ele está.

- origem: D §4.1 (checkpoint a cada transição; HITL async); contrato v033 `fsm` (persistência a cada transição)
- tier: nucleo
- verificacao: para cada desfecho (sucesso, `cancelar`, erro não recuperável, prévia aguardando disposição) o journal registra o estado de sessão correspondente; `--resume` sobre `concluido`/`abortado`/`falho` é recusado.

### N3-R-SES-04 — Emissão da prévia: canal e formato

Ao atingir gate, o CLI DEVE emitir a prévia e congelar. Em modo agente/não-interativo: envelope `previa` válido contra `envelope.schema.json` (`$defs/previa`) no stdout, exit 0, e o processo TERMINA — freeze assíncrono; é proibido prompt bloqueante ou processo vivo segurando a espera. Em modo humano com TTY: render legível do mesmo `plano` seguido de prompt com as disposições. O conteúdo obrigatório é o do schema (`plano` com `plano_hash`, `comandos`, `expira_em`) — este bloco não o repete.

- origem: D §3.1 (HITL assíncrono; prompt só com TTY); `envelope.schema.json` x-kind-table ("previa sai no stdout com exit 0"); contrato v033 `fsm.estados.aguardando_hitl`; INS-33
- tier: nucleo
- verificacao: em modo `--json` sem TTY, a saída valida contra `$defs/previa`, o exit code é 0 e nenhuma leitura de stdin ocorre; com TTY, o render contém todos os itens de `previa.conteudo_obrigatorio` do contrato.

### N3-R-SES-05 — Retorno da disposição

A disposição humana DEVE voltar ao CLI como comando/flag estruturado que referencia o run-id e uma das 4 disposições do enum normativo (`confirmar`, `corrigir`, `trocar-candidato`, `cancelar`), com payload estruturado por disposição (`corrigir`: campo + valor; `trocar-candidato`: slot + candidato; `cancelar`: motivo opcional) — nunca texto livre a ser parseado. Em TTY, o prompt oferece as mesmas 4 opções com a mesma semântica. Disposição fora do enum é erro `usage`; disposição para run não pendente ou já disposto é erro estruturado sem efeito (nenhuma escrita).

- origem: F5-08 (disposição como chamada estruturada, não texto livre); `envelope.schema.json` `$defs/previa.comandos`; D §3.1 (4 decisões mapeiam 1:1 nos comandos do envelope)
- tier: nucleo
- verificacao: cada uma das 4 disposições, emitida por canal não-TTY contra um run em `aguardando_disposicao`, produz a transição esperada do contrato v033 (`humano_confirmou → executando`; `humano_rejeitou → resolvendo`; `cancelar` → sessão `abortado`); disposição duplicada não executa escrita adicional.

### N3-R-SES-06 — `plano_hash`: o que é hasheado

O `plano_hash` DEVE ser o SHA-256 hex do objeto `plano` serializado canonicamente (chaves ordenadas, sem o próprio campo), cobrindo `pivots` (com payloads efetivos), `matches`, `inferidos`, `side_effects_neutralizados`, `lacunas_assumidas` e `chave_idempotencia`. Quem calcula é o runtime, nunca o modelo.

- origem: `envelope.schema.json` `$defs/plano.plano_hash` (G-E-5); contrato v033 `previa.fingerprint`
- tier: nucleo
- verificacao: property test — planos iguais produzem hashes iguais independentemente da ordem de serialização das chaves; mutação de qualquer campo coberto produz hash diferente.

### N3-R-SES-07 — `plano_hash`: quando compara

O runtime DEVE recalcular o `plano_hash` do plano corrente e compará-lo com o hash da prévia emitida (persistido no journal) em dois momentos: ao receber `confirmar` e ao retomar (`--resume`) um run em `aguardando_disposicao`. Divergência = prévia stale: a aprovação é recusada e uma prévia nova, com o hash novo, é re-emitida. A aprovação só vale para o hash emitido.

- origem: `envelope.schema.json` `$defs/plano.plano_hash` ("terraform recusa plan stale"); contrato v033 transição `aguardando_hitl → executando` ("aprovação só vale para o plano_hash emitido"); D §3.1
- tier: nucleo
- verificacao: cenário que emite prévia, muta um slot e envia `confirmar` referenciando a prévia antiga → recusa declarada + re-emissão, com zero escritas no mock.

### N3-R-SES-08 — `plano_hash`: o que invalida

Invalidam a prévia: (a) qualquer mutação de slot/contexto após a emissão — troca de candidato, correção de slot, erro de negócio exigindo campo novo (ex.: cod 31); (b) mudança de versão do contrato entre a emissão e a disposição/retomada — o runtime DEVE recusar ou re-emitir, nunca executar um plano contra contrato divergente (a versão do contrato é persistida no journal — bloco 04).

- origem: contrato v033 `previa.expiracao`; D §3.1 ("qualquer mutação de slot invalida a aprovação anterior"); D §4.2 (versão do contrato no journal; caveat de snapshot incompatível do XState)
- tier: nucleo
- verificacao: (a) coberto por N3-R-SES-07; (b) alterar a versão do contrato registrada no journal entre prévia e `--resume` → recusa declarada da disposição, sem escrita.

### N3-R-SES-09 — O resume atravessa o gate HITL

Um run em `aguardando_disposicao` DEVE poder permanecer sem processo vivo por tempo indeterminado; a disposição tardia (`--resume` + disposição) reidrata o estado persistido e passa pelas revalidações de N3-R-SES-07/08 antes de qualquer escrita.

- origem: D §4.1 (checkpoint → interrupt → resume; "o run pode esperar horas por aprovação humana sem processo vivo"); D §3.1 (padrão assíncrono de aprovação)
- tier: nucleo
- verificacao: emitir prévia, encerrar o processo, retomar depois (relógio avançado pelo harness) com `confirmar` → o run executa exatamente os pivots do plano aprovado e conclui.

### N3-R-SES-10 — Política de bypass do `--yes` por banda de risco

O bypass DEVE obedecer à classificação Helland do contrato: (1) passos `retriable` não têm gate — nada a pular; (2) o gate único (pivots com recuperação de `incerto` modelada e idempotência emulada) PODE ser bypassado por `--yes`, que conta como aprovação do `plano_hash` corrente — o plano é montado, hasheado e registrado no journal mesmo sob bypass; (3) gate próprio de passo com `idempotencia: desconhecida_critica` ou `busca_conteudo` não modelada NUNCA é bypassado por `--yes`: exige confirmação explícita adicional (flag de confirmação nomeada, ex.: `--confirm="<identificador>"`, ou disposição humana via prévia); sem TTY e sem essa confirmação, o CLI DEVE falhar com envelope `confirmation_required` (exit 8) cujo `hint` nomeia a flag de confirmação explícita. Esta regra registra a decisão de design pendente em L-D-4.

- origem: D §3.1 (clig.dev mild/moderate/severe ↔ Helland; flags de escape); D §3.2 (L-D-4: política a registrar no N3); `envelope.schema.json` x-kind-table `confirmation_required`; contrato v033 `gates` + `recuperacao_incerto` (P10/P11 sem busca modelada)
- tier: nucleo
- verificacao: (a) `--yes` em run cujo plano só tem pivots cobertos pelo gate único → executa sem disposição e o journal registra aprovação automática com o hash; (b) `--yes` em plano com pivot próprio `desconhecida_critica` → o passo NÃO executa, exit 8, `hint` nomeia a flag explícita; (c) com a flag explícita → executa.

### N3-R-SES-11 — Resumo de estado por turno

Em sessão multi-turno (estado `coletando` da FSM), cada turno DEVE emitir um resumo de estado — o que falta + comandos possíveis — e nunca o histórico inteiro da conversa.

- origem: contrato v033 `fsm.estados.coletando.papel`
- tier: nucleo
- verificacao: após N turnos de coleta, a saída do turno N não cresce com N e lista os slots pendentes e as ações disponíveis.

### N3-R-SES-12 — HITL scriptado (interface de bancada)

O CLI DEVE aceitar disposições por canal scriptável não-TTY (dados estruturados — flag, arquivo ou stdin), semanticamente idêntico ao canal do agente/orquestrador (mesmo enum de N3-R-SES-05, mesmos payloads): o simulador da bancada é drop-in do aprovador humano. O script do cenário programa a sequência de disposições — `confirmar`, `corrigir(campo, valor)`, `trocar-candidato(slot, candidato)`, `cancelar(motivo)` — e a injeção de expiração (mutação de contexto entre prévia e confirmação, ver N3-R-SES-13).

- origem: F5-08; F5-09 (parcial — o canal scriptado no CLI; o simulador determinístico default é da bancada, bloco 08); D §3 (interface reset/step aceita qualquer implementação de aprovador)
- tier: nucleo
- verificacao: cenário scriptado exercitando cada disposição roda sem TTY e produz a trajetória esperada; substituir o script pelo humano TTY não altera o protocolo observado no journal.

### N3-R-SES-13 — Expiração injetada pelo orquestrador

No HITL scriptado, a expiração da prévia DEVE ser evento do ambiente: o orquestrador da bancada provoca a invalidação (novo turno que muta slot, ou mudança de versão do contrato — N3-R-SES-08) e só então entrega o `confirmar` contra a prévia antiga; nunca se delega ao simulador "decidir expirar".

- origem: F5-10 (efeitos de ambiente são do orquestrador, não do LLM-simulador)
- tier: nucleo
- verificacao: o cenário de expiração reproduz a recusa de plan stale em 100% dos trials, deterministicamente.

### N3-R-SES-14 — Confirmação dificultada para banda severe (interativo)

No prompt TTY de gate próprio crítico (N3-R-SES-10, caso 3), o CLI PODE exigir a redigitação de um identificador do recurso como confirmação, em vez de resposta sim/não — dificultar a confirmação acidental é a convenção de mercado para risco severe.

- origem: D §3.1 (clig.dev severe: digitar o nome do recurso / `--confirm="nome"`)
- tier: extensao
- verificacao: o prompt recusa confirmação vazia ou divergente e aceita apenas o identificador exato.

## Rastreio de instruções

A Pesquisa D não emite instruções F numeradas; foi consumida por seção (`§3.1`, `§3.2`, `§4.1`, `§4.2`), citada inline nos `origem:`. As instruções da Pesquisa F5 (única fonte F deste bloco) têm a disposição abaixo — a maioria pertence ao bloco 08 (BAN) e é registrada aqui para não se perder:

| Instrução | Disposição |
|---|---|
| F5-01 | descartada neste bloco: arquitetura da bancada — bloco 08 (BAN) |
| F5-02 | descartada neste bloco: isolamento/reset de estado do mock — blocos 07 (MCK) e 08 |
| F5-03 | descartada neste bloco: formato de cenário — bloco 08 |
| F5-04 | descartada neste bloco: guardas de loop do orquestrador — bloco 08 |
| F5-05 | descartada neste bloco: validação de envelope pelo orquestrador — bloco 08 (a emissão validada é do bloco 06, ENG) |
| F5-06 | descartada neste bloco: persistência de runs da bancada — bloco 08 |
| F5-07 | descartada neste bloco: separação trajetória/scoring — bloco 08 |
| F5-08 | N3-R-SES-05, N3-R-SES-12 |
| F5-09 | N3-R-SES-12 (parcial: canal scriptado no CLI); a exigência "simulador determinístico default na bancada" segue para o bloco 08 |
| F5-10 | N3-R-SES-13; a noção de timeout por relógio não tem mecanismo no envelope v0.2 — ver L-N3-SES-1 |
| F5-11 | descartada neste bloco: personas — bloco 08 |
| F5-12 | descartada neste bloco: kit do LLM-simulador e auditoria — bloco 08 |
| F5-13 | descartada neste bloco: ablação No-User é mecanismo da bancada — bloco 08; premissa local: o modo sem gate pressupõe a política de bypass de N3-R-SES-10 |
| F5-14 | descartada neste bloco: igualdade de estado final por hash — bloco 08 |
| F5-15 | descartada neste bloco: gold env por replay — bloco 08 |
| F5-16 | descartada neste bloco: mock determinístico e whitelist — bloco 07 (MCK) |
| F5-17 | descartada neste bloco: auto-validação de cenário — bloco 08 |
| F5-18 | descartada neste bloco: detecção de efeitos colaterais — bloco 08 |
| F5-19 | descartada neste bloco: log de requests e `mutates_state` — blocos 07 e 08 |
| F5-20 | descartada neste bloco: orçamento pass^k — bloco 08 |
| F5-21 | descartada neste bloco: reporte de custo — bloco 08 |
| F5-22 | descartada neste bloco: proibição de LLM-juiz no gate — bloco 08 |
| F5-23 | descartada neste bloco: concordância juiz-humano — bloco 08 |
| F5-24 | descartada neste bloco: reprodutibilidade de runs — bloco 08 |

## Lacunas

- **L-N3-SES-1 (TTL da prévia):** F5-10 pressupõe "timeout de prévia" como evento do ambiente, mas o envelope v0.2 só define expiração por `plano_hash` (mudança de contexto/slot) e nenhuma fonte normativa define TTL por relógio. Decisão v0: sem TTL — um run em `aguardando_disposicao` não expira por tempo. Se a bancada evidenciar necessidade, é emenda de formato (N2) + runtime (N3).
- **L-N3-SES-2 (gramática dos payloads de disposição):** o pattern de ponteiro de campo existe no envelope (`campo`, ex.: `itens[0].quantidade`), mas nenhuma fonte define a gramática concreta dos payloads de `corrigir`/`trocar-candidato` em flag/arquivo/stdin. Depende do bloco 02 (SUP); se o payload exigir schema próprio, vira pedido de emenda ao formato N2.
