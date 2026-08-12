# Achados — Passada 3 (estresse adversarial)

Contrato: `contrato-tasks.v1.yaml` · Data: 2026-08-12

## Pré-mortem (Klein): "este workflow falhou em produção — por quê?"

Os 3 motivos mais prováveis:

1. **Tarefa duplicada por retry cego de create.** Timeout de rede após o POST → modelo reenvia → dois `task-<id>` com o mesmo título (id server-side, sem chave de idempotência — `task-db.ts:850`). Agravante: a busca de conteúdo (`tasks.list`) tem janela default de 1d e esconde arquivadas (openapi `tasks.list`: `allTime`, `archived`), então a duplicata pode nem aparecer na checagem.
   *Cobertura:* estado `incerto` + busca com `allTime: true` antes de reenviar (P5, W1, W18). **Resíduo:** depende de o orquestrador implementar o estado `incerto` de verdade — o contrato prescreve, não executa.

2. **Fechamento prematuro / sucesso-falso.** A FSM aceita `done`/`fail` em qualquer status não-terminal — inclusive `open` nunca despachado (`task-db.ts:2006-2048`, sem guard além de terminal) — e `report` em tarefa terminal retorna **200 silencioso** com evento "Ignored late progress" (`task-db.ts:1721-1730`). Um modelo 0.8B lê 200 e declara vitória.
   *Cobertura:* gate lógico no workflow (verificar status via `tasks.show` antes de fechar), parser de 2 camadas (`wasNoop`/status além do status global), W2/W3/W11. **Resíduo:** a API não oferece sinal forte — a disciplina é 100% do workflow.

3. **Erros de invariante chegam em prosa, não em código.** As regras mais importantes do domínio (archived bloqueia dispatch, deps só editáveis em `open`, ciclo, sessão de outro agente) não têm código namespaced — vêm como mensagem no envelope genérico `outcome: failed` (`service.ts:1333, 2245, 2266-2269, 1311-1314`). Modelo pequeno não extrai correção de prosa.
   *Cobertura:* tabela de 10 padrões (endpoint, regex, sugestão, aplicabilidade) no contrato. **Resíduo:** padrões casados por substring quebram silenciosamente se o texto mudar entre versões do Ravi — ver A3.

## Quebra contra o código real

| # | Achado | Âncora | Severidade | Resolução (passada 4) |
|---|---|---|---|---|
| A1 | **Comment em tarefa terminal é aceito sem ruído.** `commentTask`/`dbAddTaskComment` não têm guard de status — comentar em `done`/`failed` grava e toca `updated_at`, só não dispara steer (`shouldSteerTaskComment` exige status ativo). Nada no openapi avisa. | `task-db.ts:1510-1542`; `service.ts:949-954` | média | warning W12 + regra no workflow: comment pós-terminal só como registro, nunca esperando efeito |
| A2 | **Launch plan pode ficar "preso" para sempre.** Se as deps satisfazem enquanto a tarefa está arquivada, `reconcileTaskReadinessTransition` retorna cedo (`task.archivedAt`) e o auto-dispatch não acontece; desarquivar NÃO re-avalia readiness — só `recoverActiveTasksAfterRestart` (restart do daemon) ou dispatch manual destrava. E dispatch manual em arquivada é recusado — ordem obrigatória: unarchive → dispatch. | `service.ts:2293-2310, 1331-1335, 2740-2853` | média | warning W13 + next_step de unarchive com caveat |
| A3 | **Padrões de erro em prosa são acoplados ao texto da versão.** A tabela de padrões (`erros_em_prosa_lacuna`) casa substring de mensagens hardcoded; um reword upstream vira falha silenciosa de classificação (erro cai no genérico `failed` sem sugestão). | `service.ts` (10 mensagens citadas) | média | contrato registra origem arquivo:linha por padrão + recomendação de versionar padrões por versão do pacote (`info.version` do openapi: `38af99ae073f84d7`) |
| A4 | **`fail()` legacy pode furar o envelope de 2 canais.** Vários erros de uso do CLI (`--instructions is required`, `--agent is required`, `--session requires --agent`) usam `fail()` direto, não `contractFail`; o comentário do código diz que o envelope `{success:false,...}` é emitido pelo caminho do contrato. Se `fail()` honra `--json` não está no material permitido (`src/cli/context.ts` fora do escopo). | `tasks.ts:964-967, 1056-1062, 1806-1808` | baixa-média | lacuna declarada no contrato (L8 implícito → ver resolução): workflow trata exit≠0 sem envelope como USAGE_ERROR genérico |
| A5 | **Re-dispatch é livre e silencioso.** Nada impede despachar uma tarefa `in_progress` para outro agente/sessão: o assignment anterior vira `superseded` sem notificar o assignee original; trabalho em andamento vira órfão lógico. | `task-db.ts:1658-1664` | média | já era W5; reforçado na prévia ("supersede assignment ativo (se houver)") |
| A6 | **`dependsOn` + `--agent` no create muda a natureza da operação sem sinal forte.** `create --agent X --depends-on Y` retorna 200 com `action.type: "launch_plan"` em vez de dispatch — quem lê só o 200 acredita que despachou. | `tasks.ts:1110-1153`; `service.ts:2401-2435` | média | prévia exige declarar o ramo (dispatch vs launch plan) e o destaque de `dependsOn`; parser de 2 camadas checa `action.type`/`mode` |
| A7 | **Automations transformam done/block/fail em gatilhos de novas escritas.** O workflow pode "terminar" e o sistema criar+despachar follow-ups assíncronos depois — nenhuma prévia cobre, porque o gatilho é de outra configuração. | `service.ts:2052-2061`; `automations.ts`; `types.ts:90-97` | média | W6 já existia; mantido. Resíduo aceito: fora do controle do contrato da tarefa |
| A8 | **Scope `open` elimina o canal de auth.** Erros 401/403 documentados no openapi não se aplicam a tasks (`security: []`, `scope: "open"`) — mas também significa que qualquer processo local despacha trabalho em qualquer agente. | `tasks.ts:999`; openapi `tasks/*` security | baixa | W8 já existia; tabela de erros mantém auth só como caso SDK, marcado n/a em scope open |

## Verificações positivas (tentativas de quebra que NÃO quebraram)

- **Ciclo e auto-dependência** são rejeitados no servidor (`service.ts:2264-2271`) — não dependem do workflow.
- **Idempotência de terminal**: repetir done/fail/block em terminal = `wasNoop` 200, não corrige nem corrompe (`task-db.ts:1928, 1971, 2012`).
- **Unarchive idempotente** e preserva razão anterior no evento (`task-db.ts:1828-1863`).
- **Progress é clampado 0–100** no servidor (`task-db.ts:1735`).
- **Create é transacional na prática**: falha pós-insert (dep inválida é validada antes; falha de profile/documento) faz `dbDeleteTask` + remove task dir (`service.ts:2189-2193`).
- **Dry-run nativo do pivot**: dispatch sem `--execute` sai 3 com plan antes de qualquer escrita (`tasks.ts:1819-1836`) — a API já implementa plan→apply.

## Critério de convergência

Após aplicar as resoluções (W12–W19 no contrato + expansão da autonomia de `parent`), o contrato foi re-lido integralmente e re-parseado: nenhum achado novo com âncora no ciclo → **zero achados novos, convergência declarada**. Verificação adversarial externa: **pendente** (disparo do orquestrador, registrado em `meta.verificacao_adversarial`).
