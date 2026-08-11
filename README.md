# CLI AGENT-FIRST

**Uma metodologia para transformar qualquer API em CLIs inteligentes executáveis por agentes de IA — chegando sempre ao mesmo resultado, por um caminho previsível.**

## Ideia central

APIs expõem endpoints técnicos (`buscar_cliente`, `buscar_produto`, `criar_pedido`...). Agentes precisam de **tarefas de negócio** ("cria um pedido pra Fabiana"). Esta metodologia é o processo fixo que converte uma coisa na outra: dado qualquer endpoint de qualquer API, seguir os passos produz um comando agent-first — um único comando que orquestra as chamadas necessárias, resolve ambiguidades (entity resolution), pausa para decisão humana (HITL), e devolve um JSON estruturado que o agente entende sem executar comandos extras.

Nome técnico: **Task-based API executada por um stateful workflow orchestrator, dirigida por contratos, com resolução de entidades, HITL e verificação transacional.**

## O que é o quê neste repo

- **O produto:** `metodologia/` — API-agnóstica. Deve funcionar para Tiny, Stripe, ERP próprio, qualquer coisa.
- **Os casos de prova:** `casos/` — Tiny ERP, Banco Inter e Mercado Livre usados para validar a metodologia. A metodologia só se considera validada quando produzir o mesmo resultado em **casos diferentes sem adaptar os passos**.

## Estrutura

```
docs/adr/           Decisões do projeto (ADRs 0001–0006)
docs/til/           Aprendizados registrados
metodologia/        O método (API-agnóstico)
  nucleo-1/         Núcleo 1 — Modelo da API (etapas 0 e 1)
  nucleo-2/         Núcleo 2 — Workflow do agente (placeholder)
  nucleo-3/         Núcleo 3 — Construir e testar (placeholder)
  pesquisas/        Relatórios brutos dos swarms de pesquisa
  auditorias/       Auditorias de qualidade/escala
contratos/          Modelo de contrato reutilizável por tarefa de negócio
skills/             Forma executável da metodologia (briefings versionados para agentes)
casos/              Aplicações a APIs reais (tiny/, banco-inter/, mercado-livre/)
tests/bench/        Bancadas de validação com critérios pré-commitados
```

## Os 3 núcleos (ADR 0006)

| Núcleo | O que faz | Status |
|---|---|---|
| **1 — Modelo da API** (`nucleo-1/`) | Da doc raw ao modelo máquina-legível: Etapa 0 = inventário multi-fonte reconciliado; Etapa 1 = grafo ODG (YAML, fonte única) + metadados enriquecidos por campo/endpoint (slots, constraints, erros, risco, defaults inferíveis) | Etapa 0 validada em 3 APIs; Etapa 1 spec v3.1 + skill executável; bancada piloto concluída (INCONCLUSIVO, destrave em andamento) |
| **2 — Workflow do agente** (`nucleo-2/`) | Tarefas de negócio sobre o modelo: entity resolution, defaults inferidos de cadastro/histórico, HITL por risco, confirmação única; export Arazzo | direção (placeholder) |
| **3 — Construir e testar** (`nucleo-3/`) | Implementa os workflows e valida com cenários isolados (modelo τ-bench: estado final + confirmações) | direção (placeholder) |

## Status

- Sessão fundadora: 11/08/2026 (prompt em `metodologia/prompt-fundador.md`).
- **Objetivo redefinido em 11/08/2026:** o produto é o **meta-framework** (skill + manual) que levanta qualquer API e produz CLIs agent-first — não os CLIs em si. Ver `docs/adr/0001`.
- **Processo:** indutivo — exemplos reais de levantamento de API primeiro, framework destilado depois. Ver `docs/adr/0002`.
- Os 20 padrões de mercado funcionam como **mapa cognitivo de modos de falha**, não checklist. Ver `docs/adr/0003`.
- Metodologia v1 (7 passos, em `metodologia/metodologia.md`) é rascunho dedutivo — **sendo substituída etapa a etapa** pelo que os exemplos destilam.
- **11/08/2026 — Etapa 0 validada em 3 APIs reais** (Banco Inter, Tiny, Mercado Livre; ver `casos/validacao-3-apis.md`); grafo YAML adotado como fonte única (ver `docs/adr/0004`).
- Critério de validação: o framework produzir o mesmo resultado em 2+ APIs diferentes, sem adaptar os passos.
