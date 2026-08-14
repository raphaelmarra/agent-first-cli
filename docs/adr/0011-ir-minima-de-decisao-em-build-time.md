# ADR 0011: IR mínima de decisão em build-time

**Data:** 2026-08-14  
**Status:** proposed

## Contexto

O projeto preserva três domínios semânticos: fatos da API, desenho da tarefa e construção
do CLI. Duas arquiteturas foram testadas ou propostas para ligá-los:

- contrato N2 integral interpretado por uma engine universal em runtime (ADR 0008 e
  hipótese inicial do ADR 0010);
- lowering de N2 somente no raciocínio do agente, compilado diretamente em um CLI
  específico (skill E2E v0.3).

A primeira mantém uma fonte semântica, mas cobra engine e formato extensos. A segunda é
menor, porém a bancada corretiva encontrou decisões sem rastreabilidade suficiente. O
postmortem 0012 mostrou o mecanismo de risco: a intenção pode ser reduzida no cenário,
briefing e suíte, e então implementação e autotestes concordam sobre o contrato errado.

## Decisão proposta

Testar uma arquitetura híbrida: persistir uma **IR mínima de decisão apenas em build-time**
e compilar dela um CLI específico em Python. O runtime não interpreta a IR nem depende de
uma DSL universal; o pacote preserva a IR, seus hashes e um source map para tradução,
auditoria e impacto de mudança.

A IR conterá somente semântica que não pode desaparecer entre intenção e código:

- cláusulas do objetivo, pré-condições, pós-condições e efeitos proibidos;
- referências a operações e bindings do ODG;
- resolvers, estados, guardas e outcomes fechados;
- autoridade, perfil de risco e gate humano;
- write-ahead, chave por escrita, commit desconhecido, reconciliação e compensação;
- referências de evidência e testes.

O ODG continua factual e neutro. Arazzo continua export. ReAct pode orientar o agente
durante pesquisa e construção, mas o CLI entregue é determinístico.

Esta decisão só se torna `accepted` após bancada comparativa e avaliação independente.
Enquanto estiver `proposed`, não substitui o ADR 0008 nem o ADR 0010 e não promove a nova
skill.

## Alternativas consideradas

- **Manter contrato N2 integral em runtime** — preserva generalidade, mas ainda não provou
  que a engine universal compensa o custo no vertical slice.
- **Manter N2 efêmero** — reduz arquivos, mas elimina a referência independente necessária
  à translation validation e repetiu a erosão de intenção.
- **Gerar testes diretamente do objetivo e ODG, sem IR** — deixa guardas, autoridade e
  semântica transacional implícitas; o mesmo intérprete humano pode errar nos dois lados.
- **Adotar planner HTN/PDDL** — adiciona modelo de ação e busca para workflows já conhecidos
  e não resolve proveniência ou autorização.

## Consequências

- **Positivas:** semântica auditável sem custo de interpretação em runtime; CLI específico
  e simples; RTM e testes independentes podem ser derivados de uma fonte anterior ao
  código; mudança de API ou objetivo tem impacto localizável.
- **Negativas/custos:** surge um artefato adicional que precisa de schema, versionamento e
  validação; compilador e verificador podem compartilhar defeitos; a IR pode crescer e
  recriar o contrato pesado se não houver orçamento de complexidade.
- **Controles:** schema fechado, conteúdo mínimo, source map bidirecional, translation
  validation independente, teste de subtração por campo e limite de tamanho medido, não
  usado como gate compensatório de segurança.

## Notas

- Base de pesquisa: `metodologia/pesquisas/2026-08-14-skill-e2e-hibrida/fontes.md`.
- Especificação candidata: `metodologia/nucleo-3/planos/2026-08-14-especificacao-candidata-skill-e2e-v04.md`.
- Bancada: `tests/bench/2026-08-14-e2e-skill-v04-hybrid-01/`.

