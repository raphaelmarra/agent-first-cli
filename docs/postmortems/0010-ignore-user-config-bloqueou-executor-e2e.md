# Postmortem 0010: `ignore-user-config` bloqueou o executor E2E

**Data:** 2026-08-14
**Severidade:** baixa
**Status:** fechado
**Projeto:** CLI AGENT-FIRST

## Resumo

A primeira execução da nova bancada E2E não produziu código porque o Codex CLI iniciou
com filesystem `read-only`. O efeito ficou restrito à bancada local; não houve acesso a
credencial nem escrita no Tiny.

## Expectativa e ocorrido

Esperávamos um executor efêmero com raiz isolada e `workspace-write`. A combinação usada
aplicou `--ignore-user-config` depois das opções globais, e o processo efetivo declarou
`sandbox: read-only`. A primeira tentativa de patch foi recusada e o executor entregou
`BUILD_BLOCKED`.

## Causa-raiz

Foi adicionada uma proteção não exigida sem um probe prévio. No Codex CLI v0.147.0,
`--ignore-user-config` redefine a política de sandbox; informar `workspace-write` não a
restaura. Um probe sem essa flag criou o arquivo esperado normalmente.

## O que foi bem

O isolamento conteve o impacto, o log bruto foi preservado e nenhum artefato antigo ou
segredo foi lido. A falha aconteceu antes da implementação.

## Ação aplicada

- [x] preservar a execução como `INTERRUPTED_INFRA`;
- [x] proibir rerun no mesmo diretório;
- [x] exigir probe de escrita antes do próximo executor;
- [x] remover `--ignore-user-config` da réplica e manter o isolamento por raiz local,
  `AGENTS.md`, sessão efêmera e ausência do token.
