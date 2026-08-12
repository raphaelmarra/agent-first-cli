# activeContext — CLI AGENT-FIRST

**Atualizado:** 2026-08-12 (estado consolidado — N2 v0.3.2 oficial, escala validada, auditoria RAVI)

## Estado atual

**N1 funcional como MVP** (skill `modelar-api-agent-first` v3.3) e **N2 com skill oficial v0.3.2** (`projetar-workflow-agent-first`). Estratégia vigente: **funcional primeiro, otimizar depois do E2E** — gaps de otimização no backlog (`metodologia/nucleo-1/proximas-etapas.md`).

Trajetória do N2: pesquisa 3 ondas (10 frentes) → skill v0.1 → causa-raiz (regra sem procedimento não executa, postmortem 0002) → v0.2 (passada de autonomia) → v0.3 (óticas + gate de conclusão) → v0.3.1 (gate de parse + varredura lista-mestra) → **v0.3.2 (política "fechamento proativo com confirmação", Jurafsky 4 bandas + vocabulário observado)**. Série blind: baseline 6,0 → 9,0 → 10,0 → 11,5/12 → escala 3/3 tarefas → v0.3.2 VALIDADA.

## O que está pronto

- **N1:** skill v3.3 — links raw → modelos por endpoint + grafo + lacunas. E2E Tiny v2 (16 endpoints) em `tests/tiny/` + 17º modelo (incluir-produto) produzido na rodada de escala.
- **N2 skill v0.3.2 oficial:** modelo → **contrato da tarefa em YAML** (fonte única, ADR 0004). Método: 4 passadas em óticas (escopo → criação → auditoria mecânica → estresse → coerência) + gate externo; política de confirmação de 4 bandas (confirm, don't ask); idempotência emulada; erro 2 canais + `retentar_com`; FSM com estado `incerto`.
- **Escala provada:** 3 contratos (pedido, cliente, produto) em `tests/bench/2026-08-11-n2-escala-3-cadastros/` — pipeline N1→N2 ponta a ponta, zero invenção.
- **Formato canônico:** `metodologia/nucleo-2/formato/` (contrato YAML + `envelope.schema.json`).
- **Inventário de tarefas (Passo 0):** tarefa = 1 pivot + fecho de leituras (pesquisa-K, validada com 3 emendas).
- **Processo:** ciclo de aperfeiçoamento com bancada blind + auditoria de escopo via `wire.jsonl`; cadência de duas velocidades (checagem leve para iteração, bancada blind para consolidar).

## Aplicação externa (RAVI, 2026-08-12)

- **Auditoria com lente N2** (`tests/bench/2026-08-12-ravi-audit/`): SDK bem implementado; CLI tasks parcialmente (correção embutida apagada no caminho quente; escritas sem idempotência); API parcialmente. **[Issue #410](https://github.com/filipexyz/ravi/issues/410) aberta** com os 2 gaps críticos + 1 importante ancorados.
- **N2 executado como processo** (`workflow-tasks/`, commit `a4efbd7`): contrato `contrato-tasks.v1.yaml` — workflow completo do domínio tasks (pivot único `tasks.dispatch`, FSM dupla, 14 passos, 19 warnings, 8 lacunas). Descobertas: launch plan armado, sub-pivot `create --agent`, sucesso-falso do `report`, cancel/reopen inexistentes. Ganho = fluxo explícito e verificável + 6 guards novos.

## Pendências conhecidas

- **N1:** segunda API (Meli/Inter) com skill v3.3 sem adaptar passos — critério de "funcional".
- **N3:** CLI simulado a partir dos contratos + bancada 0.8B (`tests/bench/2026-08-11-n2-workflow-piloto/cenario.md` desenhado). Peças de runtime identificadas: controlador FSM, transporte, geradores (render/Arazzo/introspecção), persistência, linter.
- **v0.3.3 candidatas (do RAVI):** outcome `blocked` como canal de primeira classe, `nextCommand` invocável, `suggestions[]` por similaridade no erro.
- **Artefatos fora da estrutura:** `pipeline/`, `tests_pipeline/`, `casos/tiny/odg/` — decisão pendente do Gouve.
- **Validação dinâmica Tiny:** `origem` fiscal e vocabs indocumentados travam tarefas — precisa credencial.
- **Postmortems:** 0001, 0002. Lição-mãe: regra sem procedimento verificável não executa.

## Próximo passo

Decidir com o Gouve: abrir **N3** (CLI simulado a partir dos contratos + runtime), **segunda API do N1** (Meli/Inter — critério de funcional), ou **v0.3.3** da skill N2 (peças do RAVI: outcome `blocked` como canal, `nextCommand` invocável, `suggestions[]` no erro).
