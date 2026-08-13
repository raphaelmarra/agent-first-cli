# Postmortem 0007: validação local não prova cobertura global na N1 v4.2

**Data:** 2026-08-13  
**Severidade:** média  
**Status:** aberto  
**Projeto:** CLI AGENT-FIRST

## Resumo

A v4.2 validou corretamente a bijeção entre erros já modelados, mas não comparou esse conjunto com todos os status documentados na fonte. O smoke reprovou antes do N2.

## Causa-raiz

A regra de cobertura foi escrita como relação interna entre outcome e `errors[]`. O executor satisfez essa relação reduzindo ambos ao mesmo subconjunto. Faltou tornar explícita a igualdade global entre evidência da fonte, outcome e contrato.

O mesmo padrão apareceu em outros controles: `unknown`, paginação e saturação foram validados localmente sem conferir o universo completo pertinente.

## O que foi bem

- Core e formatos foram preservados.
- Sintaxe, round-trip, schema, IDs e refs passaram.
- O smoke N=1 impediu nova bancada N=5 defeituosa.

## Ações

- [ ] Tornar os quatro gates globais explícitos, sem acrescentar método ou artefato — responsável: projeto — antes de nova candidata.
- [ ] Manter a redação KISS e o schema autocontido — responsável: projeto — na próxima revisão.
- [ ] Executar novo smoke N=1 em diretório novo — responsável: projeto — somente após revisão independente.

## Critério de fechamento

Smoke com G1, G2 e G3 aprovados e G4 executado conforme o handoff.
