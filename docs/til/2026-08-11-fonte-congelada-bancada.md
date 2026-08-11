# TIL: doc viva muda entre baseline e candidato — congele a fonte ou o veredito morre

**Data:** 2026-08-11
**Projeto:** CLI AGENT-FIRST
**Público:** sim

Na primeira bancada do ciclo de aperfeiçoamento, o veredito ficou INCONCLUSIVO por um confundidor que não estava no pre-mortem: **a documentação da API mudou entre a escrita do baseline e a execução do candidato**. O piloto artesanal citava 15 notas numeradas da página antiga do Tiny; a página nova (Mintlify) tem só 6, sem numeração — o baseline perdeu pontos por citar fatos verdadeiros numa fonte que não existe mais.

Lições:

1. **Baseline e candidato têm que nascer da MESMA fonte congelada.** Congelar o HTML da fonte no diretório da bancada (fizemos isso para o candidato, mas o baseline era anterior ao congelamento). Em bancada de método, a fonte é parte do aparato — commitar junto.
2. **Threshold de veredito calibrado sem baseline medido é chute.** O +30 p.p. foi escrito antes de sabermos o score do baseline (75%). Calibrar thresholds depois de medir o baseline, ou usar critérios relativos ("Δ > variância + significância prática definida").
3. **Um agente isolado executando só uma skill bem escrita produz trabalho auditável**: 98,4% de fidelidade à fonte, 18/18 lacunas legítimas — a regra "lacuna, não suposição" sobreviveu fora da mão do autor. A skill como briefing versionado funciona.
4. **Docs de API regridem.** A migração pro Mintlify *removeu* conteúdo (notas de rodapé com regras de negócio). Inventário congelado + revisão periódica não é luxo: a fonte se move nos dois sentidos.

**Fonte:** `tests/bench/2026-08-11-enriquecimento-piloto/resultados.md` (seção "Confundidor").
