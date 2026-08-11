# CLI AGENT-FIRST — AGENTS.md

## O que é este projeto

Framework executável por agentes que levanta qualquer API raw e produz CLIs agent-first. O produto é o **meta-framework** (metodologia + skill + manual), não os CLIs — ADR 0001. Processo **indutivo**: casos reais primeiro, framework destilado depois — ADR 0002.

## Arquitetura do Núcleo 1

O **Núcleo 1** cobre o caminho da lista raw de endpoints até a entrega, em três etapas:

- **Etapa 0** — inventário de endpoints (multi-fonte reconciliada, provenance + confidence)
- **Etapa 1** — grafo de dependências (ODG em YAML, fonte única; arestas `consumes`/`produces`/`writes` com `confidence`/`evidence`/`validated`; pipeline 4 passadas; Markdown por domínio é render, nunca editado à mão) — ADR 0004
- **Etapa 2** — orquestração de tarefas de negócio sobre o grafo; export Arazzo

## Regras deste projeto

- **Markdown de domínio é artefato gerado.** Editar à mão é proibido; edita-se o `odg.yaml` e re-renderiza.
- **Lacuna se registra, não se inventa.** Doc não diz → vira checkbox de lacuna, nunca suposição.
- **Critério de teste antes de execução** (scenario-testbench): `cenario.md` commitado antes de rodar.
- **Casos em `casos/` são evidência** — nunca reescrever relatórios datados; correção factual vira nota nova ou doc novo.
- Commits em Conventional Commits; releases via release-please (quando houver executável).

## Início de sessão

Ler `memory-bank/activeContext.md` antes de trabalhar. Decisões em `docs/adr/`, aprendizados em `docs/til/`, auditorias em `metodologia/auditorias/`.
