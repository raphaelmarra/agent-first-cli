# CLI AGENT-FIRST — AGENTS.md

## O que é este projeto

Framework executável por agentes que levanta qualquer API raw e produz CLIs agent-first. O produto é o **meta-framework** (metodologia + skill + manual), não os CLIs — ADR 0001. Processo **indutivo**: casos reais primeiro, framework destilado depois — ADR 0002.

## Arquitetura (3 núcleos — ADR 0006)

- **Núcleo 1 — Modelo da API** (`metodologia/nucleo-1/`): da doc raw ao modelo máquina-legível. Etapa 0 = inventário (multi-fonte reconciliada, provenance + confidence); Etapa 1 = grafo ODG (YAML, fonte única; arestas `consumes`/`produces`/`writes`; pipeline 4 passadas; Markdown por domínio é render — ADR 0004) + metadados enriquecidos por campo/endpoint (slots, constraints IDL, erros, risco, defaults inferíveis, proveniência obrigatória — spec v3.1). **Estratégia vigente: funcional primeiro, otimizar depois do E2E** — gaps e melhorias no backlog `metodologia/nucleo-1/proximas-etapas.md`
- **Núcleo 2 — Workflow do agente** (`metodologia/nucleo-2/`): tarefas de negócio sobre o modelo (entity resolution, defaults inferidos, HITL por risco, confirmação única); export Arazzo
- **Núcleo 3 — Construir e testar** (`metodologia/nucleo-3/`): implementa os workflows e valida com cenários isolados (modelo τ-bench). **Spec v0.1 oficial em `metodologia/nucleo-3/spec/`** (9 blocos, requisitos `N3-R-*`, fatiamento núcleo/extensão; decisões no ADR 0008): CLI determinístico em Python que interpreta ODG + contrato em runtime, journal JSONL com crash→resume, validação por suíte de conformidade independente

## Como aperfeiçoar um núcleo

Ciclo reproduzível obrigatório (pesquisa → spec → bancada → executor isolado → veredito): `metodologia/ciclo-aperfeicoamento.md`. Nenhuma melhoria de núcleo fora dele.

## Skill executável

- **`skills/modelar-api-agent-first/`** — a forma executável do Núcleo 1: briefing versionado que o agente executor recebe. A spec em `metodologia/nucleo-1/` é a referência normativa; a skill é o roteiro operacional. Mudança de metodologia = mudança nos dois (spec manda, skill reflete). Toda versão da skill é validada em bancada antes de consolidar.
- **`skills/projetar-workflow-agent-first/`** — a forma executável do Núcleo 2 (v0.3.3, oficial): modelo da API → contrato da tarefa em YAML (fonte única, `metodologia/nucleo-2/formato/` — inclui `envelope.schema.json`, envelope normativo de saída do CLI). Mesma regra: spec/referência manda, skill reflete, consolidação só após bancada.

## Regras deste projeto

- **Markdown de domínio é artefato gerado.** Editar à mão é proibido; edita-se o `odg.yaml` e re-renderiza.
- **Lacuna se registra, não se inventa.** Doc não diz → vira checkbox de lacuna, nunca suposição.
- **Critério de teste antes de execução** (scenario-testbench): `cenario.md` commitado antes de rodar.
- **PRESERVAR O BENCHMARK.** A partir do primeiro commit pré-execução, uma bancada é evidência imutável: é proibido editar, completar, corrigir, limpar, reutilizar ou sobrescrever seu cenário, briefings, inputs, implementação entregue, testes, logs, saídas e resultados. Réplica, correção, nova tentativa ou metodologia revisada cria **outro diretório de bancada**, com novo ID, e apenas referencia a anterior. Execução interrompida permanece registrada como interrompida; nunca é convertida retroativamente em execução válida.
- **Casos em `casos/` são evidência** — nunca reescrever relatórios datados; correção factual vira nota nova ou doc novo.
- Commits em Conventional Commits; releases via release-please (quando houver executável).

## Início de sessão

Ler `memory-bank/activeContext.md` antes de trabalhar. Decisões em `docs/adr/`, aprendizados em `docs/til/`, auditorias em `metodologia/auditorias/`.
