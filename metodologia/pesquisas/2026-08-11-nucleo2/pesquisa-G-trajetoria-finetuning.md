# Pesquisa G — Trajetória para fine-tuning: o formato exato do log que o CLI emite desde o dia 1

> **Frente G da Onda 2 do Núcleo 2.** Data: 2026-08-11. Escopo: formato de trajetória de tool use nos datasets/benchmarks de referência, ReAct vs function-calling para SLM ≤1B, observation masking, filtro por sucesso, campos por passo, versionamento de schema de log e PII — culminando num schema JSONL concreto para o log do CLI do N2.
>
> **Por que esta frente existe:** a frente C (Onda 1) mostrou que xLAM-1B/TinyAgent só performam com fine-tuning **no formato próprio**, e propôs (inferência) logar trajetórias desde já. Se o formato do log estiver errado, o projeto reloga tudo depois. Esta frente fixa o formato com lastro em fonte.
>
> Convenção: todo achado carrega URL inline. **[validado]** = paper com benchmark, spec oficial ou prática documentada; **[emergente]** = prática recente não consolidada; `[inferência do pesquisador]` = síntese minha, marcada.

**TL;DR:** Há convergência prática em torno de **JSONL com uma conversa por linha, mensagens com papéis `system/user/assistant/tool`, chamadas de ferramenta como JSON estruturado na mensagem do assistente** (OpenAI chat format, Glaive, ShareGPT, ToolACE). Loss só em tokens do assistente é o default dos pipelines (masking por papel, campos `weight`, `-100`). Filtro por sucesso é prática universal (FireAct, APIGen-MT rejection sampling, RFT). Para SLM ≤1B, a evidência aponta para **trajetória sem raciocínio explícito** (xLAM treina só a chamada; ToolACE gera com pensamento formalizado mas o exclui do dado de treino) — ReAct é validado para 7B+, não para 1B. O log proposto separa `messages` (pronto para treino) de `meta` (observabilidade: outcome, tokens, timestamps, versões).

---

## 1. Formatos de trajetória nos datasets/benchmarks de referência

### 1.1 xLAM / APIGen (Salesforce) — single-turn, separação input/alvo **[validado]**

- O dataset APIGen (60k) estrutura cada amostra em **três campos**: `query` (pedido em linguagem natural), `tools` (descritores das APIs disponíveis: name/description/parameters), `answers` (lista de chamadas `{name, arguments}`). Ou seja: **não é uma conversa serializada — é (contexto, ferramentas) → (chamadas corretas)**, com a chamada como alvo de supervisão puro, sem texto de raciocínio. **[validado]** — [Emergent Mind, xLAM dataset](https://www.emergentmind.com/topics/salesforce-xlam-function-calling-dataset), [paper xLAM](https://arxiv.org/pdf/2409.03215).
- No **treino/inferência**, esse dado é renderizado num prompt format proprietário com seções delimitadas (`[BEGIN OF TASK INSTRUCTION]`, `[BEGIN OF AVAILABLE TOOLS]`, `[BEGIN OF FORMAT INSTRUCTION]`), e o helper `convert_to_xlam_tool` **remove o wrapper JSON Schema** (`type: object`/`properties`), deixando só `name/description/parameters`. **[validado]** — [model card xLAM-1b-fc-r](https://huggingface.co/Salesforce/xLAM-1b-fc-r) (detalhado na frente C).
- **APIGen-MT** (o multi-turn, que treinou a família xLAM-2-fc de 1B a 70B) gera trajetórias completas de interação humano-agente-ambiente: turnos de diálogo, ações do agente e respostas do ambiente; cada trajetória é **validada contra ações e outputs ground-truth por rejection sampling** — só entra no dataset o que verificavelmente atinge o objetivo. **[validado]** — [APIGen-MT, arXiv 2504.03601](https://arxiv.org/html/2504.03601v2), [NeurIPS 2025 Datasets & Benchmarks](https://proceedings.neurips.cc/paper_files/paper/2025/file/5e3661f7fe4c8ac5652d62eb3d3c96ea-Paper-Datasets_and_Benchmarks_Track.pdf).

**Lição estrutural:** a Salesforce separa o *registro de dados* (campos semânticos: query/tools/answers) do *render de treino* (prompt format). O formato de armazenamento não precisa ser o formato de treino — precisa conter tudo que o render precisa. `[inferência do pesquisador]`

### 1.2 ToolACE (Huawei) — diálogo JSON com `tool_usage`, thinking excluído **[validado]**

- **Estrutura de cada amostra: três componentes — system prompt, tool list e dialogs — todos em JSON.** As chamadas de função ficam em JSON **no campo `tool_usage` da mensagem com papel assistant**, com nome da API e parâmetros explícitos. **[validado]** — [ToolACE, arXiv 2409.00920, seção Data Structure](https://arxiv.org/html/2409.00920v1).
- Diálogos são gerados pela interação de **três agentes (user, assistant, tool)**, com quatro modos: chamada simples, paralela, dependente (sequencial) e **não-uso de ferramenta** (quando falta informação ou não há tool adequada). **[validado]** — mesma fonte.
- **Achado-chave para a pergunta 2:** o pipeline usa "Formalized Thinking" (pensamento estruturado: avaliar query → avaliar tools necessárias → checar parâmetros) **apenas durante a geração do dado, e o exclui explicitamente do dado de treino "to maintain conciseness"**. **[validado]** — mesma fonte (§2.2.2).
- **Achado-chave para masking:** na self-consistency, se as amostras de decisão divergem, o turno é **descartado ou recebe loss mask** — o masking por turno existe já na construção do dataset. **[validado]** — mesma fonte (Algorithm 1, linha 8).
- **Format diversity:** os diálogos nascem em JSON e são **convertidos** para YAML/XML/Markdown; diversidade de formato melhora instruction-following. Reforça a tese "armazenamento canônico → múltiplos renders". **[validado]** — mesma fonte (§4.1.2).

### 1.3 ToolLLM / ToolBench (OpenBMB/THU) — trajetória ReAct serializada, observações truncadas **[validado]**

- ToolBench: 16.464 APIs reais (RapidAPI), 126k pares **instrução → caminho de solução**, anotados com **DFSDT** (depth-first search decision tree) em vez de ReAct linear — o anotador explora múltiplos ramos e guarda o caminho vencedor. **[validado]** — [ToolLLM, arXiv 2307.16789](https://arxiv.org/abs/2307.16789), [resumo em ToolGate, arXiv 2601.04688](https://arxiv.org/html/2601.04688v1).
- **Formato da trajetória:** sequência ReAct de turnos (Thought → Action → Action Input → Observation), com **média de 4,1 passos de raciocínio por instância**. **[validado]** — [ToolLLM README (estatísticas)](https://github.com/caizhuoyue77/ToolLLM/blob/master/README_ZH.md), [análise do formato em arXiv 2406.07115](https://arxiv.org/pdf/2406.07115).
- **Truncamento de observação é parâmetro de primeira classe:** o pipeline de inferência/treino expõe `--max_observation_length 1024 --observ_compress_method truncate` — respostas de API são cortadas para caber no contexto. **[validado]** — [ToolBench issue #85 (parâmetros do qa_pipeline.py)](https://github.com/OpenBMB/ToolBench/issues/85).

### 1.4 Gorilla (Berkeley) — pares instrução→API call + doc recuperada **[validado]**

- Formato: **pares {instruction, api_call}** gerados por self-instruct a partir da doc de cada API; no modo retrieval-aware, um campo adicional carrega a **documentação recuperada** que o modelo deve consultar ao gerar a chamada. Correção avaliada por **AST sub-tree matching**, não por string match. **[validado]** — [Gorilla, arXiv 2305.15334](https://arxiv.org/pdf/2305.15334), [resumo KDnuggets](https://www.kdnuggets.com/2023/06/meet-gorilla-uc-berkeley-microsoft-apiaugmented-llm-outperforms-gpt4-chat-gpt-and-claude).
- Lição: treinar o modelo **com a doc do contrato visível no contexto** (não memorizar a API) é o que permite adaptar a mudanças de documentação — endossa o desenho do N2 de servir o contrato da tarefa por turno. `[inferência do pesquisador a partir do retrieval-aware training]`

### 1.5 Glaive function-calling v2 — o padrão de facto de conversa **[validado como dataset de referência]**

- ~113k conversas (112.960 linhas) em que **o system prompt define os schemas JSON das funções disponíveis** e o assistente aprende quando chamar, quando responder direto e como tratar a resposta da função. É a base de incontáveis fine-tunes abertos (incl. derivados Hermes). **[validado]** — [LLM Configurator, Glaive FC v2](https://llmconfigurator.com/en/datasets/glaive-function-calling-v2), [dataset original](https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2).
- Derivados convertem o formato `<functioncall>` proprietário em **`tool_calls` independentes estilo OpenAI** para treinar com pipelines padrão (ms-swift, LLaMA-Factory em modo ShareGPT com colunas `messages`/`tools`). **[validado como prática de ecossistema]** — [juicyzhou/tool-use-finetune](https://github.com/juicyzhou/tool-use-finetune/blob/main/data/glaive-function-calling-v2-ms-swift/README.md), [LLaMA-Factory issue #4889](https://github.com/hiyouga/LLaMA-Factory/issues/4889).

### 1.6 OpenAI chat format — o alvo de interoperabilidade **[validado — doc oficial]**

- O formato de fine-tuning da OpenAI é **JSONL, uma conversa por linha**: `{"messages": [...], "tools": [...], "parallel_tool_calls": false}`. Mensagem do assistente carrega `tool_calls: [{id, type: "function", function: {name, arguments}}]` com `arguments` **serializado como string JSON**; respostas de ferramenta são mensagens com `role: "tool"`. **[validado]** — [OpenAI, Supervised fine-tuning guide](https://developers.openai.com/api/docs/guides/supervised-fine-tuning).
- A mesma doc descreve **destilação**: capturar respostas/logged data do modelo forte e treinar o pequeno nelas — "Use historical data, expert data, **logged data**, or other types of collected data" como definição de bom exemplo. Endossa diretamente a estratégia "logar trajetórias reais desde o dia 1". **[validado]** — mesma fonte.

### 1.7 Síntese comparativa

| Dataset | Unidade | Estrutura | Raciocínio no dado? | Resultado de tool |
|---|---|---|---|---|
| xLAM/APIGen | amostra | `query` + `tools` + `answers[]` | **não** (só a chamada) | ausente (single-turn) |
| APIGen-MT | trajetória | turnos user/agent/env, validados contra ground truth | sim (interação) | resposta do ambiente |
| ToolACE | diálogo | `system` + `tools` + `dialogs`, `tool_usage` no assistant | **não** (thinking só na geração) | turno do agente `tool` |
| ToolBench | trajetória | ReAct Thought/Action/ActionInput/Observation | **sim** (ReAct) | Observation truncada (1024 tok) |
| Gorilla | par | `instruction` + `api_call` (+ doc recuperada) | não | ausente |
| Glaive v2 | conversa | system com schemas + turnos | não | turno function response |
| OpenAI SFT | conversa JSONL | `messages[]` + `tools[]` | livre | `role: "tool"` |

`[inferência do pesquisador]:` dois pólos coexistem — **registro semântico separado do render** (xLAM, ToolACE, Gorilla) e **conversa serializada pronta-para-treino** (Glaive, OpenAI, ShareGPT). Os ecossistemas de treino open-source (LLaMA-Factory, ms-swift, axolotl, NeMo) consomem nativamente o segundo. A decisão barata é: **logar no formato conversa (interoperável) + metadados semânticos ao lado** — nunca renderizar para um chat template específico no momento do log, porque o template do modelo de 0.8B futuro ainda não existe.

---

## 2. ReAct vs function-calling nativo para treinar SLM ≤1B

- **FireAct validou ReAct — para 7B+.** Fine-tuning de Llama2-7B com 500 trajetórias ReAct do GPT-4 deu +77% em HotpotQA; trajetórias de múltiplos métodos (ReAct, CoT, Reflexion) unificadas no formato ReAct melhoram ainda mais. **[validado, escala 7B–34B]** — [FireAct, arXiv 2310.05915](https://ar5iv.labs.arxiv.org/html/2310.05915), [dissertação Yao](https://ysymyth.github.io/papers/Dissertation-finalized.pdf). Não há no paper evidência para ≤1B.
- **Os modelos ≤2B que venceram benchmarks NÃO treinam raciocínio explícito.** xLAM-1B: alvo de treino é só a chamada (§1.1). ToolACE: thinking usado para *gerar* dado correto e depois **removido** (§1.2). Octopus v2: elimina descrição textual inteira, usa tokens especiais por função. **[validado]** — fontes da seção 1 + [Octopus v2, arXiv 2404.01744](https://arxiv.org/html/2404.01744v5).
- **TinyAgent (o caso mais próximo: 1.1B):** treinou no formato **LLMCompiler-style plan** — o modelo gera um **plano de chamadas** (funções + argumentos, com referências a outputs de chamadas anteriores via variáveis, estruturável como DAG), não Thought/Action/Observation intercalados. Dataset de 40k exemplos (16 tarefas) gerado sinteticamente com scripts pré-definidos por tarefa. Métrica de sucesso: conjunto correto de funções **e** orquestração correta (verificada via DAG de dependências). **[validado]** — [TinyAgent, arXiv 2409.00608v3](https://arxiv.org/html/2409.00608v3), [descrição do dataset em arXiv 2410.16029](https://arxiv.org/pdf/2410.16029).
- **Agent-FLAN (ACL 2024 Findings)** decompõe o problema: o corpus de treino agêntico típico **mistura "seguir formato" com "raciocinar"**, desviando da distribuição de pré-treino; alinhando o formato ao domínio de chat (e separando as competências), Llama2-7B supera trabalhos anteriores em 3,5%. Adicionalmente, **amostras negativas** (ensinar a NÃO alucinar ação) mitigam alucinação. **[validado]** — [Agent-FLAN, arXiv 2403.12881](https://arxiv.org/pdf/2403.12881.pdf).
- **Reforço vindo da frente C:** SLMs não se autocorrigem (retorno medido de 4,4pp mesmo com a resposta dada) e contexto efetivo é o gargalo — Thought longo por passo custa exatamente o recurso escasso. [arXiv 2606.08471](https://arxiv.org/abs/2606.08471), [arXiv 2505.10570](https://arxiv.org/abs/2505.10570).

`[inferência do pesquisador]:` para o consumidor 0.8B, **function-calling nativo sem raciocínio intercalado é a aposta com lastro** — todos os modelos ≤2B que performaram (xLAM, TinyAgent, Octopus v2) treinaram assim, enquanto ReAct é validado apenas em ≥7B. O raciocínio do workflow não se perde: ele vive no **CLI e no contrato** (FSM, `next_steps`, tabelas de decisão), que é onde a frente B já decidiu colocá-lo. A trajetória logada deve, portanto, ter o assistente emitindo **só a chamada de ferramenta** por turno. Se um dia se quiser experimentar ReAct, o log completo (§7) preserva o insumo para renderizar as duas variantes — mais um motivo para logar rico e render tarde.

---

## 3. Observation masking: loss só nos tokens do assistente

**É a prática padrão, por múltiplas vias convergentes: [validado]**

1. **Masking por papel é o default dos pipelines.** O formato OpenAI/Fireworks permite `weight: 0|1` por mensagem: "message will be skipped if value is set to 0" — turnos de contexto entram no prompt mas fora da loss. **[validado]** — [Fireworks fine-tuning docs](https://docs.fireworks.ai/fine-tuning/fine-tuning-models), [Azure OpenAI fine-tuning](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/fine-tuning).
2. **Observações de ferramenta são mascaradas explicitamente** para o modelo não aprender a prever o ambiente: "all tool observations are masked out from the loss, so that the model learns to produce code and answers rather than to predict environment feedback" (FaithEyes, seguindo Thyme). **[validado]** — [arXiv 2607.28225](https://arxiv.org/html/2607.28225v1).
3. **Turn-slicing + mask no último assistente:** o pipeline de SFT da Salesforce para tool-calling enterprise fatia um diálogo de L turnos em L amostras, cada uma com **loss apenas na mensagem final do assistente** — aprendizado turn-a-turno fino. **[validado]** — [arXiv 2507.03336 (Disambiguation-Centric Finetuning)](https://www.arxiv.org/pdf/2507.03336v2).
4. **Marcadores de span no texto:** RubricEM converte trajetória multi-round numa conversa ChatML única com "tool outputs wrapped in special span-masking markers — only model-generated tokens receive gradient; tool output tokens are masked so the model does not learn to memorize search results". **[validado]** — [arXiv 2605.10899](https://arxiv.org/html/2605.10899v1).
5. **Implementação via `-100`:** pipelines reportam "Prompt tokens masked with −100" como configuração de loss masking. **[validado]** — [ClinConsensus, arXiv 2603.02097, Appendix I](https://arxiv.org/html/2603.02097v5).
6. **Masking na construção do dado:** ToolACE aplica loss mask a turnos que falharam na self-consistency (§1.2) — ou seja, a decisão de mascarar pode viajar **com o dado**. **[validado]** — [ToolACE, Algorithm 1](https://arxiv.org/html/2409.00920v1).

`[inferência do pesquisador]:` se o log usa papéis (`assistant` vs `tool`), o masking correto sai **de graça** em qualquer pipeline moderno — nenhum marcador especial precisa ser inventado no log. O que o log precisa garantir é (a) separação estrita entre o que o modelo gerou e o que o ambiente devolveu, e (b) um jeito de marcar **turnos do assistente que não devem ser supervisionados** (ex.: chamada que o humano corrigiu depois — análogo ao loss mask do ToolACE e ao `weight: 0` da OpenAI). Isso vira um campo de metadado por turno, não um hack textual.

---

## 4. Filtro por sucesso: treinar só no que deu certo

**Respaldo amplo; é talvez a prática mais consensual da área: [validado]**

- **FireAct:** limpeza de dados = "removing incorrect or low-quality trajectories to ensure the fine-tuning data consists of successful examples" — só trajetórias com resposta correta entram. **[validado]** — [alphaxiv/FireAct](https://www.alphaxiv.org/overview/2310.05915), [arXiv 2310.05915](https://arxiv.org/abs/2310.05915).
- **APIGen-MT:** rejection sampling contra ground truth — "retaining only trajectories that verifiably achieve task goals" (com best-of-N=4). **[validado]** — [arXiv 2504.03601](https://arxiv.org/html/2504.03601v2).
- **RFT (Rejection sampling Fine-Tuning) como método nomeado:** amostrar N rollouts e treinar só nos bem-sucedidos é baseline padrão em agent tuning; STITCH mostra que filtragem de qualidade além do sucesso binário melhora mais, **com ganho mais pronunciado exatamente nos modelos menores (30B)** — em modelos pequenos, a qualidade do filtro importa mais. **[validado]** — [HyperAgent related work, arXiv 2608.02650](https://arxiv.org/html/2608.02650v1), [STITCH, arXiv 2604.00824](https://arxiv.org/html/2604.00824v3).
- **AgentOhana/AgentRater:** rating e filtragem de trajetórias como etapa dedicada do pipeline unificado. **[validado]** — [arXiv 2402.15506](https://arxiv.org/pdf/2402.15506).
- **Contrapeso importante — amostras negativas têm valor:** Agent-FLAN treina negativos para reduzir alucinação; NAT (NAACL 2025) mostra que **trajetórias negativas incorporadas ao fine-tuning superam o treino só-com-sucesso, particularmente em low-resource**. **[validado]** — [Agent-FLAN](https://arxiv.org/pdf/2403.12881.pdf), [NAT, ACL Anthology 2025.naacl-long.378](https://aclanthology.org/2025.naacl-long.378.pdf).

`[inferência do pesquisador]:` a conclusão operacional NÃO é "logar só sucessos" — é **logar tudo e rotular o desfecho**, porque (a) o filtro por sucesso acontece na montagem do dataset, não na coleta; (b) trajetórias de falha rotuladas são matéria-prima para negativos (Agent-FLAN/NAT) e para DPO; (c) sem o rótulo de desfecho no log, nenhum dos dois usos é possível depois. O campo `outcome` é, portanto, obrigatório e deve ser **verificável** (não auto-declarado): o N2 já terá read-after-write (frente B), que é exatamente o verificador que APIGen-MT implementa com ground truth.

**Desenho do campo outcome `[inferência do pesquisador, ancorada acima]`:**
- `status`: `sucesso | falha_terminal | abandonado | aguardando_hitl` (enum finito);
- `verificado`: bool + `metodo`: `read_after_write | confirmacao_humana | nenhum` — distingue "deu certo" de "achamos que deu certo";
- `etapa_falha`: passo e `kind` de erro quando falha (insumo para negativos e para a taxonomia da frente A).

---

## 5. O que logar por passo

### 5.1 O que os datasets incluem (e por quê)

- **Sempre:** input do usuário, chamada (nome + argumentos), resultado da ferramenta — é o mínimo de todo dataset da seção 1. Ferramentas disponíveis no turno (`tools`/system prompt) — sem isso a amostra não é reproduzível nem treinável. **[validado — consenso da seção 1]**
- **Observação truncada com método declarado:** ToolBench trunca em 1024 tokens (`--max_observation_length`, método `truncate`). Truncamento sem registro corrompe a amostra silenciosamente. **[validado]** — [ToolBench issue #85](https://github.com/OpenBMB/ToolBench/issues/85). Converge com o achado da frente A: "truncamento silencioso é o pior modo de falha" ([clispec](https://clispec.dev/)).
- **Versão/identidade das ferramentas:** ToolACE guarda a `tool list` por amostra; Gorilla treina com a doc recuperada da versão vigente. **[validado — seção 1]**

### 5.2 O que a observabilidade de agentes padronizou (OpenTelemetry GenAI) **[emergente → validado como convenção CNCF]**

As [convenções semânticas GenAI do OpenTelemetry](https://clickhouse.com/resources/engineering/what-is-ai-agent-observability) definem spans dedicados `invoke_agent` e `execute_tool`, com atributos como `gen_ai.system`, `gen_ai.request.model`, `gen_ai.operation.name` (`chat`, `execute_tool`), e métricas `gen_ai.client.token.usage` (input/output por chamada) e `gen_ai.client.operation.duration`. Spans têm início/fim (timestamps), status (incl. ERROR) e compõem uma trace por requisição. **[validado como convenção, ainda não estável]** — [ClickHouse agent observability](https://clickhouse.com/resources/engineering/what-is-ai-agent-observability), [guia de implementação OTel GenAI](https://hidekazu-konishi.com/entry/opentelemetry_genai_semantic_conventions_guide.html), [nota "5 spans, not stable"](https://genalphai.com/agent-observability-with-opentelemetry-genai-conventions/).

### 5.3 Lista derivada por passo

`[inferência do pesquisador — cada item ancorado nas fontes acima]:`

| Campo | Por quê (lastro) |
|---|---|
| `turno` (índice) + `papel` | estrutura universal dos datasets (§1) |
| `entrada_usuario` / mensagem renderizada que o modelo viu | frente C: "registrar exatamente o que o modelo viu — sem isso a trajetória não é treinável"; OpenAI: logged data como bom exemplo (§1.6) |
| `tools_visiveis` (contratos servidos no turno, com versão) | ToolACE tool list (§1.2); Gorilla doc-aware (§1.4); frente C C4 |
| `chamada` {comando, args} | alvo de supervisão — separada da observação (§3) |
| `saida_cli` {ok, payload ou erro.kind, truncada: bool, metodo} | ToolBench truncamento declarado (§5.1); clispec truncamento in-band |
| `estado_workflow` (FSM antes/depois) | frente B (FSM persistida); Re-TRAC usa estado estruturado como contexto entre trajetórias [arXiv 2602.02486](https://arxiv.org/html/2602.02486v1) |
| `tokens` {prompt, saida_cli} | OTel `gen_ai.client.token.usage`; budget da frente C (§5.2 lá) |
| `timestamp` início/fim, `latencia_ms` | OTel span semantics (§5.2) |
| `exit_code` / `outcome_kind` do comando | taxonomia de erro da frente A; insumo de negativos (§4) |
| `idempotency_key` quando write | frente B §4; permite deduplicar trajetórias retentadas |

**Não logar no corpo treinável:** segredos (nunca via argv — clispec, frente A), dados crus além do necessário (ver §6), raciocínio interno do CLI que não será mostrado ao modelo em produção (senão treina-se dependência de contexto que não existirá). `[inferência do pesquisador]`

---

## 6. Versionamento de schema de log e PII

### 6.1 Versionamento

- **Mudança só aditiva:** a lição da Arcjet (frente A) — "comandos, flags e campos de saída viram contrato uma vez que agentes começam a usá-los" — aplica-se dobrado ao log: o log é o contrato com o futuro pipeline de treino. Campo novo entra; campo existente **nunca** é renomeado/removido/re-tipado sem bump. **[validado como prática — Arcjet](https://blog.arcjet.com/designing-a-cli-for-ai-agents/); `[inferência do pesquisador]` a aplicação ao log.**
- **Versionar o artefato e a linhagem:** DVC é o padrão prático — datasets e modelos versionados junto ao Git, com rastreio "qual dataset produziu qual modelo" e rollback. **[validado como prática]** — [DVC docs](https://doc.dvc.org/example-scenarios/versioning-data-and-models), [comparativo DVC vs Git LFS vs lakeFS](https://aivantage.space/data-model-versioning-on-a-budget-a-deep-dive-into-dvc-vs-git-lfs-vs-lakefs/).
- **Campos de versão no próprio registro:** `log_schema_version` (versão do formato da linha) + versões dos contratos usados no turno (`pedido.criar@v1`) — precedente: `schemaVersion` do `algolia describe` (frente A); frente C já pediu "versionar o contrato para invalidar dados quando a interface mudar". `[inferência do pesquisador, ancorada]`

### 6.2 PII (o log terá dados reais de clientes do Tiny)

- **Enquadramento LGPD:** dado **anonimizado** (art. 5º, III) está **fora do escopo** da lei (art. 12) — mas anonimização exige impossibilidade de identificação por meios razoáveis; **pseudonimização NÃO é anonimização** e continua dado pessoal. Erro comum documentado: "tratar remoção de nome/CPF como anonimização suficiente" — re-identificação por cruzamento (efeito mosaico). **[validado — lei + análise jurídica]** — [LGPD art. 5º III via Trilhante](https://trilhante.com.br/curso/lgpd/aula/conceitos-gerais-2?viewtype=pdf), [ConJur — anonimização](https://www.conjur.com.br/2020-ago-08/cunha-camara-lerner-anonimizacao-dados-pessoais/), [Confidata — erros comuns](https://confidata.com.br/blog/lgpd-comentada-09-dados-sensiveis-anonimizacao).
- **Técnicas documentadas:** masking/encobrimento, supressão, **tokenização com placeholders tipados** (`John Doe → <PESSOA>`), generalização. Presidio (Microsoft, open-source) é a referência de ferramenta para detectar (NER + regex) e anonimizar texto e **dados estruturados (JSON/CSV)**. **[validado]** — [IRE Journals — Presidio](https://www.irejournals.com/formatedpaper/1705652.pdf), [OctaByte — Presidio](https://blog.octabyte.io/posts/development/presidio/presidio-open-source-framework-for-pii-detection-redaction-anonymization/).
- **Estado da arte honesto:** survey de privacidade em LLMs constata que, em escala, a solução preferida continua sendo **regex customizado**; detectores automáticos têm falsos negativos altos (GPT-4 falha em >20% dos docs no Text Anonymization Benchmark). Llama 3 e OLMo documentam uso de Presidio/regex no pré-processamento. **[validado]** — [arXiv 2408.05212, Privacy-Preserving LLMs survey](https://arxiv.org/pdf/2408.05212), [OpenReview — data anonymization](https://openreview.net/notes/edits/attachment?id=Xwy9aGH4hR&name=pdf).
- **Prática de pipeline:** anonimizar **na montagem do dataset, não na coleta** — o log bruto fica local (nunca sai da máquina do cliente); o artefato de treino é um segundo arquivo derivado e anonimizado. Placeholders tipados preservam a estrutura treinável (o modelo aprende "buscar cliente por `<NOME>`", não o nome). `[inferência do pesquisador, ancorada nas práticas acima]`
- **Atenção à frente A:** segredos nunca via argv — se um token de API aparecer em `chamada.args`, ele entra no log. Input hardening do CLI deve incluir redaction de campos marcados `secret` no contrato antes de logar. `[inferência do pesquisador, ancorada em clispec/frente A]`

---

## 7. Formato concreto proposto: schema JSONL do log de trajetória

**Decisões de desenho** (cada uma rastreável acima):

1. **Uma linha JSONL por trajetória completa de tarefa** (não por turno) — conversa por linha é o padrão OpenAI/Glaive/ShareGPT e o que os pipelines consomem; turnos ficam no array `messages`. (§1.6, §1.5)
2. **Dois blocos irmãos:** `messages` (roles system/user/assistant/tool — render direto para treino, masking por papel de graça) e `meta` (outcome, tokens, timestamps, versões — ignorado pelo trainer, essencial para filtro/análise). (§3, §4, §5)
3. **Assistente emite só a chamada** (`tool_calls`, sem prosa de raciocínio) — lastro §2.
4. **Outcomes e falhas logados e rotulados**, nunca filtrados na coleta. (§4)
5. **`log_schema_version` + versão de contrato por turno**; evolução só aditiva. (§6.1)
6. **Log bruto local; anonimização na montagem do dataset.** (§6.2)

**Schema (campos exatos):**

```
trajectory_id        string  uuid da trajetória
log_schema_version   string  "1.0"
task                 string  "pedido.criar"
contract_version     string  "pedido.criar@v1"
cli_version          string
started_at / ended_at  string ISO 8601
messages[]           array   — o bloco treinável
  └ role             "system" | "user" | "assistant" | "tool"
  └ content          string  (user/tool) ou null (assistant com tool_calls)
  └ tool_calls[]     [{id, name, arguments}]   — só em assistant (§1.6)
  └ turn_meta        objeto por turno (não renderizado em treino):
       estado_workflow   string  FSM após o turno (frente B)
       tools_visiveis    [string] contratos servidos no turno
       tokens            {prompt: int, saida_cli: int}
       ts                string ISO 8601
       saida_truncada    bool + metodo
       exit_code         int
       train             bool   default true; false = loss mask (§3 item 6)
meta                 objeto
  outcome  {status: "sucesso"|"falha_terminal"|"abandonado"|"aguardando_hitl",
            verificado: bool, metodo: "read_after_write"|"confirmacao_humana"|"nenhum",
            etapa_falha: {turno: int, kind: string} | null}
  idempotency_keys  [string]
  pii               {contem: bool, campos_sensiveis: [string]}   — guia a anonimização
```

**Exemplo preenchido — trajetória "criar pedido" em 3 passos (uma linha; quebrada aqui só para leitura):**

```json
{
  "trajectory_id": "9f1c2a44-...",
  "log_schema_version": "1.0",
  "task": "pedido.criar",
  "contract_version": "pedido.criar@v1",
  "cli_version": "0.3.0",
  "started_at": "2026-08-11T14:02:11Z",
  "ended_at": "2026-08-11T14:03:02Z",
  "messages": [
    {"role": "system",
     "content": "Você opera o CLI tiny via comandos JSON. Contrato da tarefa: pedido.criar@v1 — resolva o cliente, monte o pedido, confirme com o humano, execute. Uma chamada por turno.",
     "turn_meta": {"tools_visiveis": ["cliente.buscar", "pedido.criar"], "tokens": {"prompt": 210}, "ts": "2026-08-11T14:02:11Z", "train": false}},
    {"role": "user",
     "content": "cria um pedido pra Fabiana: 2 unidades do produto 789",
     "turn_meta": {"ts": "2026-08-11T14:02:11Z", "train": false}},
    {"role": "assistant", "content": null,
     "tool_calls": [{"id": "call_1", "name": "cliente.buscar", "arguments": {"nome": "Fabiana"}}],
     "turn_meta": {"estado_workflow": "resolvendo_cliente", "tokens": {"prompt": 260}, "ts": "2026-08-11T14:02:19Z", "train": true}},
    {"role": "tool",
     "content": "{\"ok\": true, \"candidatos\": [{\"id\": 1042, \"nome\": \"Fabiana Souza\", \"score\": 0.97, \"banda\": \"auto\"}]}",
     "turn_meta": {"saida_truncada": false, "tokens": {"saida_cli": 64}, "exit_code": 0, "ts": "2026-08-11T14:02:20Z", "train": false}},
    {"role": "assistant", "content": null,
     "tool_calls": [{"id": "call_2", "name": "pedido.criar", "arguments": {"cliente_id": 1042, "itens": [{"produto_id": 789, "qtd": 2}], "dry_run": true}}],
     "turn_meta": {"estado_workflow": "aguardando_hitl", "tokens": {"prompt": 380}, "ts": "2026-08-11T14:02:31Z", "train": true}},
    {"role": "tool",
     "content": "{\"ok\": true, \"changed\": false, \"previa\": {\"cliente\": \"Fabiana Souza\", \"total\": 359.80, \"pagamento\": \"boleto 28d (inferido)\"}, \"next_steps\": [\"pedido.criar --confirmar\"]}",
     "turn_meta": {"saida_truncada": false, "tokens": {"saida_cli": 88}, "exit_code": 0, "ts": "2026-08-11T14:02:32Z", "train": false}},
    {"role": "user",
     "content": "confirmado",
     "turn_meta": {"ts": "2026-08-11T14:02:54Z", "train": false}},
    {"role": "assistant", "content": null,
     "tool_calls": [{"id": "call_3", "name": "pedido.criar", "arguments": {"cliente_id": 1042, "itens": [{"produto_id": 789, "qtd": 2}], "confirmar": true}}],
     "turn_meta": {"estado_workflow": "executando", "tokens": {"prompt": 520}, "ts": "2026-08-11T14:02:59Z", "train": true}},
    {"role": "tool",
     "content": "{\"ok\": true, \"changed\": true, \"pedido_id\": 5521, \"read_after_write\": {\"conferido\": true, \"divergencias\": []}}",
     "turn_meta": {"saida_truncada": false, "tokens": {"saida_cli": 70}, "exit_code": 0, "ts": "2026-08-11T14:03:02Z", "train": false}}
  ],
  "meta": {
    "outcome": {"status": "sucesso", "verificado": true, "metodo": "read_after_write", "etapa_falha": null},
    "idempotency_keys": ["pedido.criar:9f1c2a44"],
    "pii": {"contem": true, "campos_sensiveis": ["messages[1].content", "messages[3].content", "messages[5].content"]}
  }
}
```

**Notas sobre o exemplo:** turnos `train: false` em system/user/tool reforçam o masking por papel (redundância explícita para pipelines que não mascaram por papel sozinhos); se o humano corrigisse a chamada do assistente no turno 5, o turno 4 do assistente receberia `train: false` (loss mask à la ToolACE/weight=0) e o turno corrigido entraria como novo `train: true`. A linha `pii` guia a anonimização: `Fabiana Souza → <CLIENTE_NOME>` no artefato de treino. `[inferência do pesquisador — o schema é proposta; cada mecanismo isolado tem lastro nas seções 1–6]`

---

## Implicações para o N2 (candidatas a instrução normativa)

**[N] = normativa já (validada/convergência forte) · [E] = validar em bancada**

**Formato do log**

1. **[N] Log em JSONL, uma trajetória por linha, com `messages[]` em roles `system/user/assistant/tool` e `tool_calls` estruturado no assistente** — interoperável com OpenAI SFT, LLaMA-Factory (ShareGPT), ms-swift, NeMo. Fontes: [OpenAI SFT guide](https://developers.openai.com/api/docs/guides/supervised-fine-tuning), [Glaive v2](https://llmconfigurator.com/en/datasets/glaive-function-calling-v2), [LLaMA-Factory issue #4889](https://github.com/hiyouga/LLaMA-Factory/issues/4889).
2. **[N] Bloco `meta` separado do bloco treinável** — outcome, tokens, timestamps, versões, flags de truncamento vivem fora de `messages`. Fonte: separação registro/render do xLAM e ToolACE ([arXiv 2409.00920](https://arxiv.org/html/2409.00920v1)) + OTel GenAI ([convenções](https://clickhouse.com/resources/engineering/what-is-ai-agent-observability)).
3. **[N] Logar o que o modelo viu, não o template** — prompt renderizado por turno + `tools_visiveis` com versão. Fontes: frente C §6.2; [OpenAI — logged data como bom exemplo](https://developers.openai.com/api/docs/guides/supervised-fine-tuning); ToolACE tool list por amostra.
4. **[N] Assistente treinável emite só a chamada de ferramenta** (sem raciocínio intercalado) para o alvo 0.8B. Fontes: xLAM (answers-only), ToolACE (thinking excluído do treino), TinyAgent (plan format), Octopus v2 — §2. ReAct fica como variante de bancada, não como default.

**Máscaras e filtro**

5. **[N] Masking por papel + flag `train` por turno** — roles já dão masking de observação de graça; `train: false` marca turnos do assistente não supervisionáveis (corrigidos por humano, inconsistentes). Fontes: [Fireworks `weight`](https://docs.fireworks.ai/fine-tuning/fine-tuning-models), [ToolACE loss mask](https://arxiv.org/html/2409.00920v1), [turn-slicing Salesforce](https://www.arxiv.org/pdf/2507.03336v2), [FaithEyes masking](https://arxiv.org/html/2607.28225v1).
6. **[N] Campo `outcome` obrigatório e verificável** em toda trajetória (`status` + `verificado` + `metodo`); logar falhas também — filtro por sucesso acontece na montagem do dataset, e falhas rotuladas viram negativos. Fontes: [FireAct](https://arxiv.org/abs/2310.05915), [APIGen-MT rejection sampling](https://arxiv.org/html/2504.03601v2), [NAT](https://aclanthology.org/2025.naacl-long.378.pdf), [Agent-FLAN](https://arxiv.org/pdf/2403.12881.pdf).
7. **[E] `outcome.verificado` amarrado ao read-after-write do workflow** (verificação mecânica = ground truth à la APIGen-MT). A peça existe na frente B; a amarração ao log precisa de validação no piloto. `[inferência do pesquisador]`

**Campos operacionais**

8. **[N] Truncamento de `saida_cli` sempre declarado** (`saida_truncada: bool` + método) — nunca truncar silenciosamente. Fontes: [ToolBench `--max_observation_length`](https://github.com/OpenBMB/ToolBench/issues/85), clispec (frente A).
9. **[N] Por turno: `tokens {prompt, saida_cli}`, `ts`, `exit_code`, `estado_workflow`** — observabilidade mínima para budget e análise de falha. Fontes: [OTel GenAI token usage](https://clickhouse.com/resources/engineering/what-is-ai-agent-observability), frente B (FSM), frente C (budget de tokens).
10. **[N] `idempotency_keys` por trajetória** — deduplicar retentativas de escrita na montagem do dataset (retries não são amostras novas). Fonte: frente B §4 + §5.3 aqui. `[inferência do pesquisador]`

**Versionamento e PII**

11. **[N] `log_schema_version` na linha + evolução só aditiva do schema**; dataset derivado versionado com linhagem (DVC ou equivalente: qual dataset treinou qual modelo). Fontes: [Arcjet](https://blog.arcjet.com/designing-a-cli-for-ai-agents/), [DVC](https://doc.dvc.org/example-scenarios/versioning-data-and-models).
12. **[N] Log bruto fica local; dataset de treino é artefato derivado anonimizado** com placeholders tipados (`<CLIENTE_NOME>`), nunca pseudonimização disfarçada. Remoção de nome/CPF sozinha não é anonimização (efeito mosaico). Fontes: [LGPD art. 5º III/art. 12](https://trilhante.com.br/curso/lgpd/aula/conceitos-gerais-2?viewtype=pdf), [ConJur](https://www.conjur.com.br/2020-ago-08/cunha-camara-lerner-anonimizacao-dados-pessoais/), [Confidata](https://confidata.com.br/blog/lgpd-comentada-09-dados-sensiveis-anonimizacao), [Presidio](https://www.irejournals.com/formatedpaper/1705652.pdf).
13. **[N] Campos `secret` do contrato são redacted antes do log** (input hardening estendido ao logger). Fonte: clispec via frente A (segredos nunca em argv/transcripts). `[inferência do pesquisador]`
14. **[E] Detecção de PII por regex custom + Presidio-like NER, com auditoria por amostragem** — detectores automáticos têm falsos negativos altos (>20% no benchmark citado); tratar anonimização como processo com taxa de erro medida, não como flag. Fonte: [arXiv 2408.05212](https://arxiv.org/pdf/2408.05212).

**Uso futuro**

15. **[E] Manter no log insumo para renderizar variante ReAct** (o log rico permite re-render; a decisão ReAct vs nativo para 0.8B é candidata natural à bancada da frente J). `[inferência do pesquisador]`
16. **[E] Trajetórias com erro-seguido-de-correção como categoria própria de dado** — NAT/Agent-FLAN sugerem valor de negativos; a eficácia específica para 0.8B é bancada. Fontes: [NAT](https://aclanthology.org/2025.naacl-long.378.pdf), [Agent-FLAN](https://arxiv.org/pdf/2403.12881.pdf).

---

## Lacunas desta pesquisa

- Não encontrei benchmark direto **ReAct vs function-calling nativo em modelo ≤1B** — a recomendação §2 é inferência forte (4 modelos ≤2B convergindo) mas sem A/B publicado. Candidata à bancada (frente J).
- O formato de **trajetória multi-turn do APIGen-MT em nível de campo** (schema exato dos turnos) não está público em detalhe no paper; inferi a estrutura pelas descrições e pelos padrões OpenAI/ShareGPT.
- **Quanto de histórico manter no contexto por turno** (conversa inteira vs resumo de estado — frente C sugere resumo) é decisão que afeta o render do log; sem fonte direta, fica para a bancada.
- Ferramentas de anonimização para **português/BR** (CPF, CNPJ, nomes BR) — Presidio suporta custom recognizers, mas não validei cobertura BR; item de implementação do piloto.
