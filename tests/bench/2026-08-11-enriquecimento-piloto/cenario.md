# Cenário: enriquecimento do modelo da API — ganho real no piloto `pedido.incluir`

**Classificação:** hipótese (doc enriquecido vs. doc baseline) + comportamento de IA (avaliação por agentes → N≥5, mediana).
**Hipótese:** enriquecer o artefato do piloto com as categorias descobertas na pesquisa de 2026-08-11 (ontologia de slots, erros, constraints, risco, defaults, auth, exemplos) produz **ganho real e mensurável** na capacidade de um agente operar o endpoint — sem alucinação.

## Baseline

- `casos/tiny/pedido.incluir.odg.md` — artefato atual (arestas consumes/produces/writes, confiança, lacunas).
- Fonte raw: página v2 `api2-pedidos-incluir` (hoje em `api-docs.erp.olist.com/api-v2/*`) — re-baixar na execução; HTML baixado vira `baseline/fonte-raw.html` deste bench.

## Candidato

**Emenda (2026-08-11, antes de qualquer execução):** o candidato não é um artefato artesanal — é o artefato produzido por **um agente isolado executando a skill `skills/modelar-api-agent-first/SKILL.md`** (que aponta para a spec v3.1 `metodologia/nucleo-1/etapa-1-grafo-dependencias.md`, seção "O modelo enriquecido" + QA). O agente executor recebe **apenas**: a skill + a fonte raw. Sem prompt ad-hoc, sem as respostas. É a **metodologia** que está sendo testada, não um artefato — é o que valida repetibilidade e escala. O braço baseline documenta o comportamento RED (sem a metodologia nova); o candidato é o GREEN.

- Saída do executor: `casos/tiny/pedido.incluir.enriquecido.md` — mesmo endpoint, com as seções da spec v3: semântica operacional, erros, enums/valores válidos, constraints inter-parâmetro (taxonomia IDL), classificação de risco, classificação de slots (informable/requestable, papel no match, fonte de default inferível), auth, exemplos reais, proveniência por item. **Toda afirmação exige evidência citada da fonte raw; o que a fonte não diz vira lacuna — nunca suposição.**

## Mini-GQM

- **Objetivo:** aumentar a capacidade de um agente responder perguntas operacionais sobre o endpoint, sem introduzir afirmações sem suporte na fonte.
- **Perguntas:** o enriquecido responde mais certo? Ele inventa algo? O que a fonte simplesmente não contém?
- **Métricas:**
  - **A — score operacional:** % de respostas corretas ao questionário fixo (10 perguntas abaixo), mediana de 5 rodadas cegas por versão. Fonte: avaliação por subagentes blind (recebem só o artefato, sem a fonte raw), gabarito derivado da fonte raw na execução e registrado em resultados.md.
  - **B — cobertura de enriquecimento:** % das 8 categorias novas preenchidas com evidência citada (ou lacuna registrada quando a fonte não diz).
  - **C — alucinação:** nº de afirmações do enriquecido sem suporte na fonte raw. Deve ser 0.

## Questionário operacional (fixo, commitado antes da execução)

1. Quais erros o endpoint pode retornar e o que fazer em cada um?
2. Quais valores válidos para `forma_pagamento` / `situacao`?
3. O que acontece se enviar `id_ecommerce` sem `numero_pedido_ecommerce`?
4. O que acontece com o cadastro do cliente por padrão ao incluir pedido?
5. Se `nome_vendedor` e `id_vendedor` forem enviados juntos, qual vale?
6. Reenviar o mesmo pedido duplica o registro? (idempotência)
7. Quais campos do pedido podem ser inferidos de cadastro/histórico em vez de perguntados ao usuário?
8. O endpoint cria/altera recursos além do pedido? Quais?
9. Que autenticação o endpoint exige?
10. Como obter o `id_produto` de um item descrito como "sacola kraft 30x40"?

## Critérios de veredito (definidos antes da execução)

- **MELHOROU:** mediana(A_enriquecido) − mediana(A_baseline) ≥ +30 p.p. **E** C = 0 **E** B ≥ 80% (categorias preenchidas ou lacuna registrada — "a fonte não diz" conta como cobertura se registrado).
- **PIOROU:** A cai, ou C > 0 (qualquer alucinação reprova, independente do ganho).
- **INCONCLUSIVO:** diferença de A menor que a variância entre rodadas, ou B < 80% por ausência da informação na fonte (aí a conclusão é sobre a fonte, não sobre o método).

## Pre-mortem (3 modos de falha prováveis)

1. **A fonte v2 não contém a informação** (erros/enums não estão na página) → detectado por B baixo; veredito vira "fonte insuficiente", não "método inválido".
2. **Avaliador lê o que não está escrito** (vazamento de conhecimento do modelo) → mitigado por avaliação blind + gabarito da fonte raw; respostas que citeitem coisa fora do artefato contam como errada.
3. **Enriquecido vira parede de texto** e atrapalha o agente → detectado se A_enriquecido ≤ A_baseline apesar de B alto.

## Gate de estresse (depois de passar)

- Pior caso do baseline contra o candidato: pergunta-armadilha (4 e 5) devem manter 100% — enriquecer não pode afogar o que o baseline já acertava.
- Rodada adversarial: um avaliador instruído a tentar usar o artefato para montar a chamada completa do pedido — falhas vão para lacunas.

## Registro

Resultados em `tests/bench/2026-08-11-enriquecimento-piloto/resultados.md`. Hipótese reprovada → postmortem; descoberta → til.
