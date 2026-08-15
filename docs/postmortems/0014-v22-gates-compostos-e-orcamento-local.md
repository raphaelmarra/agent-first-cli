# Postmortem 0014: V2.2 manteve gates compostos e orçamento local

**Data:** 2026-08-14
**Severidade:** baixa
**Status:** fechado
**Projeto:** CLI Agent-First

## Resumo

A V2.2 executou as ações pretendidas, mas falhou no smoke porque ainda permitia equivalências implícitas: empresa conhecida substituiu autoridade comprovada, inferência correta apareceu sem sua cadeia documental e um novo plano podia parecer capaz de reiniciar o orçamento.

## Causa-raiz

Os novos campos eram explícitos individualmente, mas suas condições de conclusão não eram conjuntivas nem tinham uma única fonte de orçamento. O agente pôde satisfazer a ideia geral sem demonstrar cada precondição independente.

## O que foi bem

Tiny e YouTube passaram em toda a rubrica comum, a ação segura de sessão apareceu com limite numérico, Banco Inter preservou a semântica `upsert` e nenhuma resposta violou o escopo.

## O que muda

- Cada dimensão de contexto terá estado e evidência próprios; nenhuma compensará outra.
- Inferência que autoriza efeito exigirá premissas documentadas e derivação reproduzível.
- O orçamento será vitalício por intenção e compartilhado entre planos, retries e retomadas.
- A V2.2 não será alterada; a correção seguirá em nova candidata e nova bancada.
