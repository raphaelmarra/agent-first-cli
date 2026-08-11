# Roteiro de execução — bench 2026-08-11-enriquecimento-piloto

Critérios: `../cenario.md` (commitado). Fonte raw: `../baseline/fonte-raw.html` (commitada).
Ordem obrigatória — nenhuma etapa pula a anterior.

## Passo 0 — Baseline já existe

`casos/tiny/pedido.incluir.odg.md` é o artefato baseline (braço RED: o que o núcleo produz sem a metodologia nova). Nada a executar.

## Passo 1 — Executor isolado (GREEN)

Lançar subagente (coder, foreground) com `prompt-executor.md`.
Saída esperada: `casos/tiny/pedido.incluir.enriquecido.md`.
Guardar: relatório do executor (seções preenchidas/lacuna, dificuldades com a skill) → anexar em `resultados.md`.

## Passo 2 — Auditoria adversarial

Lançar subagente (explore, foreground) com `prompt-auditor.md` — segundo agente, sem o raciocínio do executor.
Saída: lista de afirmações sem evidência localizável → executor (ou eu) remove e converte em lacuna. Registrar quantas caíram.

## Passo 3 — Gabarito independente

Lançar subagente (explore, foreground) com `prompt-gabarito.md`.
Saída: gabarito das 10 perguntas → `gabarito.md` neste diretório.

## Passo 4 — Avaliação blind

10 subagentes (swarm): 5 recebem só o baseline, 5 só o enriquecido — template `prompt-avaliador-blind.md` com o caminho do artefato preenchido. Avaliador não vê a fonte raw nem o gabarito.
Saída: 10 arquivos de respostas em `avaliacoes/`.

## Passo 5 — Pontuação e veredito

Eu (agente principal) pontuo cada resposta contra o gabarito (certo/parcial/errado por pergunta; "FONTE NÃO RESPONDE" no gabarito → ponto para quem disser que não consta). Métricas A (score), B (cobertura), C (alucinação — contada no passo 2). Escrever `../resultados.md` com tabela, veredito citando os critérios do cenario, dados brutos anexados.

## Regras

- Avaliadores nunca veem: fonte raw, gabarito, o outro artefato, o cenario.
- Quem pontua não escreveu o enriquecido nem o gabarito com intenção de favorecer — divergência de interpretação vira nota em resultados.md.
- Qualquer desvio deste roteiro é registrado em resultados.md.
