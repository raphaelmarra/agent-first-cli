# ADR 0003: Os 20 padrões de mercado como mapa cognitivo, não checklist

**Data:** 2026-08-11
**Status:** accepted

## Contexto

A sessão fundadora trouxe uma relação de ~20 padrões de mercado (Task-Based Tool, Entity Resolution, HITL, FSM, Durable Workflow, DMN, Saga, HTN, BPMN, Knowledge Compilation, Partial Evaluation, etc.). O primeiro parecer técnico os classificou em "núcleo / nome bonito / não agora", tratando-os como candidatos de implementação. O Gouve corrigiu: "não ignore os frameworks que te passei, eles têm um cognitivo que de alguma forma nos ajuda".

## Decisão

Os 20 padrões são tratados como **mapa cognitivo dos modos de falha** de um agente executando trabalho contra APIs: cada padrão responde uma pergunta cognitiva ("quem é 'Fabiana'?" → Entity Resolution; "posso decidir sozinho?" → DMN/HITL; "o que já sei antes de pensar?" → Knowledge Compilation). O mapa orienta as perguntas feitas durante os walkthroughs dos exemplos (ADR-0002) e a estrutura final do manual/skill — mas **nenhum padrão entra na entrega sem que um exemplo real tenha demonstrado a falha que ele responde**.

## Alternativas consideradas

- **Checklist de implementação** — rejeitada: 6 meses de orquestrador acadêmico; a maioria dos padrões tem versão trivial suficiente (FSM = enum de 5 estados).
- **Ignorar a lista** — rejeitada: ela é o levantamento de mercado que o usuário já fez; descartá-la é jogar fora trabalho de sensemaking.

## Consequências

- **Positivas:** a lista vira instrumento de análise (perguntas a fazer) em vez de backlog; preserva o investimento de pesquisa do usuário; conecta teoria de mercado às cicatrizes reais.
- **Negativas/custos:** exige disciplina de ligar cada seção futura do manual a (a) um modo de falha do mapa e (b) um exemplo real — documentação mais trabalhosa, mas mais defensável.

## Notas

O mapa completo (pergunta cognitiva → padrão) está registrado na conversa da sessão de 2026-08-11 e será incorporado ao manual quando destilado. Padrões que nenhum exemplo real evocar ficam fora da v1.
