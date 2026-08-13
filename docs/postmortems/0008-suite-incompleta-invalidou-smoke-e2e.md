# Postmortem 0008: suíte incompleta invalidou o smoke E2E

**Data:** 2026-08-13

**Severidade:** média

**Status:** aberto

**Projeto:** CLI AGENT-FIRST

## Resumo

O primeiro smoke da skill E2E unificada chegou a um candidato completo, mas a suíte independente não conseguiu medi-lo. O mock externo reproduziu corretamente o default perigoso da operação pivot, porém não implementou as leituras que um workflow N2 legítimo executa antes e depois da escrita.

## Hipótese / Expectativa

Esperávamos que uma suíte congelada antes do candidato testasse o pacote como caixa-preta: resolver cliente, criar um pedido, provar a preservação do cliente e validar crash/resume e mutantes.

## O que aconteceu de fato

1. Cenário, suíte e candidato foram congelados na ordem correta.
2. O candidato entregou quatro operações no fecho e 9/9 testes próprios verdes.
3. A suíte externa executou 12 testes: 8 passaram e 4 falharam.
4. Happy path, dry-run, aborto e crash/resume pararam na primeira busca de contato com HTTP 404.
5. Nenhum desses quatro testes alcançou a operação de incluir pedido.
6. Inspeção posterior mostrou que o mock só aceitava `pedido.incluir.php`.

## Causa-raiz

O cenário exigiu um “mock da operação pivot fiel ao default”, mas não disse de forma eliminatória que o mock precisava cobrir **todo o fecho de operações permitido ao workflow**. A autoria independente otimizou para o oracle principal e implementou somente o pivot.

Por que isso escapou:

1. a calibração pré-execução provou apenas os dois comportamentos do pivot;
2. não havia driver de referência que atravessasse resolução → escrita → read-back;
3. a suíte não tinha teste que distinguisse “endpoint auxiliar ausente” de “candidato inseguro”;
4. os mutantes não dependiam de um baseline verde e passaram por qualquer falha anterior;
5. a interface de retomada não foi inteiramente pinada no briefing.

## O que foi bem

- cadeia de custódia permitiu atribuir a falha sem alterar artefatos;
- o oracle de omissão estava correto e foi comprovado antes do candidato;
- o executor não recebeu o nome do campo nem o valor seguro;
- o candidato encontrou e neutralizou o efeito que motivou a experiência;
- o pacote congelado permitiu reproduzir o HTTP 404 e o hash declarado.

## O que foi mal

- “mock fiel” foi definido por endpoint, não pelo fecho do workflow;
- a suíte externa conhecia o efeito, mas não o caminho operacional até ele;
- testes mutantes aceitavam falso positivo quando o baseline já falhava;
- a execução diagnóstica criou artefatos efêmeros no diretório de trabalho, embora o commit congelado tenha permanecido intacto.

## Lições aprendidas

Independência não basta: a suíte precisa de **completude operacional** e calibração positiva. Em CLIs agent-first, o oracle é o estado final, mas o mock deve aceitar todas as chamadas oficiais necessárias para chegar a esse estado. Mutation testing só é válido depois que o mesmo cenário passa sem mutação.

## Ações

- [ ] criar nova bancada, sem editar a anterior — framework — imediato
- [ ] declarar e mockar o fecho completo antes do executor — bancada — imediato
- [ ] fixar a interface de retomada no briefing — bancada — imediato
- [ ] exigir baseline verde no setup de cada teste mutante — bancada — imediato
- [ ] calibrar cada endpoint e o percurso E2E do mock — bancada — imediato
- [ ] executar auditoria de hardcode para campos da tarefa, não só para o oracle — bancada — imediato
