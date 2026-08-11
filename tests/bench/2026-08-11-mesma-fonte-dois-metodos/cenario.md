# Cenário: mesma fonte, dois métodos — com skill vs. sem skill

**Classificação:** hipótese + comportamento de IA (rodada única por braço nesta iteração — exploração rápida; rodadas N≥5 ficam para a bancada definitiva se o sinal se confirmar).
**Hipótese:** sobre a **mesma fonte congelada**, um agente executando a skill `modelar-api-agent-first` (v3.2) produz artefato operacionalmente superior a um agente **sem a skill** (instrução genérica), contra o mesmo gabarito.

## Por que esta bancada existe

A bancada anterior (`2026-08-11-enriquecimento-piloto`) ficou INCONCLUSIVA por confundidor: o baseline (artesanal) nasceu da doc **antiga** do Tiny e o candidato da **nova**. Aqui os dois braços usam **exatamente a mesma fonte congelada** — o método é a única variável. A doc antiga (15 notas) está 404 e o Wayback rate-limited; em vez de bloquear, invertemos o desenho: o braço "com skill" já existe (`casos/tiny/pedido.incluir.enriquecido.md`, auditado, mesma fonte) — falta só o braço "sem skill".

## Braços

- **Baseline (RED):** agente isolado recebe **só a fonte raw** + instrução genérica ("documente este endpoint para um agente de IA operá-lo") — sem skill, sem spec, sem checklist. Artefato: `baseline-sem-skill.md` neste diretório.
- **Candidato (GREEN):** `casos/tiny/pedido.incluir.enriquecido.md` — produzido com a skill v3.1 sobre a mesma fonte, já auditado (98,4% de fidelidade, correções aplicadas). Será re-executado com v3.2? **Não nesta rodada** — a diferença v3.1→v3.2 é de instruções de processo; registrar como limitação.

## Medição

- **Fonte congelada:** `../2026-08-11-enriquecimento-piloto/baseline/fonte-raw.html` (commitada).
- **Gabarito:** `../2026-08-11-enriquecimento-piloto/execucao/gabarito.md` (mesma fonte — reutilizado).
- **Avaliador blind:** 1 por braço, mesmo questionário de 10 perguntas do cenário anterior; não vê fonte, gabarito, nem o outro artefato.
- **Métrica A:** score /10 por braço (certo=1, parcial=0,5; "FONTE NÃO RESPONDE" no gabarito → ponto para quem reporta lacuna). **Métrica C:** afirmações sem suporte no baseline-sem-skill (auditoria adversarial leve: checar só as afirmações-chave das respostas às 10 perguntas).

## Critérios de veredito (commitados antes da execução)

- **MELHOROU:** A_com − A_sem ≥ +2 pontos **e** C = 0 no candidato (já auditado) — com a ressalva de rodada única (sem variância; veredito provisório por desenho).
- **PIOROU:** A_com < A_sem.
- **INCONCLUSIVO:** diferença < +2.

## Registro

`resultados.md` neste diretório.
