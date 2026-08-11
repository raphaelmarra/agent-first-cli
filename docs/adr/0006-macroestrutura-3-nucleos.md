# ADR 0006: Macroestrutura em 3 núcleos (modelo → workflow → construir/testar)

**Data:** 2026-08-11
**Status:** accepted · supersedes ADR-0005 (o modelo "Núcleo 1 com Etapas 0/1/2")

## Contexto

O ADR 0005 organizou tudo como etapas de um único Núcleo 1 ("raw até a entrega"). Uma semana de trabalho depois, o desenho mostrou o problema: a Etapa 2 (orquestração) não é uma fase do mesmo processo — é outro **produto de conhecimento**, com insumo, método e critério de validação próprios. E faltava um terceiro arco: construir e testar o resultado com cenários isolados. O modelo correto é o que o Gouve desenhou na sessão: três núcleos sequenciais, cada um alimentando o próximo.

## Decisão

- **Núcleo 1 — Modelo da API:** da documentação raw ao modelo máquina-legível da API. Contém as etapas 0 (inventário) e 1 (grafo ODG + metadados enriquecidos). É o que a skill `modelar-api-agent-first` executa.
- **Núcleo 2 — Workflow do agente:** desenha o fluxo da tarefa de negócio sobre o modelo (ex.: "criar pedido" = buscar cliente → match → histórico → tabela de preço → itens → pagamento/frete inferidos → confirmação única). Exporta Arazzo. Insumo obrigatório: modelo do N1 com slots, defaults inferíveis, risco e constraints.
- **Núcleo 3 — Construir e testar:** implementa o workflow e o valida com cenários isolados (modelo τ-bench: estado final + confirmações comunicadas).

Cada núcleo segue o ciclo de aperfeiçoamento (`metodologia/ciclo-aperfeicoamento.md`) e só se consolida com bancada própria.

## Alternativas consideradas

- **Manter tudo como etapas do Núcleo 1 (ADR 0005)** — rejeitada: etapas implicam fases de um processo; workflow e teste são arcos com artefato, skill e bancada próprios. A prova: a Etapa 2 ficou "crua" enquanto as 0/1 evoluíam 3 versões — são ritmos e donos diferentes.
- **Esperar o N1 fechar para nomear N2/N3** — rejeitada: o nome dá endereço fixo à direção (placeholders curtos), sem especificar antes da hora.

## Consequências

- **Positivas:** cada núcleo evolui no seu ritmo com bancada própria; a fronteira N1→N2 fica explícita (o modelo precisa ter slots/defaults/risco para o workflow ser desenhável — critério de prontidão do N1); macroestrutura bate com o modelo mental do Gouve.
- **Custos:** segunda renomeação em um dia (ADR 0005 de manhã, 0006 à tarde) — mitigado: os paths `metodologia/nucleo-1/etapa-0/1` não mudam; só a Etapa 2 sai do `nucleo-1/`.

## Notas

O que era `metodologia/nucleo-1/etapa-2-orquestracao.md` vira `metodologia/nucleo-2/orquestracao-workflows.md`; Núcleo 3 nasce como placeholder. ADR 0005 permanece como registro da decisão da época (superseded, não apagado).
