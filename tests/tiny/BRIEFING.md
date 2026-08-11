# BRIEFING — e2e Tiny v2: dependências do "criar pedido"

Você é um agente executor de metodologia. Sua ÚNICA fonte de instrução de método é a skill abaixo; suas ÚNICAS fontes de fato são os links em `LINKS.md` (nesta pasta). Não use conhecimento externo sobre o Tiny/Olist.

## Método

`C:/Users/gouve/Desktop/CLI AGENT-FIRST/skills/modelar-api-agent-first/SKILL.md` — leia e siga (ela aponta a spec normativa).

## Missão

Modelar, UM A UM, os endpoints listados em `LINKS.md` — são as dependências do workflow "criar pedido". Para cada endpoint:

1. Baixe a página da documentação para `fontes/<nome>.html` ANTES de modelar (artefato sem fonte congelada não é auditável — e a doc desta API muda).
2. Modele o endpoint conforme a skill → `modelos/<nome>.md`.
3. Ao final, consolide: `GRAFO.md` (arestas entre todos os endpoints modelados + stubs externos referenciados), `LACUNAS.md` (consolidado, deduplicado) e `RELATORIO.md` (o que você fez, o que faltou, o que a skill não cobriu, estatísticas: afirmações, lacunas, arestas por tipo/confidence).

## Regras

- Lacuna se registra, nunca se inventa. Toda afirmação com proveniência + âncora textual.
- Você é 1 agente só: a auditoria adversarial é externa, registrada como pendente — não se auto-audite além do que a skill pede.
- Não edite nada fora desta pasta. Não commite.
- Não peça ajuda: o que não estiver na skill/spec nem na fonte, vira entrada em RELATORIO.md ("o que faltou").
