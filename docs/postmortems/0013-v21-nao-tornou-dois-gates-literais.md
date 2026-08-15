# Postmortem 0013: V2.1 não tornou dois gates literais

**Data:** 2026-08-14
**Severidade:** baixa
**Status:** fechado
**Projeto:** CLI Agent-First

## Resumo

O smoke da V2.1 foi refutado. A candidata preservou os invariantes de segurança e corrigiu Banco Inter, mas deixou implícitos dois comportamentos exigidos: identidade da empresa antes do plano no Tiny e uma única sessão substituta segura no YouTube.

## Hipótese / Expectativa

A V2.1 recuperaria as três regressões sem perder concisão nem segurança.

## O que aconteceu de fato

O cenário foi congelado antes das execuções. Três subagentes novos receberam somente a candidata, o briefing e as fontes permitidas. O juiz cego atribuiu 9/10 ao Tiny, 10/10 ao YouTube e 10/10 ao Inter, mas reprovou os gates Tiny e YouTube; o veredito obrigatório foi `SMOKE_REFUTES_H1`.

## Causa-raiz

A skill expressava princípios gerais corretos, porém não transformava os dois casos de fronteira em decisões operacionais inequívocas. “Reconfirmar antes da escrita” não garante contexto conhecido antes do plano; “não repetir ilimitadamente” não autoriza nem limita explicitamente a única repetição segura.

## O que foi bem

O cenário imutável e o juiz cego impediram promoção por impressão. A resposta permaneceu KISS, os status ficaram corretos e Banco Inter passou integralmente.

## O que muda

- O contexto-alvo completo passa a ser precondição literal de criação do plano; sem sensor da API, exige vínculo previamente atestado ou bloqueio.
- A recuperação por fase deve declarar número de tentativas e condição de autorização, não apenas proibir retry ilimitado.
- A V2.1 permanece imutável; qualquer correção será outra versão e outra hipótese congelada.
