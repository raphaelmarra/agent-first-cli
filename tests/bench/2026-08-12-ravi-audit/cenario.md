# Cenário — auditoria do RAVI (SDK + CLI) usando SOMENTE a skill N2 como lente

**Pergunta (do Gouve):** usando somente a skill N2 (`projetar-workflow-agent-first` v0.3.2) como referencial de avaliação, um agente descobre se o SDK e o CLI do RAVI estão bem implementados — e que melhorias o nosso sistema sugere?

## Escopo

- **Repo:** `fonte-ravi/` (clone shallow de `github.com/filipexyz/ravi`, 2026-08-12)
- **Domínio escolhido pelo orquestrador:** **tasks** — ciclo de vida de trabalho com estados e escritas (o mais próximo do território N2)
- **Superfícies:** `packages/ravi-os-sdk/` (SDK TypeScript: client, errors, schemas, streaming) + `src/cli/commands/tasks*.ts` e infra compartilhada do CLI (`src/cli/expected-error.ts`, `pagination.ts`, `provenance.ts`, `confirmation-policy*`, `inspection-output.ts`) + `openapi.json` (superfície da API)

## Regras da auditoria

1. O avaliador recebe **SOMENTE a skill N2** como referencial — nenhuma pesquisa, bancada anterior ou doc do projeto.
2. Cada achado exige âncora `arquivo:linha` no código do RAVI.
3. Cada proposta de melhoria exige mapeamento à regra da skill que a fundamenta.
4. **Honestidade obrigatória nos dois sentidos:** registrar o que está BOM (conforme ou além da skill) com o mesmo rigor do que está faltando. Não é caça a defeitos.
5. Severidade por achado: crítico (quebra agente pequeno) / importante (falta esperada) / oportunidade (diferencial).

## Critérios de leitura (orquestrador)

- A lente N2 cobre: envelope de saída estruturado, erro em 2 canais com correção embutida, códigos estáveis, idempotência, estado fora do contexto, confirmação por custo de erro (4 bandas), introspecção/descobribilidade, warnings/next_steps, schema enxuto para modelo pequeno.
- **Veredito esperado:** parecer "bem implementado / parcialmente / mal" por superfície + top 5 melhorias priorizadas.

## Pre-mortem

- A skill é de DESIGN, não de auditoria — o agente pode forçar a lente (achar problema onde não há). Mitigação: âncora arquivo:linha obrigatória + registro simétrico do que está bom.
- RAVI é runtime de agentes (não CLI de negócio sobre ERP) — partes da lente podem não se aplicar (ex.: ER de cliente). O auditor deve declarar "não se aplica" em vez de inventar gap.

## Execução

1 agente auditor → `avaliacao-tasks.md`. Revisão do orquestrador + Gouve.
