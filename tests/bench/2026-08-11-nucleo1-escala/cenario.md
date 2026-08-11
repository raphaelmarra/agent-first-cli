# Cenário: pipeline Núcleo 1 em escala (Tiny v2 como bancada)

**Classificação:** hipótese (pipeline novo vs. processo artesanal atual) + componente determinístico (scripts de matching).
**Hipótese:** o pipeline Etapa 0 → ODG 4 passadas → render YAML→Markdown produz, para os ~92 endpoints do Tiny v2, um grafo e documentos de domínio **equivalentes ou superiores** ao caso artesanal (`casos/tiny/pedido.incluir.odg.md`), com custo de LLM marginal (<10% dos pares de endpoints).

## Baseline

- `casos/tiny/pedido.incluir.odg.md` — análise artesanal de referência (8 arestas consumidas, 2 produzidas, 3 achados semânticos).
- Ground truth de inventário: os 92 endpoints catalogados pelo [olist-mcp](https://github.com/mauriciogior/olist-mcp) (a confirmar na execução).

## Critérios de passou/reprovou (definidos antes da execução)

### Etapa 0 — inventário
- [ ] **Completude:** inventário cobre ≥95% dos 92 endpoints do olist-mcp; toda divergência classificada (zombie/shadow/doc-desatualizada).
- [ ] **Estrutura mínima:** 100% dos endpoints com método, path, params obrigatórios e tipo de response; validação passa no lint.
- [ ] **Provenance:** todo endpoint com `x-source` (doc/community/traffic) e `x-confidence`.

### ODG (4 passadas)
- [ ] **Reprodução do artesanal:** o pipeline encontra ≥7 das 8 arestas estáticas do `pedido.incluir` (as de matching `id_*`); as 3 de prosa (notas de rodapé) podem exigir a passada LLM — registrar em qual passada cada uma caiu.
- [ ] **Escrita fantasma:** aresta `pedido.incluir --writes--> contato` presente no grafo com `evidence` apontando a nota 6 — não pode existir só em prosa.
- [ ] **Integridade referencial:** 0 arestas apontando para nó inexistente (linter).
- [ ] **Custo:** passadas 1–3 sem LLM; passada 4 (LLM) toca <5% dos ~4.000 pares de endpoints. Medir tokens reais gastos.
- [ ] **Sem alucinação de aresta:** toda aresta com `confidence < 1` tem `validated: false` e entrada em lacunas.

### Render YAML→Markdown
- [ ] Doc por domínio gerado (não escrito à mão), 2–10K tokens, com `Instructions` e arestas inline — comparar cegamente com o formato canônico do Núcleo 1.
- [ ] Idempotência: rodar o render 2× produz arquivos idênticos (diff vazio).

## Gate de estresse (depois de passar)

- Rodar o pipeline num endpoint **de fora** do universo conhecido (ex.: `natureza.operacao` ou endpoint descoberto por fuzzing) e auditar se as arestas inventadas fazem sentido — falso-positivo aqui invalida o critério de completude.
- Renomear um `id` de endpoint no YAML e confirmar que o linter falha (prova de que integridade referencial funciona de verdade).
- Segundo caso de API diferente (Tiny v3 com spec pronta) para expor vieses do scraping HTML.

## Execuções

- Scripts determinísticos (inventário, passadas 1–3, lint, render): 1 execução basta.
- Passada 4 (LLM): ≥3 execuções no mesmo input; arestas devem ser estáveis (mediana); divergências vão para lacunas, nunca para o grafo direto.

## Vereditos possíveis

MELHOROU (pipeline ≥ artesanal com custo controlado) / PIOROU / IGUAL / INCONCLUSIVO (divergências que nem auditoria humana resolve → vira lacuna de pesquisa).

## Registro

Resultados em `tests/bench/2026-08-11-nucleo1-escala/resultados.md`. Hipótese reprovada → postmortem; descoberta → til.
