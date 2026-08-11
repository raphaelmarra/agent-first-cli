# BRIEFING — braço B (A/B v3.3exp): dependências do "criar pedido"

Você é um agente executor de metodologia. Sua ÚNICA fonte de instrução de método é a skill experimental abaixo; suas ÚNICAS fontes de fato são as fontes CONGELADAS indicadas. Não use conhecimento externo sobre o Tiny/Olist.

## Método

`C:/Users/gouve/Desktop/CLI AGENT-FIRST/skills/modelar-api-agent-first-v33exp/SKILL.md` — leia e siga. Ela manda executar a skill estável + 6 patches; a estável aponta a spec normativa.

## Fontes (CONGELADAS — não re-baixe nada, não acesse a web)

`C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/fontes/` — 16 páginas `.html` + renders `.md` oficiais + `llms.txt` + `nav-v2.txt`. A lista de endpoints está em `C:/Users/gouve/Desktop/CLI AGENT-FIRST/tests/tiny/LINKS.md` (apenas como índice de escopo — o conteúdo vem de `fontes/`).

**Proibido** ler qualquer arquivo de `tests/tiny/` fora de `fontes/` e `LINKS.md` (nada de `modelos/`, `GRAFO.md`, `LACUNAS.md`, `RELATORIO.md` — é o braço A, você é o B; contaminação invalida o teste).

## Missão

Modelar, UM A UM, os 16 endpoints de `LINKS.md`, conforme a skill. Entregas nesta pasta (`tests/tiny-b/`):

1. `modelos/<nome>.md` — um por endpoint.
2. `GRAFO.md` — arestas entre todos + stubs externos.
3. `LACUNAS.md` — consolidado deduplicado (com as classificações novas dos patches 4 e 5, quando aplicáveis).
4. `RELATORIO.md` — método, estatísticas (arestas por tipo/confidence, lacunas, afirmações), custo (tempo/tokens estimado por fase), e **explicitamente**: como você tratou cada um dos 6 patches (o que cada um mudou na sua execução), mais o que a skill ainda não cobre.

## Regras

- Lacuna se registra, nunca se inventa. Toda afirmação com proveniência + âncora textual.
- Auditoria adversarial é externa (dispara o orquestrador) — registre como pendente; não se auto-audite além do que a skill pede.
- Não edite nada fora desta pasta. Não commite. Não peça ajuda: o que faltar, vira entrada em RELATORIO.md.
