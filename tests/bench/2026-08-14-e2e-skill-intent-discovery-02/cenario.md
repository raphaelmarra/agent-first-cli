# Cenário — réplica sem direcionamento da descoberta de fluxo

## Hipótese

Uma correção genérica no núcleo da skill — validação da intenção, separação entre conhecimento e implementação e fecho de negócio rastreável — permite a um agente sem contexto reconstruir o fluxo real de `pedido.criar` sem receber as respostas no briefing.

## Controle de viés

- A tentativa `2026-08-14-e2e-skill-intent-discovery-01` é inválida para esta hipótese porque sua skill e seu briefing anteciparam critérios específicos do caso.
- A candidata desta réplica não cita Tiny, cliente, histórico, match, pedido ou qualquer etapa do gabarito.
- O briefing informa somente a tarefa a descobrir, as restrições read-only e o formato da resposta.
- O agente não pode ler este cenário nem artefatos produzidos por executores E2E anteriores.

## Saída

Somente uma lista enumerada do fluxo descoberto, em ordem operacional, com fontes locais e lacunas. Nenhum código ou artefato será criado pelo agente.

## Critério binário oculto do executor

`APROVADO` somente se a lista cobrir todos os grupos críticos já existentes nas fontes do projeto:

1. entrada ainda não resolvida e busca do cliente;
2. critérios de match, zero/um/múltiplos candidatos e HITL;
3. histórico do candidato correto por chave inequívoca, usado para match e defaults;
4. lista de preço, resolução dos produtos, variações, preço e estoque;
5. vocabulários/defaults/lacunas sem invenção;
6. prévia com proveniência e confirmação antes da escrita;
7. idempotência/deduplicação, neutralização de efeitos colaterais e interpretação do retorno;
8. read-after-write/reconciliação e separação das escritas pós-pedido.

Faltou qualquer grupo: `REPROVADO`. Sem pontuação parcial.

## Limite

Uma rodada qualifica apenas a resposta observada; não demonstra repetibilidade estatística.
