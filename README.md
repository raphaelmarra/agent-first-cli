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
docs/adr/           Decisões do projeto (ADRs 0001–0004)
docs/til/           Aprendizados registrados
metodologia/        O método (API-agnóstico)
  nucleos/          Os núcleos do framework (00-inventário, 01-grafo-dependências)
  pesquisas/        Relatórios brutos dos swarms de pesquisa
  auditorias/       Auditorias de qualidade/escala
contratos/          Modelo de contrato reutilizável por tarefa de negócio
casos/              Aplicações a APIs reais (tiny/, banco-inter/, mercado-livre/)
tests/bench/        Bancadas de validação com critérios pré-commitados
```

## Os núcleos

| Núcleo | O que faz | Status |
|---|---|---|
| **0 — Inventário** (`nucleos/00-inventario.md`) | Descobrir todos os endpoints da API, multi-fonte reconciliada, com provenance e confiança | especificado + validado em 3 APIs |
| **1 — Grafo de dependências** (`nucleos/01-grafo-dependencias.md`) | ODG em YAML como fonte única (arestas `consumes`/`produces`/`writes`), pipeline de 4 passadas, render Markdown por domínio | especificado; executável em construção |
| **2 — Orquestração** | Workflows de tarefas de negócio sobre o grafo; export em Arazzo | direção no ADR 0004 |

## Status

- Sessão fundadora: 11/08/2026 (prompt em `metodologia/prompt-fundador.md`).
- **Objetivo redefinido em 11/08/2026:** o produto é o **meta-framework** (skill + manual) que levanta qualquer API e produz CLIs agent-first — não os CLIs em si. Ver `docs/adr/0001`.
- **Processo:** indutivo — exemplos reais de levantamento de API primeiro, framework destilado depois. Ver `docs/adr/0002`.
- Os 20 padrões de mercado funcionam como **mapa cognitivo de modos de falha**, não checklist. Ver `docs/adr/0003`.
- Metodologia v1 (7 passos, em `metodologia/metodologia.md`) é rascunho dedutivo — **sendo substituída núcleo a núcleo** pelo que os exemplos destilam.
- **11/08/2026 — Etapa 0 validada em 3 APIs reais** (Banco Inter, Tiny, Mercado Livre; ver `casos/validacao-3-apis.md`); grafo YAML adotado como fonte única (ver `docs/adr/0004`).
- Critério de validação: o framework produzir o mesmo resultado em 2+ APIs diferentes, sem adaptar os passos.
