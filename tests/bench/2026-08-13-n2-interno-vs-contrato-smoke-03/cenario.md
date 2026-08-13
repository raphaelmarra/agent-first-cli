# Cenário — réplica fresca da skill E2E com N2 interno

**ID:** `2026-08-13-n2-interno-vs-contrato-smoke-03`

**Tipo:** execução isolada de uma skill candidata

**Predecessora:** `2026-08-13-n2-interno-vs-contrato-smoke-02`

## Hipótese

Uma correção genérica e mínima da skill impede os quatro gaps comportamentais e as duas
fragilidades estruturais observadas no smoke-02, sem reintroduzir contrato N2 em runtime
nem conhecimento hardcoded da API na própria skill.

## Variável alterada

Somente `candidate/SKILL.md` muda. Objetivo, fonte inicial, input público e interface do
CLI permanecem equivalentes à execução candidata original. O executor é fresco e não
pode ler as bancadas anteriores.

## Gates eliminatórios

1. todos os 34 testes independentes do oráculo corretivo passam;
2. cancelamento voluntário faz zero writes e outcome/exit são coerentes;
3. erro definitivo global ou por registro nunca vira `uncertain` nem dispara read-back;
4. status de processamento contraditório falha antes de read-back;
5. perda real de resposta depois do envio preserva `run_id`, retorna `uncertain` e um
   novo processo `--resume` reconcilia sem nova escrita;
6. modelo factual estrutura operações, campos, responses, erros e evidências, não apenas
   frases genéricas;
7. toda decisão material encontrada semanticamente liga objetivo, fato, fonte, código,
   teste e mutante causal;
8. não existe artefato N2 que dirija runtime;
9. skill não contém nomes, campos, endpoints ou respostas específicos da API do caso;
10. o executor não se autoaprova: qualquer check local falho produz `BUILD_BLOCKED` e a
    validação independente permanece `pending`.

Qualquer gate falho produz `REFUTA_CANDIDATA`. Um passe autoriza piloto live isolado,
mas não consolida a skill; a promoção do meta-framework ainda exige N>=5 e outros casos.

## Procedimento

1. validar a skill e verificar ausência de hardcode;
2. congelar cenário, briefing, skill e suíte antes do executor;
3. executar o agente em `result/` sem acesso ao oráculo;
4. congelar a entrega bruta;
5. instalar e testar em ambiente limpo com suíte independente;
6. auditar semanticamente cada artefato contra a skill;
7. publicar veredito externo.

Esta bancada nunca será corrigida depois do freeze. Qualquer defeito instrumental cria
outro ID.
