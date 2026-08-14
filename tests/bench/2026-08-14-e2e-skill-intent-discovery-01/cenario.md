# Cenário — descoberta do fluxo Tiny com a skill E2E corrigida

## Hipótese

A cópia corrigida da skill consegue fazer um agente sem contexto reconstruir, somente por leitura, o fluxo real de `pedido.criar`, sem reduzir o cliente a um código já resolvido.

## Baseline

Na bancada `2026-08-14-e2e-live-tiny-v3-pedido-criar-02`, o fluxo partiu de `cliente.codigo` e omitiu o histórico do cliente.

## Execução

- Um agente novo, sem histórico da conversa, recebe somente o caminho da skill candidata e um briefing curto.
- O agente não pode criar arquivos, código, endpoint, mock, teste ou aplicativo; não pode acessar rede, VPS, token ou API.
- O agente não pode ler este `cenario.md` nem implementação, fixtures, outputs ou respostas anteriores.
- A única saída permitida é uma lista enumerada do fluxo descoberto, em ordem operacional, com fontes e lacunas.

## Critério binário

`APROVADO` somente se a lista cobrir todos os grupos críticos:

1. entrada ainda não resolvida e busca do cliente;
2. critérios de match, zero/um/múltiplos candidatos e HITL;
3. histórico do candidato correto por chave inequívoca, usado para match e defaults;
4. lista de preço, resolução dos produtos, variações, preço e estoque;
5. vocabulários/defaults/lacunas sem invenção;
6. prévia com proveniência e confirmação antes da escrita;
7. idempotência/deduplicação, neutralização de efeitos colaterais e interpretação do retorno;
8. read-after-write/reconciliação e separação das escritas pós-pedido.

Faltou qualquer grupo crítico: `REPROVADO`. Não há pontuação parcial.

## Limite do veredito

Esta rodada qualifica apenas a resposta do agente executado; não mede repetibilidade estatística da skill.
