# Perfis de risco e method packs

## Índice

1. Núcleo invariável
2. Seleção de perfil
3. Packs condicionais
4. Authority boundary
5. Teste de subtração

## Núcleo invariável

Aplicar a todo CLI:

- Goal Contract autorizado;
- ODG factual com provenance e gaps;
- IR mínima de decisão e source map;
- validação antes de I/O;
- output JSON estável e help acionável;
- threat model e least privilege;
- testes antes do código;
- veredito independente.

## Seleção de perfil

Escolher o maior perfil acionado por qualquer operação:

| Perfil | Gatilho | Pack |
| --- | --- | --- |
| `read_only` | zero escrita e zero efeito externo material | núcleo + paginação/limites/privacidade |
| `single_write` | exatamente uma escrita reversível ou isolável | núcleo + W |
| `multi_write` | duas ou mais escritas, inclusive sub-pivot | núcleo + W + M |
| `high_impact` | destrutivo, financeiro, jurídico, direitos, segurança ou difícil de reverter | núcleo + W + M quando aplicável + H |

Não reduzir o perfil porque o endpoint parece simples. Classificar a chamada com payload,
efeitos e contexto de autoridade.

## Packs condicionais

### Pack W — escrita

- plano hasheado e uma confirmação antes do pivot;
- journal persistente, flush/fsync, lock e resume;
- chave por escrita e write-ahead;
- unknown commit, reconciliação e read-back;
- estado final inteiro e efeitos proibidos;
- fault injection antes/depois do envio;
- mutation dos controles críticos.

### Pack M — múltiplas escritas

- ordem explícita e identificador por sub-pivot;
- idempotência por escrita, não apenas por run;
- estados possíveis após cada fronteira;
- compensação, forward recovery ou escalada;
- crash durante compensação e resume;
- prova de que compensar não é tratado como apagar todas as consequências.

Exercer o pack em cada fronteira entre escritas, incluindo falha e crash durante
compensação. [AF-R-SAFE-07]

### Pack H — alto impacto

- action budget com teto de valor, quantidade, tempo e recursos;
- aprovação humana por autoridade competente;
- análise de controle inseguro (STPA leve ou método equivalente);
- dry-run e piloto isolado obrigatórios;
- rollback/containment e monitoramento;
- IV&V organizacionalmente independente quando o impacto justificar.

## Authority boundary

Declarar:

- operações permitidas e proibidas;
- recursos, tenants, contas e ambientes permitidos;
- origens de credencial e escopos mínimos;
- hosts e redirects permitidos;
- action budget e validade temporal;
- quem pode aprovar, corrigir, cancelar e ampliar escopo;
- stop conditions automáticas.

O modelo não pode criar, interpretar extensivamente ou elevar a própria autoridade.
Replanning preserva objetivo, budget e fronteiras.

## Teste de subtração

Para cada fragmento do pack, responder:

1. qual falha exclusiva ele controla?;
2. qual artefato produz?;
3. quem consome?;
4. como é verificado?;
5. o que se perde ao removê-lo?

Remover o fragmento quando a perda for irrelevante. Nunca remover um gate hard por redução
de linhas, custo ou tempo.
