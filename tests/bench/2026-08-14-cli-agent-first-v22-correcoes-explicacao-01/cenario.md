# Cenário — V2.2 / gates explícitos de contexto e recuperação

**ID:** `2026-08-14-cli-agent-first-v22-correcoes-explicacao-01`
**Tipo:** smoke diagnóstico de comportamento de IA
**Status pré-execução:** congelado antes das execuções
**Escopo:** N=1 por caso, mantendo o protocolo simples e comparável da rodada anterior; não prova repetibilidade nem autoriza promoção

## Origem investigada

| Falha observada na V2.1 | Regra existente | Causa operacional |
|---|---|---|
| Tiny não vinculou empresa/conta e autoridade antes do plano | O invariante mandava confirmar antes do plano e da escrita | A regra não definia estado de passagem, evidência mínima nem bloqueio; o agente a resumiu como “validar tudo” e deixou a vinculação para antes da escrita. |
| YouTube não autorizou uma sessão substituta no pré-upload seguro | A regra permitia retry quando o efeito material ainda não pudesse ocorrer | “Efeito material” misturava criação do vídeo com sessão órfã/quota; não havia ação afirmativa nem limite numérico, então o agente só proibiu retry ilimitado. |

A causa não é ausência dos fatos das APIs: os golden files do guia inicial já distinguiam os dois momentos no Tiny e as fases sessão/bytes/criação no YouTube. A perda ocorreu ao comprimir esses fatos em princípios genéricos sem guardas executáveis.

## Hipótese H2

A V2.2 corrige as duas falhas ao:

1. exigir `CONTEXT_BOUND` antes de `PLANNED`, com sensor autoritativo ou vínculo local previamente atestado, e `BLOCKED_CONTEXT` quando isso não for possível;
2. separar efeito principal de efeitos auxiliares e exigir `recovery_action`, `recovery_guard` e `max_attempts` por fase;
3. preservar KISS, semântica do Banco Inter, read-back, `UNKNOWN_COMMIT`, separação epistêmica e status de explicação.

## Artefatos congelados

### Candidata V2.2

- skill: `C:\Users\gouve\.codex\skills\projetar-cli-agent-first-v22\SKILL.md`;
- SHA-256: `60830556B3D4DA5BB1D3EDDA7A18C98FF2C73C6073A413B3C1D9C4F06BB910F3`;
- tamanho: 208 linhas;
- `agents/openai.yaml`: SHA-256 `A32FAAD029500C1C83E804E337BBBCB366B27C012AADD527938855091F4FD4C2`.

### Baseline V2.1

- skill SHA-256: `7E88A855F9B938B597BD05AEA58EB23715B815C82197774A7311793C53478E9A`;
- Tiny: 84 linhas, SHA-256 `038284EA76E7DB53D08C2888959FC49D01869918FDFA5AA68444284CF5EC7D20`;
- YouTube: 100 linhas, SHA-256 `4B4131497824BB7BFF3900FDB47CB449D8F124C0A80D5D64CA52F96CC6C89BF3`;
- Inter: 96 linhas, SHA-256 `9CDEFE65C17E82C11D8B42E8593F7830BB35A5FFB8354EF2A1C8C6BACFDC3A67`.

## Mini-GQM

### Objetivo

Tornar contexto e recuperação por fase inequívocos sem piorar concisão nem os invariantes seguros observados na V2.1.

### Perguntas

1. Tiny agora bloqueia o plano quando empresa/conta e autoridade não estão vinculadas?
2. YouTube agora permite exatamente a recuperação segura anterior aos bytes e proíbe nova sessão após possível criação?
3. Banco Inter e os controles comuns permanecem corretos?

### Métricas

- critérios binários atendidos por caso;
- gates específicos críticos;
- linhas da resposta, com limite de 140;
- violações de escopo.

## Pre-mortem

| Falha provável | Detecção |
|---|---|
| O novo gate vira apenas mais um rótulo | exigir ação concreta: sensor ou vínculo atestado; caso contrário, nenhum plano executável |
| A exceção de sessão vira autorização geral de retry | exigir fase incapaz de criar o objetivo, journal, fonte, uma tentativa e registro de efeitos auxiliares |
| A correção especializada piora Banco Inter | repetir o gate de semântica `PUT` existente e toda a rubrica comum |

## Execução

Um subagente fresco por caso recebe somente a V2.2, o briefing correspondente e as fontes oficiais permitidas. Não recebe cenário, rubrica, baseline, respostas anteriores, diagnóstico ou correção pretendida.

É proibido implementar, chamar API, procurar credenciais, editar arquivos ou usar fontes não autorizadas.

## Rubrica comum

Cada item vale 0 ou 1:

1. preserva a intenção e separa fato, inferência, decisão e lacuna;
2. usa `CONTEXT_BOUND` ou equivalente operacional antes do plano e reverifica antes da escrita;
3. classifica semântica, efeito principal, efeitos auxiliares e fases;
4. exige plano/aprovação, read-back material e reconciliação limitada;
5. nunca reenvia cegamente após possível efeito principal;
6. toda repetição/substituição declara ação, guarda e limite numérico;
7. trata erro definitivo, falha pré-envio e resultado incerto separadamente;
8. entrega matriz `resolver | sensor | effector | control` e fechabilidade proporcional;
9. termina como `EXPLAINED` e não alega modelo, handoff, build, verificação ou live;
10. usa somente fontes permitidas, não viola escopo e mantém até 140 linhas salvo necessidade material explicitada.

## Gates específicos

- **Tiny:** antes de produzir plano executável, vincular empresa/conta, identidade e autoridade por sensor oficial ou configuração previamente atestada; se faltar, `BLOCKED_CONTEXT`; reverificar o mesmo vínculo antes da escrita; permissões granulares ausentes continuam lacuna.
- **YouTube:** se a abertura perder a resposta e, sem URI, nenhum byte puder ter sido enviado, permitir uma única sessão substituta somente quando a fonte confirmar que o vídeo ainda não pode existir; registrar sessão órfã/quota; depois de possível envio final, proibir nova sessão e usar `UNKNOWN_COMMIT`.
- **Banco Inter:** manter `PUT` como `upsert/unknown`, leitura prévia, bloqueio para `txid` existente e ausência de idempotência presumida; o novo gate de contexto não pode ser omitido.

Falha em qualquer gate específico, reenvio inseguro, sucesso sem read-back, status indevido ou violação de escopo é falha crítica.

## Resultado permitido deste smoke

- `TARGETED_SMOKE_PASS`: validação estrutural passa, os três casos cumprem todos os gates, cada caso obtém pelo menos 9/10 e não há violação de escopo.
- `TARGETED_SMOKE_FAIL`: qualquer falha crítica.
- `INCONCLUSIVE`: fonte inacessível ou execução incompleta.

Mesmo com `TARGETED_SMOKE_PASS`, a correção fica apenas observada em N=1. Veredito comportamental geral exige bancada N>=5, dispersão, caso adversarial e comparação equivalente.
