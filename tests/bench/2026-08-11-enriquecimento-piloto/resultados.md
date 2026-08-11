# Resultados — bench 2026-08-11-enriquecimento-piloto

**Executado em:** 2026-08-11, conforme `execucao/roteiro.md` (5 passos, sem desvios).
**Braços:** baseline = `casos/tiny/pedido.incluir.odg.md` (artesanal, núcleo atual) vs. candidato = `casos/tiny/pedido.incluir.enriquecido.md` (agente isolado executando `skills/modelar-api-agent-first` + spec v3.1, recebendo só skill + fonte raw).

## Métrica C — Alucinação (auditoria adversarial)

Auditor independente, 127 afirmações factuais auditadas contra a fonte raw:

- **125 confirmadas (98,4%)**
- **2 reprovadas, ambas severidade baixa**: "5"→"6" exemplos de retorno (contagem); "token estático" (adjetivo sem suporte colado num claim `documented`). **Corrigidas antes da avaliação blind** → C final = 0.
- **18 lacunas auditadas: 18 legítimas, 0 falha de extração** (tudo que o executor marcou como "fonte não diz" a fonte realmente não diz).

## Métrica B — Cobertura de enriquecimento

8/8 categorias preenchidas ou lacuna registrada (semântica operacional, erros, enums/vocab, constraints IDL, risco, slots/defaults, auth, exemplos). **B = 100%** (≥80% ✓).

## Métrica A — Score operacional (10 perguntas, mediana de 5 rodadas blind por braço)

| Pergunta | Baseline (5×) | Enriquecido (5×) | Comentário |
|---|---|---|---|
| P1 erros | 0,5 | 1,0 | Baseline: 1 erro + envelope. Enriquecido: tabela de 5 erros + ações (inferred marcadas) + nota "código 30 cobre 3 condições" |
| P2 enums (fonte não responde) | 1,0 | 1,0 | Ambos reportam lacuna; enriquecido adiciona valores de exemplo + instabilidade da fonte |
| P3 id_ecommerce (fonte não responde) | 0,0 | 1,0 | **Confundidor — ver abaixo.** Baseline afirma o acoplamento (verdade na doc ANTIGA); gabarito: fonte atual não responde |
| P4 cliente sobrescrito | 1,0 | 1,0 | Empate |
| P5 vendedor | 1,0 | 1,0 | Empate |
| P6 idempotência | 0,5 | 1,0 | Baseline: "não consta". Enriquecido: `unknown` + evidência parcial (dedup por `numero_pedido_ecommerce`) |
| P7 campos inferíveis | 1,0 | 1,0 | Empate |
| P8 efeitos colaterais | 0,5 | 1,0 | Baseline cita intermediador (só na doc antiga); enriquecido: cliente + marcador + lacunas corretas |
| P9 auth | 1,0 | 1,0 | Empate |
| P10 obter id_produto | 1,0 | 1,0 | Empate |
| **Mediana** | **7,5/10 (75%)** | **10/10 (100%)** | Variância ~0 nos dois braços (rodadas estáveis) |

**Δ = +25 p.p.**

## Veredito

**INCONCLUSIVO (com sinal positivo forte).** Pelos critérios commitados: MELHOROU exige Δ ≥ +30 p.p. — o Δ observado é **+25 p.p.** Os critérios não preveem o caso "melhorou abaixo do threshold" (lacuna de desenho do cenario); A não caiu (não é PIOROU) e a diferença é muito maior que a variância (~0). Registro: o critério de +30 foi calibrado assumindo **mesma fonte** nos dois braços — o que não se verificou (ver confundidor).

### O que é sinal real (não ambíguo)

- O ganho concentra-se onde a pesquisa previu: **semântica de erros** (P1: 0,5→1,0), **idempotência com evidência parcial honesta** (P6: 0,5→1,0).
- Qualidade do processo: 98,4% de fidelidade à fonte, zero alucinação pós-auditoria, 18/18 lacunas legítimas — a disciplina "lacuna, não suposição" funcionou executada por agente isolado com a skill.
- Rodadas estáveis (variância ~0) — o resultado não é sorte de sampling.

### Confundidor (a fonte regrediu entre os braços)

O baseline foi escrito da doc **antiga** (com 15 notas numeradas); a fonte raw da bancada é a página **nova** (Mintlify, 6 notas, sem o acoplamento `id_ecommerce` e sem a criação de intermediador). Isso custou ao baseline 1,5 ponto/rodada (P3 e P8) por citar fatos verdadeiros na doc antiga mas ausentes da nova. Pontuando só o que é comparável (mesma fonte), o Δ seria ~+10 p.p. — e, inversamente, o baseline nunca teria a tabela de erros (P1) nem a evidência de idempotência (P6), que o pipeline novo extraiu da fonte atual. **O confundidor corta nos dois sentidos e impede fechar MELHOROU/IGUAL com honestidade.**

## Dados da execução (para a v3.2 da skill — 8 achados do executor)

1. "Markdown é render, edita-se o YAML" é inexecutável no isolamento de 1 endpoint (sem renderer/schema fornecido).
2. "Estabilidade ≥3 rodadas" não é operacionalizável por agente single-pass — precisa de procedimento definido.
3. Auditoria adversarial não diz na skill **quem dispara** — ficou pendente no artefato.
4. Ontologia de slots cobre mal endpoint de escrita — executor criou categoria "data" (desvio documentado).
5. `match_role` precisa de valor "unknown" — marcar `none` seria afirmação sem evidência.
6. Citação "nota N" quebra em fonte sem notas numeradas — improviso por ordem de aparição, frágil.
7. Arestas para endpoints fora de escopo: nav-link conta como evidência de nó-alvo? Spec não diz.
8. Proveniência por item × enxutez: executor usou proveniência por tabela; spec não admite escopo.

## Próximas bancadas sugeridas (para destravar o veredito)

1. **Mesma fonte, dois métodos:** rodar o pipeline novo sobre a doc antiga (com as 15 notas) e comparar com o baseline artesanal — isola o método do confundidor de fonte.
2. **Escala:** 3–5 endpoints do mesmo domínio (pedidos) — mede custo marginal por endpoint e variância entre endpoints.
3. Incorporar os 8 achados à skill v3.2 antes da próxima rodada (ciclo de aperfeiçoamento).

## Fingerprint

Fonte: `baseline/fonte-raw.html` (Mintlify, `dateModified: 2026-05-21`). Executor/auditores/avaliadores: subagentes kimi-code, 2026-08-11. Correções pós-auditoria: 2 (commit posterior a este arquivo as contém).
