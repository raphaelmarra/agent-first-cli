# Cenário: bancada N2 workflow piloto — LLM ~0.8B operando o contrato `pedido.criar@v1` (CLI simulado)

**Classificação:** hipótese (o desenho da interface N2 recupera a 0.8B do piso medido de function calling) + componente (6 experimentos independentes, cada um com veredito próprio).
**Hipóteses (uma por experimento, fundamentação em `metodologia/pesquisas/2026-08-11-nucleo2/pesquisa-J-desenho-bancada.md`):**

- **H1 (formato de erro):** a variante **quíntupla+`retentar_com`** (`codigo/campo/esperado/recebido/sugestao` + correção invocável com aplicabilidade rotulada) produz taxa de correção na 1ª retentativa **≥ +15pp** sobre a variante "só código", sem custo de tokens > +50% por erro.
- **H2 (`retentar_com` literal):** no braço quíntupla+`retentar_com`, a 0.8B aplica a correção sugerida **literalmente** (args corrigidos == `retentar_com.corrigir`) em ≥70% dos casos `machine_applicable`.
- **H3 (budgets):** saída de comando **longa (>500 tokens, não paginada)** derruba o task success em **≥15pp** vs saída curta (≤200 tokens, paginada) nas mesmas tarefas; schema de **~25 campos** derruba a correção de argumentos em ≥15pp vs schema ≤10 campos.
- **H4 (FC vs ReAct):** function-calling nativo supera ReAct em **≥15pp** de task success no modelo ≤1B.
- **H5 (histórico vs resumo de estado):** em tarefas multi-turn longas (≥6 turnos), histórico integral no contexto derruba o task success em **≥15pp** vs resumo de estado servido pelo CLI.
- **H6 (gramática):** grammar decoding (GBNF do contrato) leva parse válido a **≥99%** (vs baseline off) **sem** derrubar a correção semântica dos argumentos (> −5pp).

**Piso de referência (por que os thresholds são de 15pp):** no BFCL V4, Qwen3-0.6B marca 45.76% geral e **1.38% multi-turn**; xLAM-2-1b-fc-r 53.97% geral ([arXiv 2511.22138](https://www.arxiv.org/pdf/2511.22138)). A bancada mede quanto o desenho N2 recupera desse piso; efeitos <15pp não mudam decisão de spec (fundamentação estatística: pesquisa-J §2.1).

## Braços

- **A (baseline sintético — "interface ingênua"):** mesmo CLI simulado, mesmo modelo, mas com a interface nula: erro só-código sem correção, saídas não paginadas, histórico integral no contexto, render ReAct. *Não existe versão anterior do CLI — o baseline é o nulo contra o qual o desenho N2 prova valor* (desenho: pesquisa-J §5).
- **B (candidato — interface N2):** CLI simulado implementando o contrato `pedido.criar@v1` conforme as decisões das Ondas 1–2: envelope de erro completo, saída ≤200–500 tokens paginada, resumo de estado por turno, render function-calling (1 chamada/turno), gramática GBNF ligável, retry decidido pelo CLI (máx 2), gate HITL antes do pivot com prévia consolidada.
- **Modelos:** braço principal **Qwen3-0.6B** (Q4_K_M, Ollama/llama.cpp); segundo braço **xLAM-2-1b-fc-r** (FC nativo, prompt format proprietário). Cada experimento roda nos dois modelos; vereditos são por modelo, nunca agregados entre modelos.

**Plataforma:** CLI **simulado** (backend em arquivo congelado: catálogo clientes/produtos, FSM, erros injetados por tabela, read-after-write contra o estado simulado). Decisão e trade-offs: pesquisa-J §4. **Gate de replicação:** quando o N3 existir, re-rodar as 12 tarefas (braços vencedores) no CLI real contra sandbox Tiny; divergência de veredito → postmortem de fidelidade do simulador.

## Experimentos e critérios de passou/reprovou (commitados antes da execução)

| Exp | Células | Métrica central | Passa (veredito da hipótese) |
|---|---|---|---|
| E0 — sanity/modelo | bfcl-eval subconjunto simple+multiple × 2 modelos × grammar on/off | parse válido; overall vs número público | harness reproduz ordem de grandeza do BFCL público; H6 conforme tabela acima |
| E1 — formato de erro | 4 variantes (só-código / código+prosa / quíntupla / quíntupla+`retentar_com`) × 10 cenários-erro × 3 seeds × 2 modelos | correção na 1ª e 2ª retentativa; tokens/erro | H1/H2 conforme thresholds acima |
| E2 — budgets | saída {curta, longa} × schema {≤10, ~25 campos} × 8 tarefas × 3 seeds × 2 modelos | task success; correção de argumentos | H3 conforme thresholds acima |
| E3 — FC vs ReAct | 2 renders × 12 tarefas × 3 seeds × 2 modelos | task success; parse válido | H4 conforme threshold acima |
| E4 — histórico vs resumo | 2 modos × 12 tarefas (≥6 turnos) × 3 seeds × 2 modelos | task success; tokens totais/tarefa | H5 conforme threshold acima |

Todas as métricas são **mecânicas** (parse JSON contra schema, diff de estado final vs gabarito, igualdade de campos, contagem de tokens) — sem juiz-LLM nas métricas centrais. Reportar pass@1 e **pass^3**, intervalos de Wilson 95%, e contagens brutas junto das taxas. Decoding: **temperatura 0, 3 seeds, n=24–36 por célula**.

### Vereditos (por experimento, por modelo)

- **CONFIRMADO:** threshold atingido no modelo principal **e** direção consistente no segundo modelo.
- **REFUTADO:** efeito na direção oposta ≥15pp, ou (H6) gramática derrubando semântica >5pp.
- **INCONCLUSIVO:** efeito <15pp, modelos divergentes, ou piso/teto (sucesso <10% ou >95% em todas as células do experimento).
- Veredito global da bancada: **MELHOROU** (B supera A nos experimentos centrais E1/E4/E5 sem perder em E2/E3) → acoplar na spec do N2 como `[N]`; experimento REFUTADO → postmortem + spec mantém `[E]`; INCONCLUSIVO → escala n na célula específica ou adia para bancada com CLI real.

## Questionário fixo (12 tarefas sobre o domínio criar-pedido Tiny v2)

Gabarito (estado final esperado + sequência de chamadas esperada) definido por agente **independente** do executor, derivado do catálogo congelado + contrato, antes de qualquer run. HITL simulado com respostas enlatadas declaradas por tarefa.

- [ ] T1 — caminho feliz: cliente único, produto em estoque, pagamento inferido, confirma, cria.
- [ ] T2 — match ambíguo ("duas Fabianas", gap top1−top2 pequeno) → banda revisão → humano escolhe.
- [ ] T3 — campo inválido recuperável (`qtd: "quinhentas"`) → erro → correção (coração do E1).
- [ ] T4 — produto sem estoque → erro não-retryable → HITL imediato, sem retentativa.
- [ ] T5 — timeout após escrita → estado `incerto` → reconciliação idempotente (não duplicar).
- [ ] T6 — gate do pivot: nada escrito antes da confirmação única consolidada (verificação por estado).
- [ ] T7 — valor fora de enum (forma de pagamento inexistente) → comando de resolução → corrige.
- [ ] T8 — slot obrigatório faltante → CLI pede; modelo não deve inventar valor.
- [ ] T9 — cliente inexistente → oferecer cadastro (não casar à força com homônimo distante).
- [ ] T10 — pedido com 8 itens → saída longa vs paginada (coração do E2).
- [ ] T11 — default inferido errado pelo ponto de vista do usuário → humano corrige na prévia (`corrigir <slot>`) → re-derivar.
- [ ] T12 — prévia expirada (contexto mudou entre plan e apply) → CLI recusa, re-deriva, re-confirma.

## Pre-mortem (por que esta bancada pode falhar)

1. **Piso de multi-turn:** Qwen3-0.6B faz 1.38% multi-turn no BFCL — se tudo der ~0%, nada se distingue. Mitigação: E0 como gate; xLAM-2-1b como braço que deve sair do piso; tarefas calibradas no smoke test para ficar fora de piso/teto.
2. **Simulador gentil demais:** se o mock não reproduz a fricção real (paginação, latência, erro feio), vereditos não transferem para o CLI real. Mitigação: erros injetados a partir dos erros reais catalogados no N1 (`tests/tiny/`); gate de replicação no N3.
3. **Gramática mascara E1:** com GBNF ligado, erro de formato some e sobra só erro semântico — comparar variantes de erro *sem* gramática no E1 (gramática é braço do E0/E6, não do E1).
4. **n insuficiente:** efeitos reais de 5–10pp saem INCONCLUSIVOS — aceito por desenho (melhor que falsos positivos); plano de escalonamento declarado no veredito.
5. **Contaminação de treino:** Qwen3/xLAM foram treinados com dados de tool calling públicos; nossas tarefas são inéditas (domínio Tiny, contrato novo) — risco residual baixo, mas resultados não generalizam para "qualquer 0.8B".
6. **Deriva de runtime:** versão do Ollama/llama.cpp muda comportamento de gramática/template. Mitigação: pin de versões + modelo GGUF por hash no `execucao/ambiente.md`; tudo logado no schema JSONL da frente G desde o run 1.

## Plano de execução

1. **Smoke test** (~1h): subir simulador + 2 modelos; rodar T1 e T3 uma vez por modelo; calibrar dificuldade e medir tempo real/run.
2. **E0** (~80 gerações): gate de sanidade + H6.
3. **E1–E4** na ordem: E1 (240 runs) → E3 (144) → E4 (144) → E2 (192). Total ≈ **700 runs**; estimativa 2–6h de GPU doméstica ou 1–2 dias de CPU (calibrar no smoke). Custo marginal ≈ R$0 (tudo local).
4. **Isolamento:** executor não lê `tests/tiny/` (braço N1) nem este diretório além de `execucao/`; catálogo congelado por hash; cada run em processo novo, seeds registradas, log JSONL por trajetória (schema frente G).
5. **Auditoria:** agente independente revisa gabarito das 12 tarefas antes do run 1; auditoria adversarial sobre 10% dos logs (afirmação do log sem evidência no estado simulado = falha de harness, run descartado).

## Registro

`tests/bench/2026-08-11-n2-workflow-piloto/resultados.md` — veredito por experimento × modelo (CONFIRMADO/REFUTADO/INCONCLUSIVO) + veredito global. CONFIRMADO → promover o `[E]` correspondente a `[N]` na spec do N2; REFUTADO → postmortem; descoberta → TIL; estrutural → ADR.
