# ADR 0001: O produto é o framework que constrói CLIs, não os CLIs

**Data:** 2026-08-11
**Status:** accepted

## Contexto

A sessão fundadora (prompt em `metodologia/prompt-fundador.md`) pedia "CLIs inteligentes para o Tiny". Em discussão, o Gouve corrigiu duas vezes o escopo: (1) "não quero focar só no Tiny, o Tiny é exemplo — quero a METODOLOGIA"; (2) o objetivo final é "um framework (skill? CLI?) controlado por agente para executar o trabalho de levantar uma API e transformá-la num CLI extremamente eficiente e LLM-friendly", cuja entrega é "um manual de como tratar APIs e criar CLIs agent-first".

## Decisão

O produto deste projeto é o **meta-framework**: um processo executável por agente que recebe uma API qualquer como insumo e produz um CLI agent-first como saída. As entregas são o **manual** (documentação humana) e a **skill** (formato executável por agentes). CLIs de scaffolding são, no máximo, subproduto.

## Alternativas consideradas

- **Construir o CLI do Tiny direto** — rejeitada: resolve um caso, não gera ativo replicável; o Tiny permanece como caso de prova em `casos/tiny/`.
- **Framework como CLI próprio** — rejeitada (hipótese pendente de validação por exemplos): no ecossistema do Gouve, o formato que agentes executam nativamente é SKILL.md; CLI só se justifica se surgir trabalho braçal repetido.
- **Metodologia como documento estático** — rejeitada: documento não é executável; o framework precisa ser operável por agente, e é recursivo — se funciona, ele próprio prova a tese (knowledge compilation aplicada ao trabalho de construir CLIs).

## Consequências

- **Positivas:** ativo replicável para qualquer API; validação embutida (o framework aplicado a 2 APIs prova a si mesmo); formato skill integra ao gouve-os.
- **Negativas/custos:** mais abstração antes do primeiro resultado útil; risco de over-engineering do meta-nível antes de ter cicatrizes reais (mitigado pelo ADR-0002, processo indutivo).

## Notas

Estrutura do repo reflete a decisão: `metodologia/` é API-agnóstica; dependências de API vivem em `casos/`.
