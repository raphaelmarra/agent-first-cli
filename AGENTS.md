# CLI AGENT-FIRST — AGENTS.md

## O que é este projeto

Framework executável por agentes que levanta qualquer API raw e produz CLIs agent-first. O produto é o **meta-framework** (metodologia + skill + manual), não os CLIs — ADR 0001. Processo **indutivo**: casos reais primeiro, framework destilado depois — ADR 0002.

## Arquitetura do Núcleo 1

O **Núcleo 1** cobre o caminho da lista raw de endpoints até a entrega, em três etapas:

- **Etapa 0** — inventário de endpoints (multi-fonte reconciliada, provenance + confidence)
- **Etapa 1** — modelo da API: grafo de dependências (ODG em YAML, fonte única; arestas `consumes`/`produces`/`writes` com `confidence`/`evidence`/`validated`; pipeline 4 passadas; Markdown por domínio é render, nunca editado à mão — ADR 0004) + **metadados enriquecidos por campo e por endpoint** (slots, constraints IDL, erros, risco, defaults inferíveis, proveniência obrigatória — spec v3)
- **Etapa 2** — orquestração de tarefas de negócio sobre o grafo; export Arazzo

## Como aperfeiçoar um núcleo (ciclo reproduzível)

Toda melhoria de núcleo segue o mesmo ciclo — nenhuma etapa pode ser pulada:

1. **Pesquisar** — swarm de frentes independentes (mercado, academia, engenharia reversa do caso). Achados viram fonte citada, nunca "eu acho".
2. **Acoplar na spec** — cada achado vira instrução normativa na spec do núcleo (`metodologia/nucleo-1/`): **o que** capturar, **como**, e **quando** (em que passada/fase). Pesquisa que não vira instrução na spec está perdida.
3. **Versionar a spec** — bump de versão no cabeçalho (v1→v2→v3...) com nota do que entrou.
4. **Bancada antes de executar** — `tests/bench/AAAA-MM-DD-<cenario>/cenario.md` commitado **antes** de rodar: baseline (o que a versão anterior produz), candidato (**agente isolado executando só a spec nova** + fonte raw — nunca artefato artesanal, é o processo que se testa), questionário fixo, critérios de veredito, pre-mortem.
5. **Executar isolado** — o agente executor recebe **a skill executável do núcleo** (`skills/`) + fonte raw, sem respostas no prompt; gabarito derivado da fonte raw por agente **independente**; avaliação blind N≥5, mediana.
6. **Veredito e registro** — `resultados.md` com MELHOROU/PIOROU/IGUAL/INCONCLUSIVO citando os critérios. Reprovado → postmortem; descoberta → TIL; estrutural → ADR. Spec só se consolida depois de validada na bancada.

## Skill executável

- **`skills/modelar-api-agent-first/`** — a forma executável do Núcleo 1: briefing versionado que o agente executor recebe. A spec em `metodologia/nucleo-1/` é a referência normativa; a skill é o roteiro operacional. Mudança de metodologia = mudança nos dois (spec manda, skill reflete). Toda versão da skill é validada em bancada antes de consolidar.

## Regras deste projeto

- **Markdown de domínio é artefato gerado.** Editar à mão é proibido; edita-se o `odg.yaml` e re-renderiza.
- **Lacuna se registra, não se inventa.** Doc não diz → vira checkbox de lacuna, nunca suposição.
- **Critério de teste antes de execução** (scenario-testbench): `cenario.md` commitado antes de rodar.
- **Casos em `casos/` são evidência** — nunca reescrever relatórios datados; correção factual vira nota nova ou doc novo.
- Commits em Conventional Commits; releases via release-please (quando houver executável).

## Início de sessão

Ler `memory-bank/activeContext.md` antes de trabalhar. Decisões em `docs/adr/`, aprendizados em `docs/til/`, auditorias em `metodologia/auditorias/`.
