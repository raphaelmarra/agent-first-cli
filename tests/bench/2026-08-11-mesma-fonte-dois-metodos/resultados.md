# Resultados — bench 2026-08-11-mesma-fonte-dois-metodos

**Executado em:** 2026-08-11, conforme `cenario.md` (commitado antes). Rodada única por braço (exploração rápida — veredito provisório por desenho).

## Medição

| Braço | Artefato | Score (A) |
|---|---|---|
| Sem skill (RED) | `baseline-sem-skill.md` (agente com instrução genérica, só fonte raw) | **9,5/10** |
| Com skill (GREEN) | `casos/tiny/pedido.incluir.enriquecido.md` (skill v3.1, mesma fonte, auditado) | **10/10** |

Único ponto de diferença: P10 — o braço sem skill não capturou o endpoint de pesquisa de produtos na navegação da fonte (o braço com skill o registrou como aresta inferida). Todo o resto: empate. Δ = **+0,5** (< +2 commitado). C (alucinação): 0 nos dois braços (checagem leve nas afirmações-chave; candidato já auditado 98,4%).

## Veredito

**INCONCLUSIVO** (pelos critérios commitados) — e o mais informativo possível:

**Num único endpoint, com um LLM forte, a skill NÃO muda a qualidade do artefato.** O agente sem skill, recebendo só a fonte, produziu documentação operacionalmente equivalente (9,5/10) — incluindo decisões espontâneas boas (marcar lacunas, listar inconsistências da fonte, recomendar chave de idempotência). LLMs frontier já "sabem" documentar um endpoint quando olham para um só.

## O que a bancada NÃO mediu (e onde a skill provavelmente ganha)

O questionário mede **qualidade por endpoint**. O que diferencia a metodologia e ficou fora da régua:

1. **Auditabilidade:** o candidato tem proveniência + âncora textual por afirmação, confidence por aresta e lacunas verificadas 18/18 legítimas pelo auditor. O baseline sem skill tem lacunas honestas, mas sem proveniência formal — auditar 300 endpoints assim é inviável.
2. **Consistência em escala:** um agente olhando 1 endpoint capricha; olhando 300, degrada. A skill existe para o caso em que a atenção é escassa — e esta bancada, por desenho, não mede isso.
3. **Estrutura máquina-legível:** o candidato segue o schema ODG (arestas, tipos, proveniência) — é insumo do grafo e do Núcleo 2. O baseline é prosa boa, mas não alimenta pipeline.
4. **Repetibilidade por agentes mais fracos:** o teste usou o mesmo modelo forte nos dois braços. A skill pode ser equalizadora para modelos menores — hipótese não testada.

## Consequência para o projeto

A hipótese "a skill melhora o artefato single-endpoint" está **reprovada no caso feliz**. O valor do Núcleo 1 precisa ser demonstrado onde ele existe de fato: **escala (N endpoints, consistência, degradação)** e **consumo pelo Núcleo 2** (o workflow precisa de slots/defaults/risco estruturados, não de prosa). Próxima bancada natural: 5–10 endpoints do mesmo domínio, medindo consistência entre artefatos e custo marginal — não mais qualidade single-endpoint.

## Dados brutos

Respostas dos 2 avaliadores blind (agent-34 sem skill, agent-35 com skill): log da sessão, swarm de 2026-08-11 ~17h. Baseline produzido por agent-33 (relatório de 3 linhas anexado ao log). Fonte e gabarito: `../2026-08-11-enriquecimento-piloto/`.
