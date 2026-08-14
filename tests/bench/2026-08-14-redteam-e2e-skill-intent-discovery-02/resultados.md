# Resultados — red team de viés e generalidade

## Veredito

- cegamento do teste anterior: `REPROVADO`;
- vazamento textual no briefing: não encontrado;
- direcionamento específico na diff da skill: não encontrado;
- generalidade por inspeção/contraexemplos: `PASSA_NAO_DIRECIONAMENTO`;
- causalidade do ganho: `INCONCLUSIVA`.

## Bloqueadores

1. O agente podia acessar `tests/bench/2026-08-14-e2e-skill-intent-discovery-01/cenario.md`, que contém os mesmos oito grupos do gabarito da réplica 02.
2. A candidata 01 e o postmortem 0012 também continham a sequência específica do caso e não foram excluídos pelo briefing.
3. O corpus canônico contém o workflow já montado; assim, o resultado pode ser recuperação de conhecimento disponível, não efeito causal das regras novas.
4. Não houve braço com a skill original usando briefing, corpus, modelo e condições idênticos.
5. Houve uma única execução e a resposta bruta/log de arquivos lidos não foram preservados na bancada 02.

## O que resistiu ao ataque

- O briefing não cita cliente, histórico, match, CPF/CNPJ, produto, preço, estoque, pagamento, idempotência ou reconciliação.
- A diff original→candidata não contém Tiny, cliente, histórico, match, pedido ou outra regra específica do caso.
- Em quatro contraexemplos, as regras novas não forçaram busca quando um ID já estava fornecido nem forçaram histórico onde ele não era pertinente.

## Riscos baixos da candidata

- “descobrir ou auditar um fluxo” pode ser confundido com o objetivo de um CLI operacional de auditoria;
- “localizar sua definição canônica” não declara explicitamente que, em greenfield, o próprio briefing pode ser a fonte canônica.

## Menor réplica válida

Executar A/B original versus candidata, com:

1. briefing idêntico;
2. allowlist física idêntica e hasheada;
3. corpus de requisitos/fatos atômicos, sem workflow pronto, cenários, postmortems ou bancadas anteriores;
4. mesmo modelo e configuração;
5. `N=5` por braço;
6. resposta bruta e log de arquivos consultados preservados;
7. um controle não-Tiny com ID fornecido e sem histórico relevante.

Nenhum teste novo consegue provar retrospectivamente quais arquivos o agente anterior leu; ele só pode replicar a hipótese sem contaminação.
