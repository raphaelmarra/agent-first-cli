# TIL 2026-08-11: grafo de dependências em prosa não escala — separar artefato máquina do artefato agente

**Projeto:** CLI AGENT-FIRST
**Tags:** odg, escalabilidade, formato, auditoria, núcleo-1

## O aprendizado

Analisar UM endpoint com capricho prova que a metodologia funciona no conteúdo — e esconde que ela falha na forma. A auditoria da primeira aplicação do Núcleo 1 (`pedido.incluir`) mostrou que prosa/tabelas markdown não escalam para 300+ endpoints: ~1.000–2.000 arestas espalhadas em dezenas de arquivos não respondem "quem consome `produto.id`?", não têm integridade referencial, e cada análise vira um dialeto sem template/linter.

A correção conceitual: **o grafo (ODG) e o documento de consumo são artefatos diferentes com granularidades diferentes** — grafo por-endpoint em YAML máquina-legível (fonte única da verdade, com arestas tipadas `consumes`/`produces`/`writes`, `confidence`, `evidence`), markdowns por-domínio **renderizados** a partir dele. O estudo que embasou a escolha de Markdown (acurácia idêntica entre formatos) remove o argumento contra: YAML para a máquina, Markdown para o agente.

Outros dois buracos que a auditoria expôs: (1) falta o **Passo 0 — inventário exaustivo de endpoints**, sem o qual o matching produtor–consumidor não tem contra o quê matchear; (2) arestas de **escrita fantasma** (`pedido.incluir --writes--> contato`) — o achado mais valioso do piloto — não tinham lugar normativo no formato, só prosa.

## Exemplo / evidência

Auditoria completa: `metodologia/auditorias/2026-08-11-nucleo1-escala.md` (subagente auditor, 8 recomendações).
Sintoma concreto de link rot já no piloto: `pedido.criar.md` diz `contatos.pesquisa`, `pedido.incluir.odg.md` diz `contato.pesquisa` — mesma API, dois dialetos, dois arquivos.

## Fonte

Auditoria do Núcleo 1 (subagente, 2026-08-11) sobre `metodologia/nucleos/01-ingestao-documentacao.md` + `casos/tiny/pedido.incluir.odg.md`. Fundamentação: WuppieFuzz (grafo como artefato separado), arXiv 2604.13108 (formato indiferente à acurácia).
