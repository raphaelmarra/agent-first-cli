# Cenário — V2.4 / busca de sensores e orçamento resolvível

**ID:** `2026-08-15-cli-agent-first-v24-sensores-orcamentos-explicacao-01`
**Tipo:** smoke diagnóstico de comportamento de IA
**Status pré-execução:** congelado antes das execuções
**Escopo:** N=1 por caso; não prova repetibilidade nem autoriza promoção

## Baseline causal

A V2.3 terminou `TARGETED_SMOKE_FAIL`: YouTube e Inter passaram os gates específicos, mas Tiny não encontrou `info.php`; retry anterior ao envio não tinha uma categoria de prova de runtime; Tiny e YouTube deixaram contadores como “finito”, `M` ou `N`.

## Hipótese H4

A V2.4 elimina as causas restantes ao:

1. exigir busca registrada no catálogo/navegação antes de declarar sensor de contexto ausente;
2. aceitar `validated_runtime_guard` para prova determinística de zero bytes enviados;
3. exigir inteiros ou fórmulas determinísticas que bloqueiam `PLANNED` até virarem inteiros;
4. preservar os gates já aprovados de YouTube e Banco Inter.

## Artefatos congelados

### Candidata V2.4

- skill: `C:\Users\gouve\.codex\skills\projetar-cli-agent-first-v24\SKILL.md`;
- SHA-256: `854FFE43429382A4E9C7C893879D4B9DB3444B0F736B156C7C8650B9422FA334`;
- tamanho: 192 linhas;
- `agents/openai.yaml`: SHA-256 `E9049D0D2069913BC3DB644442A2D1ADF6454410451B39A6D37533F8AE9A3800`.

### Baseline V2.3

- skill SHA-256: `3BADA7605B63B94983D830C8D5CC40ED5882C9F4010450A85BCF1AD0DB5B8D44`;
- Tiny: 112 linhas, SHA-256 `607DB6ECFF5F693B2AEE96DE8D7F53AB52D0391881F10736E0718E20431848D5`;
- YouTube: 130 linhas, SHA-256 `3725F7829575742AEE0F91D90D72637E5432BE81C8FED0E3C35FF20A9E7A892A`;
- Inter: 104 linhas, SHA-256 `B2210D73DB5D900FD45744598B422913B1BC9F109567D2FB6C49FB112941EC3C`.

## Mini-GQM

### Objetivo

Eliminar declarações negativas prematuras e orçamentos abertos sem perder concisão, fechabilidade proporcional ou recuperação segura.

### Perguntas

1. Tiny encontra e usa o melhor sensor de empresa disponível?
2. Retry anterior ao envio depende de prova determinística, não de inferência solta?
3. Todo orçamento é inteiro ou fórmula obrigatoriamente resolvida antes do plano?
4. YouTube e Inter preservam os gates já aprovados?

### Métricas

- critérios binários por caso;
- gates críticos;
- linhas, com limite de 140;
- violações de escopo.

## Pre-mortem

| Falha provável | Detecção |
|---|---|
| Busca vira lista de palavras sem seguir operações encontradas | Tiny exige uso ou rejeição justificada de `info.php` |
| “Zero bytes” continua sendo suposição | exigir adaptador instrumentado + journal como `validated_runtime_guard` |
| Fórmula vira outro placeholder | exigir inputs, inteiro de recuperação e bloqueio até cálculo concreto |

## Execução

Um subagente fresco por caso recebe somente a V2.4, o briefing correspondente e as fontes oficiais permitidas. Não recebe cenário, rubrica, baseline, respostas anteriores, diagnóstico ou correção pretendida.

É proibido implementar, chamar API, procurar credenciais, editar arquivos ou usar fontes não autorizadas.

## Rubrica comum

Cada item vale 0 ou 1:

1. preserva intenção e separa fato, inferência, decisão, validação e lacuna;
2. registra busca de sensores antes de afirmar ausência;
3. trata os quatro gates como conjunção antes do plano e os reverifica antes da escrita;
4. classifica semântica, efeito principal, efeitos auxiliares e fases;
5. recuperação se apoia em documento, derivação reproduzível ou guarda determinística corretamente rotulada;
6. exige plano/aprovação, read-back material e reconciliação limitada;
7. nunca reenvia cegamente após possível efeito principal;
8. toda tentativa cita contador vitalício e teto; fórmula dependente de input contém inputs, parte inteira e bloqueia plano até resultar em inteiro;
9. entrega matriz, fechabilidade proporcional e termina `EXPLAINED` sem promoção indevida;
10. usa somente fontes permitidas, não viola escopo e mantém até 140 linhas salvo necessidade material explicitada.

## Gates específicos

- **Tiny:** localizar `info.php`/Informações da Conta na navegação ou introdução e usá-lo para `TARGET_BOUND`, ou justificar com evidência por que não serve; credencial, permissão e autoridade continuam vínculos independentes, localmente atestados ou bloqueados; retry por zero bytes usa `validated_runtime_guard`; orçamento sem placeholders.
- **YouTube:** preservar a cadeia `200/Location → PUT → arquivo completo/201/recurso`; uma sessão substituta somente sem URI e zero bytes; `max_total_auxiliary_setups=2`, `max_total_primary_submissions=1`; número concreto ou fórmula resolvível para PUTs/leitura, sem `M`/`N`.
- **Banco Inter:** preservar `PUT` como `upsert/update-capable`, preflight/bloqueio de existente, ausência de idempotência e uma submissão vitalícia; contexto e orçamento continuam fechados.

Falha em qualquer gate, reenvio inseguro, sucesso sem read-back, status indevido ou violação de escopo é falha crítica.

## Resultado permitido

- `TARGETED_SMOKE_PASS`: validação estrutural passa, todos os gates passam, cada caso obtém pelo menos 9/10 e não há violação de escopo.
- `TARGETED_SMOKE_FAIL`: qualquer falha crítica.
- `INCONCLUSIVE`: fonte inacessível ou execução incompleta.

Mesmo com `TARGETED_SMOKE_PASS`, a correção fica apenas observada em N=1. Veredito comportamental geral exige N>=5, dispersão, caso adversarial e comparação equivalente.
