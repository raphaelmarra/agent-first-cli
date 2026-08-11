# Pesquisa J — Desenho da bancada 0.8B (modelos, harnesses, métricas e o cenario.md)

> **Frente J da Onda 3 do Núcleo 2.** Data: 2026-08-11. Escopo: escolher os modelos ≤2B candidatos a rodar local (Ollama/llama.cpp), verificar números atuais do BFCL V4, levantar harnesses open-source de medição, consolidar as hipóteses `[E]` das Ondas 1–2 que esta bancada resolve, e fundamentar o `cenario.md` entregue em `tests/bench/2026-08-11-n2-workflow-piloto/cenario.md` (design only — nada foi executado).
>
> Convenção: todo achado com fonte inline. **[validado]** = paper com benchmark, leaderboard oficial, doc oficial; **[emergente]** = prática recente, fonte única, sem benchmark formal; `[inferência do pesquisador]` = síntese minha, marcada.

**TL;DR:** O ecossistema mudou desde a frente C: o BFCL V4 (abr/2026, agentic) é muito mais duro que o V2/V3 — o xLAM-2-1b-fc-r, herdeiro do campeão de 78.94% da frente C, marca **30.44–53.97%** no V4 conforme a fonte, e o Qwen3-0.6B (o mais próximo da meta 0.8B) marca **45.76%** geral mas **1.38% em multi-turn** — ou seja, **sem estado no CLI, a meta "0.8B usa o CLI com perfeição" é impossível; a bancada mede exatamente quanto o desenho do N2 (estado no CLI, erro com correção embutida, gramática) recupera desse piso**. Harness pronto existe (`bfcl-eval` PyPI, τ-bench/τ²-bench Sierra), mas nenhum mede as nossas 4 hipóteses `[E]` — a bancada é custom sobre um **CLI simulado** (recomendado contra CLI real nesta fase). Custo estimado: ~700 runs locais, horas de GPU/CPU doméstica, custo marginal ~zero. `[inferência do pesquisador]` onde indicado.

---

## 1. Modelos candidatos ≤2B para rodar local

### 1.1 Números atuais de function calling (BFCL)

A fonte mais on-topic é o **TinyLLM (arXiv 2511.22138, nov/2025)**, que benchmarkou SLMs <3B no framework BFCL V4 especificamente para agentes em edge **[validado]** — [arXiv 2511.22138](https://www.arxiv.org/pdf/2511.22138):

| Modelo | Overall BFCL | Multi-turn | Modo |
|---|---|---|---|
| xLAM-2-3b-fc-r | 65.74% | 55.62% | FC nativo |
| Qwen3-4B | 62.04% | 16.88%* | Prompt |
| Qwen3-1.7B | 55.49% | 8.38%* | Prompt |
| xLAM-2-1b-fc-r | 53.97% | 35.25%* | FC nativo |
| Qwen3-0.6B | 45.76% | 1.38% | Prompt |
| TinyLlama-1.1B-32k-Instruct | ~19.7% | 0% | Prompt |
| TinyAgent-1.1B | ~19.7% | 0% | Prompt |

*O paper é internamente inconsistente nos multi-turn de Qwen3-4B/1.7B/xLAM-2-1b (o texto da §IX.A atribui 16.88%/8.38% a Qwen3-1.7B/xLAM-2-1b; o texto da §IX.D atribui 35.25% ao xLAM-2-1b e 16.88%/8.38% a Qwen3-4B/1.7B). **Tratar os multi-turn entre 8–35% como faixa, não como número** — a ordem de grandeza (xLAM-2-1b ≫ Qwen3-0.6B em multi-turn) é consistente nas duas leituras. `[lacuna: números exatos exigiriam consulta às tabelas II–IV do PDF, não extraídas no texto]`

Outros pontos de dados:

- **Leaderboard oficial BFCL V4** (commit `f7cf735`, reproduzível com `bfcl-eval==2025.12.17`): o xLAM-2-1b-fc-r (FC) consta com **30.44% de acurácia geral** — bem abaixo dos 53.97% do TinyLLM, o que sugere que o V4 oficial (holistic agentic: web search + memory) é mais duro que o subconjunto usado pelo paper. **[validado como leaderboard; via fonte secundária]** — [gorilla.cs.berkeley.edu/leaderboard.html](https://gorilla.cs.berkeley.edu/leaderboard.html), [OpenGPT — xLAM-2-1b-fc-r no BFCL V4](https://www.opengpt.com/agents/bfcl-v4-65-xlam-2-1b-fc-r-fc).
- **Qwen3-0.6B no BFCL V4**: 51.95% (thinking) / **29.17% (non-thinking)** — medido pela Multiverse Computing ao lançar o LittleLamb 0.3B (que faz 50.67% non-thinking com 0.3B). **[validado como benchmark de vendor, replicável]** — [Multiverse Computing — LittleLamb](https://multiversecomputing.com/resources/introducing-the-littlelamb-0-3b-model-family).
- **Fine-tuning muda tudo**: Qwen3-0.6B fine-tunado com dados sintéticos de function calling (Data Turnstile, Amazon AGI) vai a **75.9% no BFCL single-turn sem CoT**, vs 67.4% do base com thinking. **[validado]** — [arXiv 2607.29250](https://arxiv.org/html/2607.29250v1). Reforça a tese da frente G: o log de trajetória é o ativo que destrava a meta.
- **xLAM-1b-fc-r (geração anterior)**: 78.94% no BFCL **V2** (frente C) — número não comparável com V4; a família xLAM-2 é a referência atual. **[validado]** — [model card](https://huggingface.co/Salesforce/xLAM-1b-fc-r).

### 1.2 Function calling nativo vs prompt, por modelo

- **Qwen3 (0.6B/1.7B)**: tool calling treinado, formato Hermes (`<tool_call>` JSON), schemas em JSON Schema no system prompt (frente C, [Qwen guide](https://qwen.readthedocs.io/en/latest/framework/function_call.html)). No BFCL roda em modo "Prompt". **[validado]**
- **xLAM-2-1b-fc-r**: FC nativo (modo "FC" no BFCL), exige o prompt format proprietário (frente C). **[validado]** — [GitHub xLAM](https://github.com/SalesforceAIResearch/xLAM).
- **Llama-3.2-1B**: tool calling via prompt; o benchmark **QuantCall** (BFCL V4 quantizado, RTX 3050 4GB VRAM) mediu **fragilidade de schema-validity em todos os níveis de quantização, inclusive Q8_0** — enquanto Qwen3-0.6B se manteve estável até Q4_K_M. **[emergente — benchmark independente, fonte única]** — [aib.vote — QuantCall](https://www.aib.vote/en/news/quantization-llm-tool-calling-benchmark).
- **gemma-3-1b**: **sem tokens nativos de function calling** — FC só via engenharia de prompt e parsing. **[validado]** — [philschmid — Gemma 3 function calling](https://www.philschmid.de/gemma-function-calling), [google-deepmind/gemma issue #255](https://github.com/google-deepmind/gemma/issues/255). Exceção nova: **FunctionGemma** (Google, dez/2025) — Gemma 3 **270M** fine-tunado para function calling; interessante como lower bound, mas 270M está longe da meta 0.8B. **[validado como lançamento]** — [blog.google — FunctionGemma](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma/).
- **TinyLlama-1.1B**: ~19.7% BFCL, 0% multi-turn (TinyLLM, acima) — eliminado. **[validado]**

### 1.3 Disponibilidade local e RAM

- Regra prática de memória para GGUF: **~0.5–0.6 GB por bilhão de parâmetros em Q4_K_M** (mais KV cache de contexto). **[emergente/prática]** — [SitePoint — Qwen local guide](https://www.sitepoint.com/qwen-3-6-local-guide/). Ou seja: Qwen3-0.6B ≈ 0.4 GB de pesos; xLAM-2-1b ≈ 0.7 GB; Qwen3-1.7B ≈ 1 GB. `[inferência do pesquisador: qualquer máquina de dev com 8 GB RAM roda todos os candidatos com folga; o QuantCall rodou os três num laptop RTX 3050 de 4 GB VRAM]`
- **Ollama**: Qwen3 0.6B/1.7B são modelos oficiais da biblioteca; xLAM-2 existe na biblioteca comunitária (ex.: `robbiemu/Salesforce_Llama-xLAM-2:8b-fc-r-q5_K_M`). **[validado]** — [ollama.com/robbiemu/Salesforce_Llama-xLAM-2](https://ollama.com/robbiemu/Salesforce_Llama-xLAM-2:8b-fc-r-q5_K_M). **Lacuna:** não confirmei tag pública Ollama para o xLAM-2 **1b** — se não houver, roda-se via llama.cpp direto com GGUF do Hugging Face (a geração anterior xLAM-1b-fc-r tem GGUF QuantFactory público — [dataloop.ai](https://dataloop.ai/library/model/quantfactory_xlam-1b-fc-r-gguf/)).
- **Grammar/GBNF**: llama.cpp (motor do Ollama) suporta GBNF e JSON Schema → gramática nativamente (frente C §2.1) — o experimento grammar on/off não precisa de infra extra. **[validado]** — [llama.cpp](https://github.com/ggerganov/llama.cpp).

### 1.4 Seleção para a bancada

`[inferência do pesquisador, ancorada acima]`: **braço principal = Qwen3-0.6B** (o mais próximo da meta 0.8B; estável sob quantização; pior caso documentado em multi-turn = estresse máximo do desenho N2); **segundo braço = xLAM-2-1b-fc-r** (único ≤1.5B com FC nativo treinado e multi-turn mensurável — controla a variável "modelo treinado para tool use"). Llama-3.2-1B e TinyLlama eliminados (fragilidade/piso medidos); gemma-3-1b eliminado (sem FC nativo e sem número BFCL); FunctionGemma 270M e Qwen3-1.7B como braços opcionais de sensibilidade.

---

## 2. Harnesses de medição: o que existe pronto

- **`bfcl-eval` (PyPI, Apache 2.0)** — o harness oficial do BFCL: `pip install bfcl-eval`, handlers de inferência local (`base_oss_handler.py`), avaliação AST + execução + multi-turn + agentic; leaderboard reproduzível no commit `f7cf735` / pacote `2025.12.17`. **[validado]** — [PyPI bfcl-eval](https://pypi.org/project/bfcl-eval/2025.7.9/), [GitHub gorilla/berkeley-function-call-leaderboard](https://github.com/ShishirPatil/gorilla/blob/main/berkeley-function-call-leaderboard/README.md), [leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html). **Serve para:** calibrar/selecionar modelo (nosso E0). **Não serve para:** as 4 hipóteses `[E]` — o BFCL não varia formato de erro, budget de saída, nem histórico-vs-resumo; e suas ferramentas não são o nosso contrato.
- **τ-bench / τ²-bench (Sierra, open source)** — o modelo de avaliação que o N3 já adotou como direção (`metodologia/nucleo-3/construir-testar.md`): o agente opera ferramentas contra um backend simulado com estado; a nota é **diff do estado final do banco**, com usuário simulado, **`pass^k`** (probabilidade de sucesso em k tentativas independentes) e "resultado vazio = falha explícita". **[validado]** — [github.com/sierra-research/tau2-bench](https://github.com/sierra-research/tau2-bench), [arXiv 2406.12045](https://arxiv.org/abs/2406.12045), [benchflow-ai/awesome-evals](https://github.com/benchflow-ai/awesome-evals). **É o padrão a copiar no harness custom:** estado-final como ground truth + pass^k + usuário simulado com respostas enlatadas.
- **lm-evaluation-harness (EleutherAI)** — framework de eval few-shot acadêmico; não cobre tool use agêntico multi-turn com estado. **[validado como escopo]** — [GitHub lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness/). Não se aplica.
- **EvalScope** — mencionado como harness self-run alternativo para BFCL. **[emergente]** — [fak issue #1068](https://github.com/anthony-chaudhary/fak/issues/1068). Não investigado a fundo (lacuna menor).
- **Anthropic — "Demystifying evals for AI agents"**: recomenda **gradear o estado final do ambiente** (não a trajetória), isolar runs, e reportar pass@k vs pass^k. **[validado como prática de engenharia]** — [anthropic.com/engineering/demystifying-evals-for-ai-agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

**Conclusão `[inferência do pesquisador]`:** não existe harness pronto que meça formato-de-erro × recuperação em SLM (a frente D §4.3 já constatou que nem o benchmark dessa comparação existe). A bancada é um **harness custom pequeno** (driver que renderiza prompt por turno, chama o modelo local, alimenta a saída no CLI simulado, registra JSONL no formato da frente G) **seguindo o padrão τ-bench de grading por estado-final + pass^k**; o `bfcl-eval` é usado apenas no E0 (sanity check do modelo escolhido contra número público).

### 2.1 Métricas e desenho estatístico

- **Taxa de parse válido** (grammar on/off): % de saídas que parseiam como chamada válida contra o schema do contrato. Precedente de métrica: QuantCall mede **Schema-Validity Rate, Tool-Selection Accuracy, Argument Correctness, Function-Calling Reliability** separadamente — decompor o sucesso nesses componentes mostra *onde* o modelo quebra. **[emergente]** — [aib.vote — QuantCall](https://www.aib.vote/en/news/quantization-llm-tool-calling-benchmark).
- **Task success end-to-end**: estado final confere com o gabarito (pedido criado com os campos certos, nada duplicado, nada escrito antes do gate) — padrão τ-bench/Anthropic. Reportar **pass^3** além de pass@1, porque variância de SLM é alta. **[validado como método]** — fontes τ-bench acima.
- **Recuperação pós-erro**: taxa de correção na 1ª e na 2ª retentativa após erro injetado, por variante de formato (o experimento central da frente D, item 16).
- **Tokens por tarefa**: prompt + saída CLI por turno (o log da frente G já registra `tokens{prompt, saida_cli}` por turno).
- **Tamanho de amostra**: não há fonte normativa para n em A/B de formato de erro. `[inferência do pesquisador]`: com n≈30 runs por célula, o intervalo de Wilson 95% tem meia-largura de ~±18pp no pior caso — suficiente para detectar efeitos ≥20pp, insuficiente para efeitos menores (declarar INCONCLUSIVO e escalar n, não adivinhar). Decoding: **temperatura 0 + 3 seeds** é o mínimo praticado (QuantCall usa exatamente isso). **[emergente]** — mesma fonte.

---

## 3. Consolidação das hipóteses `[E]` das Ondas 1–2 que esta bancada resolve

| # | Hipótese `[E]` | Origem | Experimento na bancada |
|---|---|---|---|
| H1 | **Formato de erro maximiza correção**: medir 4 variantes (só código / código+prosa / quíntupla `codigo/campo/esperado/recebido/sugestao` / quíntupla+`retentar_com` literal) na taxa de correção da 0.8B | pesquisa D §4.3 + item 16; pesquisa C S2 | E1 — erro injetado, 4 braços, correção na 1ª/2ª retentativa |
| H2 | **`retentar_com` com aplicabilidade rotulada** (modelo rustc MachineApplicable): a 0.8B usa o campo literalmente? | pesquisa D item 7 | E1 braço 4 (sub-métrica: args corrigidos == `retentar_com.corrigir`) |
| H3 | **Budgets do consumidor**: saída ≤200–500 tokens? ≤10 campos? — os números da frente C §5.2 são inferência, não medida | pesquisa C lacunas + S1 | E2 — saída curta vs longa × schema ≤10 vs ~25 campos |
| H4 | **Function-calling nativo vs ReAct** para ≤1B (inferência forte sem A/B publicado) | pesquisa G §2 + lacuna + item 15 | E3 — mesmo contrato, dois renders |
| H5 | **Histórico integral vs resumo de estado por turno** (estado no CLI) | pesquisa C S3; pesquisa G lacuna | E4 — tarefas multi-turn longas, 2 braços |
| H6 | **Grammar decoding on/off** no *nosso* contrato (JSONSchemaBench mediu em schemas genéricos, não no contrato N2) | pesquisa C §2 + C1 | E0 — parse válido × semântica correta, on/off |

**Explicitamente fora desta bancada** (ficam para a bancada seguinte, com cadastro real): thresholds de ER (pesquisa E itens 1/4/5), payload de revisão HITL (E item 6), payload de confirmação (E item 9), detecção de PII (G item 14), trajetórias erro→correção como dado de treino (G item 16). Justificativa: exigem cadastro real do Tiny e/ou CLI real; misturá-las agora explodiria o fatorial. `[inferência do pesquisador]`

---

## 4. CLI real (N3) vs CLI simulado — decisão de plataforma

A bancada exige *algo* executando o contrato. Opções:

**Opção A — CLI simulado/mockeado (recomendada):** um simulador do contrato N2 (~script) com backend em memória/arquivo: catálogo de clientes/produtos congelado, FSM do workflow, erros injetados por tabela, read-after-write contra o estado simulado, log JSONL no formato da frente G.
- *A favor:* determinístico e reproduzível (erro injetado idêntico nas 4 variantes de H1 — sem isso o A/B não existe); custo de dias, não de semanas; testa o **desenho da interface** (que é a pergunta dos `[E]`), não a implementação; segue o padrão τ-bench (backend simulado + state-diff) **[validado como padrão]**; o contrato versionado (`pedido.criar@v1`) é o mesmo artefato que o CLI real implementará — o simulador vira **implementação de referência do contrato**.
- *Contra:* não mede bugs do CLI real; risco de o simulador ser "mais gentil" que a API Tiny verdadeira (latência, timeouts reais, paginação real).

**Opção B — CLI real (N3 antecipado):** implementar o CLI de verdade contra a API Tiny antes da bancada.
- *A favor:* validade ecológica total; já deixa o N3 andando.
- *Contra:* N3 não está especificado (status oficial: "só direção" — `metodologia/nucleo-3/construir-testar.md`); a API Tiny real **escreve de verdade** (pedidos duplicados em produção de sandbox, rate limits); erros não são injetáveis deterministicamente — H1 vira observacional, não experimental; acopla a bancada ao cronograma do N3.

**Recomendação `[inferência do pesquisador]`:** **Opção A agora + gate de replicação**: quando o N3 existir, re-rodar um subconjunto (as 12 tarefas do questionário, braço vencedor de cada experimento) contra o CLI real apontado para sandbox Tiny; divergência de veredito entre simulado e real vira postmortem de fidelidade do simulador. Isso preserva o ciclo-aperfeicoamento (bancada antes de consolidar a spec) sem bloquear no N3.

---

## 5. O que foi desenhado (produto)

O `cenario.md` commitável está em **`tests/bench/2026-08-11-n2-workflow-piloto/cenario.md`**, seguindo o padrão de `tests/bench/2026-08-11-ab-skill-v33/cenario.md` + passo 4 de `metodologia/ciclo-aperfeicoamento.md`: contexto, baseline, candidato, 6 experimentos com métricas e thresholds de veredito, questionário fixo de 12 tarefas, pre-mortem, plano de execução (runs, isolamento, custo). Destaques do desenho:

- **Baseline sintético** (não existe versão anterior do CLI): braço A = "interface ingênua" (erro só-código, saída não-paginada, histórico integral, ReAct) — o nulo contra o qual o desenho N2 precisa provar valor. `[inferência do pesquisador]`
- **Grading mecânico** por diff de estado final + parse + campos (padrão τ-bench), sem juiz LLM nas métricas centrais; HITL simulado com respostas enlatadas.
- **~700 runs** estimados, temperatura 0, 3 seeds, custo marginal ~zero (local). `[inferência do pesquisador]`

---

## Implicações para o N2 (candidatas a instrução normativa)

`[N]` = normativa já · `[E]` = validar em bancada (esta ou a seguinte).

1. **[E] O desenho completo da interface N2 (erro quíntupla+`retentar_com`, saída ≤500 tokens, estado no CLI, FC nativo, gramática) é uma única aposta conjunta testável** — os 6 experimentos do cenario.md decompõem a aposta; vereditos por experimento, não um veredito global. Fontes: consolidação §3.
2. **[N] Modelo de referência da bancada: Qwen3-0.6B (braço principal) + xLAM-2-1b-fc-r (braço FC nativo)**; eliminados com causa (Llama-3.2-1B fragilidade de schema sob quantização, TinyLlama/gemma-3-1b piso medido). Fontes: [arXiv 2511.22138](https://www.arxiv.org/pdf/2511.22138), [QuantCall](https://www.aib.vote/en/news/quantization-llm-tool-calling-benchmark), [philschmid](https://www.philschmid.de/gemma-function-calling).
3. **[N] Grading da bancada = diff de estado final + pass^3, padrão τ-bench/Anthropic** — nunca nota de juiz-LLM sobre trajetória para as métricas centrais. Fontes: [tau2-bench](https://github.com/sierra-research/tau2-bench), [Anthropic demystifying evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).
4. **[N] Bancada sobre CLI simulado fiel ao contrato, com gate de replicação no CLI real** quando o N3 existir (subconjunto fixo, divergência → postmortem de fidelidade). Fonte: trade-offs §4. `[inferência do pesquisador]` na recomendação; o padrão backend-simulado é validado (τ-bench).
5. **[N] Métricas decompostas estilo QuantCall** (schema-validity / seleção de ferramenta / correção de argumentos / sucesso E2E) — sucesso binário esconde onde a 0.8B quebra. Fonte: [QuantCall](https://www.aib.vote/en/news/quantization-llm-tool-calling-benchmark).
6. **[E] Sanity check E0 contra número público BFCL** (`bfcl-eval`, subconjunto simple+multiple) antes dos experimentos — modelo que não reproduz a ordem de grandeza do número público indica harness quebrado, não hipótese falsa. Fonte: [bfcl-eval PyPI](https://pypi.org/project/bfcl-eval/2025.7.9/). `[inferência do pesquisador]` no uso como gate.
7. **[N] Decoding da bancada: temperatura 0, 3 seeds, n≥24–30 por célula, intervalos de Wilson reportados** — abaixo disso, efeitos <20pp são indistinguíveis de ruído. Fontes: [QuantCall](https://www.aib.vote/en/news/quantization-llm-tool-calling-benchmark) (protocolo); `[inferência do pesquisador]` no n e no Wilson.
8. **[E] Fine-tuning como rota de fuga documentada**: se a 0.8B base falhar mesmo com a interface N2, a evidência (Qwen3-0.6B: 45.76%→75.9% com fine-tuning de domínio) diz que o gargalo é treino, não interface — e o log de trajetória (frente G) é o insumo. Fonte: [arXiv 2607.29250](https://arxiv.org/html/2607.29250v1). A bancada deve logar tudo no schema da frente G desde o run 1.

---

## Lacunas desta pesquisa

- **Números exatos de multi-turn do TinyLLM para Qwen3-4B/1.7B/xLAM-2-1b** — o texto do paper se contradiz (§1.1); as tabelas II–IV não foram extraídas. Impacto baixo (a ordem de grandeza é consistente), mas quem citar número exato deve conferir o PDF.
- **Disponibilidade de GGUF/Ollama do xLAM-2-1b-fc-r especificamente** — confirmado xLAM-2-8b no Ollama e xLAM-1b (geração anterior) em GGUF QuantFactory; o 1b da geração 2 provavelmente tem GGUF comunitário no HF, não verifiquei.
- **EvalScope** como alternativa de harness BFCL — citado de passagem, não avaliado.
- **Não encontrei nenhum benchmark publicado de formato-de-erro × recuperação em SLM** (confirma a lacuna da frente D §4.3) — H1/H2 continuam sendo o experimento pioneiro.
- **Custo de tempo real por run em CPU doméstica** (sem GPU) não medido — estimativas do plano de execução assumem GPU modesta ou CPU com modelo ≤1B; calibrar no smoke test.
