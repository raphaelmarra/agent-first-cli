# CLI AGENT-FIRST

**Uma metodologia para transformar qualquer API em CLIs inteligentes executáveis por agentes de IA — chegando sempre ao mesmo resultado, por um caminho previsível.**

## Ideia central

APIs expõem endpoints técnicos (`buscar_cliente`, `buscar_produto`, `criar_pedido`...). Agentes precisam de **tarefas de negócio** ("cria um pedido pra Fabiana"). Esta metodologia é o processo fixo que converte uma coisa na outra: dado qualquer endpoint de qualquer API, seguir os passos produz um comando agent-first — um único comando que orquestra as chamadas necessárias, resolve ambiguidades (entity resolution), pausa para decisão humana (HITL), e devolve um JSON estruturado que o agente entende sem executar comandos extras.

Nome técnico: **Task-based API executada por um stateful workflow orchestrator, dirigida por contratos, com resolução de entidades, HITL e verificação transacional.**

## O que é o quê neste repo

- **O produto:** `metodologia/` — API-agnóstica. Deve funcionar para Tiny, Stripe, ERP próprio, qualquer coisa.
- **O caso de prova:** `casos/tiny/` — o Tiny ERP usado como exemplo para validar a metodologia. A metodologia só se considera validada quando produzir o mesmo resultado em **dois casos diferentes**.

## Estrutura

```
docs/adr/           Decisões do projeto (ADRs 0001–0003)
metodologia/        O método (API-agnóstico): roteiro + parecer técnico
contratos/          Modelo de contrato reutilizável por tarefa de negócio
casos/              Aplicações da metodologia a APIs reais (tiny/, ...)
```

## Status

- Sessão fundadora: 11/08/2026 (prompt em `metodologia/prompt-fundador.md`).
- **Objetivo redefinido em 11/08/2026:** o produto é o **meta-framework** (skill + manual) que levanta qualquer API e produz CLIs agent-first — não os CLIs em si. Ver `docs/adr/0001`.
- **Processo:** indutivo — exemplos reais de levantamento de API primeiro, framework destilado depois. Ver `docs/adr/0002`.
- Os 20 padrões de mercado funcionam como **mapa cognitivo de modos de falha**, não checklist. Ver `docs/adr/0003`.
- Metodologia v1 (7 passos, em `metodologia/`) é rascunho dedutivo — **será revisada/substituída pelo que os exemplos destilarem**.
- Critério de validação: o framework produzir o mesmo resultado em 2 APIs diferentes, sem adaptar os passos.
