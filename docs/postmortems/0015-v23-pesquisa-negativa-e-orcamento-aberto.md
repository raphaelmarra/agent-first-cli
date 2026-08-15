# Postmortem 0015: V2.3 permitiu pesquisa negativa e orçamento abertos

**Data:** 2026-08-15
**Severidade:** baixa
**Status:** fechado
**Projeto:** CLI Agent-First

## Resumo

A V2.3 corrigiu YouTube e Banco Inter, mas falhou porque uma execução não encontrou o sensor Tiny já conhecido e dois limites apareceram como símbolos. O desenho também tratava prova de zero bytes como inferência documental, embora ela pertença ao runtime controlado.

## Causa-raiz

Faltavam três critérios de conclusão: busca mínima antes de declarar sensor ausente, categoria para evidência determinística do transporte e regra proporcional para transformar fórmulas em inteiros antes de um plano executável.

## O que foi bem

Os quatro gates ficaram conjuntivos, a cadeia documental do YouTube passou e o orçamento vitalício do Inter eliminou a ambiguidade entre planos.

## O que muda

- Declaração de sensor ausente exige busca registrada no catálogo por identidade, conta, perfil e introspecção.
- Fronteira pode ser documentada, derivada de sequência documentada ou validada por guarda determinística de runtime.
- Explicação pode apresentar fórmula; plano executável exige inteiro e bloqueia placeholders.
- A V2.3 não será alterada; a correção seguirá em nova candidata e nova bancada.
