# Postmortem 0001: a skill não melhora o artefato single-endpoint (e nós testamos a coisa errada duas vezes)

**Data:** 2026-08-11
**Projeto:** CLI AGENT-FIRST

## O que esperávamos

Que um agente executando a skill `modelar-api-agent-first` produzisse um artefato de endpoint **operacionalmente superior** ao de um agente sem a metodologia — ganho grande o bastante para justificar a existência do Núcleo 1 como processo formal.

## O que aconteceu

Duas bancadas no mesmo dia:

1. `2026-08-11-enriquecimento-piloto` — candidato (com skill) 10/10 vs. baseline artesanal 7,5/10, mas **veredito INCONCLUSIVO**: o baseline nascera de uma versão antiga da documentação, que perdeu conteúdo na migração da página. O confundidor de fonte invalidou a comparação.
2. `2026-08-11-mesma-fonte-dois-metodos` — desenho corrigido (mesma fonte congelada nos dois braços): **com skill 10/10 vs. sem skill 9,5/10**. Δ = +0,5, abaixo do threshold. O agente sem skill, recebendo só a fonte, produziu documentação quase perfeita — inclusive com boas práticas espontâneas (lacunas explícitas, inconsistências da fonte marcadas, chave de idempotência recomendada).

## Por quê

1. **Testamos a hipótese no caso em que ela é mais fraca.** LLMs frontier já sabem documentar bem **um** endpoint quando olham para ele com atenção total. A metodologia não foi desenhada para esse caso — foi desenhada para quando a atenção é escassa (300+ endpoints), para agentes mais fracos, e para produzir estrutura máquina-legível que alimenta pipeline. Nenhum desses três valores era medido pelo nosso questionário.
2. **A régua media o produto, não o processo.** O que a skill garante — proveniência por afirmação, confidence por aresta, lacunas verificadas legítimas por auditor independente, schema ODG consumível pelo Núcleo 2 — não vale ponto num questionário de 10 perguntas.
3. **Calibração às cegas.** O threshold (+30 p.p., depois +2 pontos) foi escrito antes de medirmos o teto real do baseline sem método (9,5/10). Com teto em 10, não existe +30 p.p. para ganhar.

## O que foi bem

- O **ciclo de aperfeiçoamento funcionou**: cada bancada corrigiu o desenho da anterior (confundidor de fonte identificado → bancada mesma-fonte em horas). O INCONCLUSIVO da primeira gerou a pergunta certa, não frustração.
- A disciplina de lacunas provou-se nos dois braços e nos dois dias: zero alucinação pós-auditoria, 18/18 lacunas legítimas.
- Fonte congelada + gabarito independente + avaliação blind se mostraram aparato sólido e rápido de operar.

## O que muda daqui pra frente

1. **Não testar mais qualidade single-endpoint** — está respondido: no caso feliz, método ≈ sem método.
2. **A próxima bancada mede onde a skill deveria ganhar:** escala (5–10 endpoints do mesmo domínio — consistência entre artefatos, custo marginal, degradação) e/ou consumo pelo Núcleo 2 (o workflow precisa de slots/defaults/risco estruturados, não de prosa).
3. **Thresholds passam a ser calibrados depois de medir o baseline**, nunca antes (TIL `2026-08-11-fonte-congelada-bancada`).
4. **Métricas de processo entram na régua:** % de afirmações auditáveis (com âncora localizável), % de lacunas legítimas, conformidade com o schema — não só score de questionário.

## Nota

Este postmortem não invalida o Núcleo 1 — invalida **uma hipótese sobre onde o valor dele está**. O investimento seguinte deve provar (ou reprovar) o valor em escala e em consumo downstream.
