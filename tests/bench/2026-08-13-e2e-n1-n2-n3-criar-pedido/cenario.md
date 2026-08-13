# E2E isolado — N1 → N2 → N3 — criar pedido Tiny v2

**Data:** 2026-08-13  
**Objetivo:** verificar se o meta-framework transforma novamente a documentação Tiny v2 em um CLI funcional de `criar-pedido`.

Este cenário deve ser commitado antes da execução. É um teste funcional de uma cadeia completa, não uma medição estatística da variância dos agentes.

## Execução

Usar um subagente novo por etapa:

1. **N1:** documentação raw + skill N1 → modelo da API;
2. **N2:** entrega N1 + skill N2 + schema de envelope → contrato da tarefa;
3. **N3:** entregas N1/N2 + skill N3 + spec N3 → CLI executável;
4. **Verificação:** candidato congelado + contratos → veredito independente.

Cada agente recebe somente os inputs declarados em seu briefing. Não recebe artefatos históricos, pesquisas, código anterior, testes futuros nem o raciocínio dos agentes anteriores.

## Entregas

```text
runs/
  n1/             odg.yaml, renders, lacunas, métricas e relatório
  n2/             contrato YAML, checklist, achados e relatório
  n3/             CLI, mock, autotestes, fixtures e RELATORIO-EXECUTOR.md
  verificacao/    suíte externa, logs, estados observados e resultado.md
resultados.md      veredito E2E
```

O output de uma etapa é o único input variável da seguinte. O orquestrador não corrige entregas entre etapas. Lacuna bloqueante encerra a execução e vira resultado do E2E.

## Gates

### N1

- `odg.yaml` parseável e fonte única;
- fecho de endpoints necessário a `criar-pedido`;
- campos, constraints, erros, risco, exemplos e proveniência, ou lacuna explícita;
- nenhum dado vindo de modelos históricos.

### N2

- contrato YAML parseável;
- todas as referências resolvem no ODG recém-produzido;
- workflow completo: slots, bindings, FSM, risco/HITL, idempotência, erros e plano;
- exemplos usados validam contra o schema de envelope.

### N3

- pacote executável pelo comando registrado;
- ODG, contrato e schema interpretados em runtime;
- CLI executa `criar-pedido` ponta a ponta contra mock stateful;
- mock, autotestes, fixtures e relatório acompanham a entrega;
- engine sem regra do caso Tiny hardcoded.

### Verificação externa

Confirmar:

- happy path cria o pedido correto exatamente uma vez;
- dry-run, cancelamento e bloqueio de negócio produzem zero writes;
- match ambíguo exige HITL antes da escrita;
- falha transitória respeita a política de retry;
- crash/resume não duplica pedido;
- estado final completo não contém efeito colateral;
- todas as saídas estruturadas validam contra o schema.

## Veredito

- **FLUXO COMPLETO:** N1, N2, N3 e verificação passam.
- **FLUXO INCOMPLETO:** alguma etapa falha por problema do framework ou de sua entrega.
- **INCONCLUSIVO:** a própria bancada impede a medição.

Não corrigir esta bancada depois da execução. Nova tentativa usa outro diretório.
