# Pesquisa C — LLM pequeno (~0.8B) como consumidor do CLI agent-first

**Data:** 2026-08-11 · **Frente:** C (consumo por LLM pequeno) · **Status:** achados para a spec do Núcleo 2

**Pergunta central:** que restrições um consumidor LLM de ~0.8B–1.5B parâmetros impõe ao desenho do CLI agent-first do N2? A meta final do projeto é que esse modelo use o CLI **com perfeição** — então a interface deve ser desenhada para as capacidades medidas desses modelos, não para LLMs de fronteira.

**Legenda de evidência:**
- **[validado]** — paper com benchmark, spec oficial ou prática documentada de player grande.
- **[emergente/prática]** — post técnico, issue, guia de engenharia sem benchmark formal.
- **[inferência do pesquisador]** — conclusão minha derivada dos achados; não consta em fonte.

---

## 1. Modelos ≤2B e tool/function calling: o que a literatura mediu

### 1.1 É viável — desde que a tarefa seja estreita e o formato treinado

- **xLAM-1B-fc-r (1.35B, Salesforce)** atingiu **78.94% de acurácia geral no BFCL**, sendo o único modelo <2B no leaderboard à época, superando GPT-3.5-Turbo e modelos maiores. O irmão de 7B atingiu 88.24% (3º lugar). **[validado]** — [model card xLAM-1b-fc-r](https://huggingface.co/Salesforce/xLAM-1b-fc-r), [paper xLAM](https://arxiv.org/pdf/2409.03215). A família chegou a ocupar posições 1 e 6 do BFCL ([GitHub xLAM](https://github.com/SalesforceAIResearch/xLAM)).
- **O segredo não é o modelo, é o dado e o formato.** O xLAM-1B exige o **prompt format próprio** ("our model works best with our provided prompt format"), com seções delimitadas `[BEGIN OF TASK INSTRUCTION]`, `[BEGIN OF AVAILABLE TOOLS]` etc., e — ponto crucial para nós — um **formato de ferramenta mais conciso que o OpenAI**: o helper `convert_to_xlam_tool` **remove o wrapper JSON Schema** (`type: object`, `properties`) e deixa só `name/description/parameters` por ferramenta. **[validado]** — [model card xLAM-1b-fc-r](https://huggingface.co/Salesforce/xLAM-1b-fc-r).
- **TinyAgent (Berkeley, 1.1B)** fine-tunou TinyLlama-1.1B com dataset curado e **tool retrieval** (recuperar só as ferramentas relevantes para encurtar o prompt) e alcançou/superou GPT-4-Turbo no seu benchmark de function calling, rodando na borda (MacBook, Raspberry-class). **[validado]** — [TinyAgent, arXiv 2409.00608](https://arxiv.org/abs/2409.00608).
- **Octopus v2 (2B, Stanford/Nexa)** relatou superar GPT-4 em acurácia e latência no seu benchmark, usando **tokens especiais dedicados por função** no vocabulário em vez de descrever funções em texto. **[validado, no benchmark dos autores]** — [Octopus v2, arXiv 2404.01744](https://arxiv.org/html/2404.01744v5).
- **ToolACE (8B, Huawei/Team)** mostrou que **diversidade e complexidade do dado sintético de treino** (chamadas paralelas, aninhadas, multi-turn) são o fator dominante de acurácia. **[validado]** — [ToolACE, arXiv 2409.00920](https://arxiv.org/html/2409.00920v1).
- **Qwen:** Qwen2-0.5B e 1.5B foram **treinados com dados de tool calling** (confirmado por maintainer do Ollama) **[emergente/prática]** — [ollama issue #6007](https://github.com/ollama/ollama/issues/6007). A doc oficial do Qwen3 recomenda o **formato Hermes** (`<tool_call>` JSON) e descreve ferramentas **em JSON Schema no prompt de sistema**. **[validado]** — [Qwen function calling guide](https://qwen.readthedocs.io/en/latest/framework/function_call.html).

### 1.2 Onde os modelos pequenos quebram

- **Chamadas paralelas:** observação prática no BFCL de que o **xLAM-1b-fc-r só consegue gerar uma única chamada por turno**, falhando na categoria `parallel`, com diferença significativa para o 7B. **[emergente/prática]** — [análise GitCode](https://blog.gitcode.com/f5a468ae02f076f90eded7b063a345b9.html). A doc do Qwen reforça: templates complexos que dependem mais do modelo "seguir o protocolo" quebram mais; "in production code, be prepared that if it breaks, countermeasures or rectifications are in place". **[validado como recomendação oficial]** — [Qwen function calling guide](https://qwen.readthedocs.io/en/latest/framework/function_call.html).
- **Catálogo grande de ferramentas e respostas longas:** no **LongFuncEval** (IBM), o desempenho em function calling **cai 7–85% conforme o número de ferramentas cresce**, **7–91% conforme o comprimento das respostas das ferramentas cresce**, e **13–40% em conversas multi-turn mais longas**. **[validado]** — [LongFuncEval, arXiv 2505.10570](https://arxiv.org/abs/2505.10570).
- **Contexto efetivo ≪ contexto anunciado:** RULER mostra que o comprimento de contexto efetivo dos modelos fica muito abaixo do máximo anunciado, com degradação dependente de tarefa; Lost-in-the-Middle documenta viés posicional (informação no meio do contexto se perde). **[validado]** — [RULER, arXiv 2404.06654](https://arxiv.org/abs/2404.06654) e [Liu et al., arXiv 2307.03172](https://arxiv.org/abs/2307.03172), ambos revisados em [arXiv 2604.15732](https://arxiv.org/html/2604.15732v1). Efeito confirmado mesmo com retrieval perfeito: **o comprimento sozinho degrada** — [arXiv 2510.05381](https://arxiv.org/html/2510.05381v1).

### 1.3 Síntese para o desenho

O consenso da literatura: **modelo pequeno funciona quando (a) o conjunto de ferramentas visíveis é pequeno e relevante, (b) o formato de saída é único e treinado, (c) o prompt é curto e denso, (d) decisões complexas foram pré-digeridas fora do modelo.** O xLAM explicitamente comprime a descrição de ferramentas; o TinyAgent recupera ferramentas por relevância; o Octopus v2 elimina descrição textual. **[inferência do pesquisador]:** o CLI agent-first deve operar como o "estreitador" — o modelo nunca vê a API inteira, só o contrato da tarefa atual.

---

## 2. Constrained/grammar decoding: forçar saída válida

### 2.1 O que existe e o que foi medido

O estudo mais relevante é o **JSONSchemaBench** (EPFL/Microsoft, 10K schemas reais, 6 engines: Guidance, Outlines, llama.cpp/GBNF, XGrammar, OpenAI, Gemini), avaliando inclusive com **Llama-3.2-1B** como modelo gerador. **[validado]** — [arXiv 2501.10868](https://arxiv.org/html/2501.10868v1). Achados:

- **Constrained decoding acelera a geração em ~50%** vs. não-constrita (o motor pula passos cuja continuação é única) e **melhora a acurácia downstream em até ~3–4%** — não degrada, mesmo em tarefas com pouca estrutura (GSM8K).
- **"LM-only" (sem constraint) não é confiável**: cobertura aceitável em schemas fáceis/médios, mas queda significativa em schemas difíceis (GitHub Hard, Schema Store) e a menor taxa de conformidade entre todos.
- **As engines diferem muito em cobertura** (o melhor cobre ~2× os schemas do pior). Guidance lidera cobertura e conformidade; llama.cpp/GBNF vence em 2 datasets; OpenAI/Gemini adotam estratégia conservadora (poucas features, alta conformidade).
- **Features que quebram engines**: no Outlines, `minItems`/`maxItems`, `enum` e arrays levam de 40s a 10min para compilar (timeouts); XGrammar minimiza erros de compilação mas é a mais **under-constrained** (deixa passar instância inválida — delega responsabilidade ao modelo).
- **XGrammar-2** (2026) adiciona **tag-triggered structure switching** — mudança dinâmica de gramática por tag durante a geração, desenhado exatamente para tool calling de agentes, com overhead ~zero. **[validado]** — [arXiv 2601.04426](https://arxiv.org/abs/2601.04426); XGrammar original: [arXiv 2411.15100](https://arxiv.org/pdf/2411.15100).
- **GBNF (llama.cpp)** é o formato de gramática do runtime local dominante para modelos pequenos; converte-se JSON Schema → GBNF. **[validado como runtime]** — [llama.cpp](https://github.com/ggerganov/llama.cpp); visão geral prática: [Heidloff, structured output](https://heidloff.net/article/llm-structured-output/). Há casos documentados de incompatibilidade entre GBNF e formatos com tokens de controle (Harmony/gpt-oss) — gramática pode bloquear tokens especiais e corromper a saída. **[emergente/prática]** — [LM Studio bug #1555](https://github.com/lmstudio-ai/lmstudio-bug-tracker/issues/1555).

### 2.2 Implicação arquitetural

**Constraint garante estrutura, não semântica** — a conformidade sintática é garantida, mas o valor dentro dos campos continua responsabilidade do modelo ("Does constrained generation guarantee semantic correctness? No."). **[validado]** — [arXiv 2501.10868](https://arxiv.org/html/2501.10868v1) e [Outlines FAQ, OSS AI Hub](https://ossaihub.com/code/outlines-grammar-constrained) **[emergente/prática]**.

**[inferência do pesquisador]:** a divisão de trabalho ótima para 0.8B é: gramática (GBNF/JSON Schema enforcement) cuida de *sintaxe*; o CLI cuida de *semântica* (entity resolution, defaults inferidos, validação de negócio); o modelo só escolhe e preenche valores curtos. Isso realinha o N2 inteiro: o contrato da tarefa deve ser **compilável em gramática**.

---

## 3. Desenho de schema para modelo pequeno: limites práticos

### 3.1 Complexidade de schema medida

- O JSONSchemaBench classifica schemas reais por número de campos: **trivial <10, easy 10–30, medium 30–100, hard 100–500, ultra >500**. Os experimentos excluíram `trivial` (fácil demais) e `ultra` (difícil demais) — ou seja, a fronteira útil medida fica entre **10 e 500 campos**, e a degradação começa a aparecer já em "hard". **[validado]** — [arXiv 2501.10868, Appendix A](https://arxiv.org/html/2501.10868v1).
- **ExtractBench** mediu diretamente o efeito de schema grande: schema de **369 campos → 0% de validade**; e mesmo com saída válida, **modo estruturado derrubou a acurácia de extração do GPT-5 de 86.9% para 70.0%** em documentos complexos — a manutenção do estado da gramática "compete com a capacidade do modelo de atender ao conteúdo". **[validado]** — [ExtractBench, ar5iv 2602.12247](https://ar5iv.labs.arxiv.org/html/2602.12247).
- O **Structured Output Benchmark (SOB)** mede acurácia **por campo** (não só conformidade) e varia profundidade de aninhamento como dimensão de complexidade. **[validado]** — [arXiv 2604.25359](https://arxiv.org/html/2604.25359v1).
- Guia prático do Outlines: o número de estados da FSM cresce ~exponencialmente com **profundidade de aninhamento e cardinalidade de enums**; schema plano com 10 campos e enums de 4 valores compila em <500ms (~5k estados); 3 níveis de aninhamento + arrays → 50k–200k estados, 3–8s; `anyOf`/`oneOf` multiplicam estados por branch; **sweet spot ~10k estados**; para schemas complexos, recomenda **dividir em dois geradores sequenciais** (top-level primeiro, aninhado depois). **[emergente/prática]** — [OSS AI Hub, Outlines FAQ](https://ossaihub.com/code/outlines-grammar-constrained).

### 3.2 Regras práticas derivadas

Das fontes acima, extraem-se limites defensáveis para o consumidor 0.8B **[inferência do pesquisador, exceto onde indicado]**:

- **Campos por comando:** mirar a faixa "easy" do JSONSchemaBench — **≤10–30 campos**, idealmente ≤10 na superfície que o modelo preenche (o resto o CLI resolve via `default_source`).
- **Aninhamento:** ≤2 níveis de objeto no payload que o modelo escreve; listas de itens (ex.: itens do pedido) são aceitáveis como array plano de objetos rasos.
- **Enums:** curtos (ordem de 2–10 valores). Enum longo → trocar por **comando de resolução** (`forma-pagamento listar` devolve opções numeradas) em vez de enumerar no schema.
- **Evitar `anyOf`/`oneOf`** no schema de entrada: multiplicam estados da gramática e confundem modelo pequeno; preferir campos opcionais com semântica independente.
- **Descrições:** curtas e orientadas a formato ("The city and state, e.g. San Francisco, New York"), no estilo dos exemplos xLAM/Qwen **[validado como prática dos modelos treinados]** — [model card xLAM](https://huggingface.co/Salesforce/xLAM-1b-fc-r), [Qwen guide](https://qwen.readthedocs.io/en/latest/framework/function_call.html).

---

## 4. Recuperação de erro por modelo pequeno

### 4.1 O que a literatura diz — cenário pessimista importante

- **"Large Language Models Cannot Self-Correct Reasoning Yet"** (Google DeepMind, ICLR 2024): sem feedback externo, a autocorreção intrínseca **não funciona e pode piorar** a resposta. **[validado]** — [arXiv 2310.01798](https://arxiv.org/abs/2310.01798).
- **Pior para SLMs:** "More Yap Less Meaning" (GEM 2026) testou autocorreção em SLMs **com a resposta correta injetada como hint** — ganho de apenas **4.4 pontos percentuais**; hints mais longos correlacionam com respostas finais **piores**. Ou seja: mesmo dizendo ao modelo pequeno o que está errado, ele quase não se recupera. **[validado]** — [arXiv 2606.08471](https://arxiv.org/abs/2606.08471).
- **O que funciona é feedback externo estruturado, não reflexão:** CRITIC mostra autocorreção efetiva quando há **crítica interativa via ferramenta** (o ambiente valida e devolve sinal). **[validado]** — [CRITIC, arXiv 2305.11738](https://arxiv.org/abs/2305.11738). O padrão prático consagrado (Aider) é o **reflection loop**: falha → erro estruturado rico (o que falhou, onde, "did you mean?") → retry automático até 3×. **[emergente/prática]** — [hermes-agent issue #536](https://github.com/NousResearch/hermes-agent/issues/536). Guia educacional reforça: retry sem informação nova reproduz o mesmo erro; a mensagem precisa dizer **qual campo, qual constraint, qual tipo errado**. **[emergente/prática]** — [AI Skill Certs, retry with error feedback](https://aiskillcerts.com/concepts/prompt-engineering/retry-with-error-feedback-pattern).

### 4.2 Consequência para o formato de erro do CLI

Combinando 4.1: **o modelo pequeno não vai raciocinar sobre o erro — ele vai, na melhor hipótese, reagir a um erro curto, preciso e acionável.** **[inferência do pesquisador]:** o formato de erro do CLI deve ser máquina-legível e autocontido, carregando a correção, não a explicação:

```json
{
  "ok": false,
  "erro": {
    "codigo": "CAMPO_INVALIDO",
    "campo": "itens[0].qtd",
    "esperado": "inteiro > 0",
    "recebido": "quinhentas",
    "sugestao": 500
  },
  "retentar_com": { "comando": "pedido.criar", "corrigir": ["itens[0].qtd"] }
}
```

E a **primeira linha de defesa não é o erro, é a gramática** (seção 2): campo `enum` errado nem deveria ser gerável. Erro estruturado é o segundo nível; o terceiro é **HITL**, não mais retry — dado que retry com modelo pequeno tem retorno medido baixo (4.4pp). **[inferência do pesquisador]**

---

## 5. Token budget: quanto contexto um fluxo CLI pode consumir

### 5.1 Medidas relevantes

- LongFuncEval (seção 1.2): degradação de **7–85% com mais ferramentas**, **7–91% com respostas de ferramenta mais longas**, **13–40% com conversas mais longas**. **[validado]** — [arXiv 2505.10570](https://arxiv.org/abs/2505.10570).
- Contexto efetivo ≪ anunciado (RULER, Lost-in-the-Middle, "Context Length Alone Hurts"). **[validado]** — [arXiv 2404.06654](https://arxiv.org/abs/2404.06654), [arXiv 2307.03172](https://arxiv.org/abs/2307.03172), [arXiv 2510.05381](https://arxiv.org/html/2510.05381v1).
- xLAM-1b-fc-r tem contexto de **16k tokens**; os modelos de referência da classe (Qwen2.5-0.5B: 32k) anunciam muito, mas efetivo é menor. **[validado para xLAM]** — [model card](https://huggingface.co/Salesforce/xLAM-1b-fc-r).
- TinyAgent introduziu **tool retrieval explicitamente para reduzir o comprimento do prompt** — sinal de que o gargalo era o prompt, não o modelo. **[validado]** — [arXiv 2409.00608](https://arxiv.org/abs/2409.00608).

### 5.2 Orçamento derivado

Não encontrei fonte que prescreva um número de tokens para "fluxo CLI com folga" — o número abaixo é **[inferência do pesquisador]**, derivada de: (a) contexto efetivo de poucos milhares de tokens para tarefas com raciocínio sobre todo o input; (b) degradação medida com respostas longas de ferramentas; (c) fluxo multi-turn somando histórico.

- **Saída de cada comando do CLI: alvo ≤200–500 tokens** (~1–2 telas de JSON). Respostas grandes (lista de clientes, histórico) devem vir **paginadas/filtradas** com resumo + ponteiros (`total: 47, mostrando: 5, ref: ...`).
- **Ferramentas visíveis por turno: 1–5** (a tarefa atual + comandos de resolução dela). LongFuncEval mostra queda já na casa das dezenas de ferramentas; com 0.8B, assumir sensibilidade muito maior. **[inferência do pesquisador a partir de arXiv 2505.10570]**
- **Prompt total por turno (sistema + contrato + few-shot + histórico): alvo ≤2–4k tokens** para operar com folga em modelo de 8–16k efetivos, deixando margem para a saída. **[inferência do pesquisador]**
- **Histórico deve ser comprimível**: o estado do workflow (FSM do parecer) vive **no CLI/arquivo**, não no contexto do modelo — o modelo recebe um resumo de estado por turno, não a conversa inteira. **[inferência do pesquisador]**

---

## 6. Saída do CLI como dado de fine-tuning: que trajetória logar desde já

### 6.1 O que a literatura de agent fine-tuning usa

- **FireAct**: fine-tuning com **trajetórias de agente unificadas no formato ReAct** (thought → action → observation), geradas por modelo forte e usadas para treinar modelos menores, com ganhos substanciais. **[validado]** — [arXiv 2310.05915](https://arxiv.org/pdf/2310.05915).
- **AgentOhana/xLAM-v0.1**: padronização e agregação de datasets de trajetórias heterogêneas num formato único para treinar modelos de ação. **[validado]** — citado e resumido em [survey arXiv 2503.02197](https://arxiv.org/pdf/2503.02197).
- **Formato do dataset xLAM**: 60k entradas com `query` (linguagem natural), `tools` (descritores de API: name/description/parameter schema), `answers` (lista de chamadas nome+argumentos). **[validado]** — [Emergent Mind, xLAM dataset](https://www.emergentmind.com/topics/salesforce-xlam-function-calling-dataset).
- **Observation masking**: ao treinar em trajetórias, **mascarar (não computar loss sobre) as observações do ambiente** para não propagar ruído — prática documentada em SFT agêntico recente. **[validado]** — [OpenReview VcT9KJeB89](https://openreview.net/pdf?id=VcT9KJeB89).
- A doc do Qwen fecha o ciclo: "the ultimate solution is fine-tuning using your own data" quando o template não basta. **[validado como recomendação oficial]** — [Qwen guide](https://qwen.readthedocs.io/en/latest/framework/function_call.html).

### 6.2 O que logar desde já

**[inferência do pesquisador, ancorada nas fontes acima]:** cada execução do CLI deveria registrar uma trajetória JSONL com, por turno:

```json
{
  "turno": 3,
  "estado_workflow": "resolvendo",
  "prompt_visivel": {"sistema": "...", "contrato": "pedido.criar@v1", "entrada_usuario": "..."},
  "chamada_modelo": {"comando": "cliente.buscar", "args": {"nome": "Fabiana"}},
  "saida_cli": {"ok": true, "candidatos": [...]},
  "saida_cli_tokens": 180,
  "resultado_final_tarefa": null
}
```

Requisitos: (a) **registrar exatamente o que o modelo viu** (prompt renderizado, não template) — sem isso a trajetória não é treinável; (b) separar `chamada_modelo` (supervisionável) de `saida_cli` (mascarável, observation masking); (c) guardar o **veredito final da tarefa** para filtrar trajetórias bem-sucedidas (FireAct/AgentBank filtram por sucesso); (d) versionar o contrato (`pedido.criar@v1`) para invalidar dados quando a interface mudar.

---

## 7. Few-shot dentro do `--help`: funciona? quantos exemplos cabem?

- **Few-shot funciona e muito para tool calling**, inclusive em modelo pequeno: nos experimentos da LangChain, Claude 3 Sonnet foi de **16% (zero-shot) para 52% com 3 exemplos semanticamente similares**; Claude 3 **Haiku** (o menor da família) foi de **11% para 75% com apenas 3 exemplos** — equiparando-se a zero-shot de modelos muito maiores. **[validado]** — [LangChain blog](https://www.langchain.com/blog/few-shot-prompting-to-improve-tool-calling-performance).
- **k=3 ≈ k=9/13**: retorno decrescente rápido; 3 exemplos bem escolhidos empatam ou vencem o conjunto inteiro. Exemplos **como mensagens** (turnos user/assistant separados) batem exemplos **como string no system prompt**. Seleção por **similaridade semântica** com a consulta atual > conjunto fixo. **[validado]** — mesma fonte.
- Em trajetórias agênticas, exemplos que incluem **um erro seguido de correção** foram usados na construção do dataset — pergunta aberta dos autores é se trajetórias com correção superam as limpas como few-shot. **[validado como prática; eficácia comparativa em aberto]** — mesma fonte.

**[inferência do pesquisador]:** para o CLI, isso se traduz em: cada comando expõe **2–3 exemplos curtos de uso** (entrada → JSON de args → resumo da saída), servidos por `comando --examples` ou embutidos no `--help` **compacto**; o runtime do agente injeta esses exemplos **como mensagens**, não como prosa no system prompt. Dado o orçamento da seção 5, cada exemplo deve custar ≤100–200 tokens — exemplo longo de `--help` tradicional (prosa) é anti-padrão aqui.

---

## Implicações para o N2 (candidatas a instrução normativa)

Lista para a spec do Núcleo 2 deliberar. Cada item indica a evidência que o sustenta.

**Contrato e schema (C1–C5)**

- **C1.** Todo contrato de tarefa deve ser **compilável em gramática** (JSON Schema subconjunto seguro: sem `anyOf`/`oneOf`, sem regex exóticos; testar compilação GBNF no linter do contrato). Fonte: JSONSchemaBench (cobertura varia 2× entre engines; features como `minItems`/enums grandes quebram engines) [arXiv 2501.10868](https://arxiv.org/html/2501.10868v1).
- **C2.** Superfície que o modelo preenche: **≤10 campos, ≤2 níveis de aninhamento, enums de 2–10 valores, descrições de uma linha com exemplo de formato**. O que exceder vira comando de resolução ou `default_source`. Fontes: faixas easy/trivial do JSONSchemaBench; ExtractBench (369 campos → 0%) [ar5iv 2602.12247](https://ar5iv.labs.arxiv.org/html/2602.12247); estilo xLAM/Qwen.
- **C3.** O CLI deve servir o contrato em **dois formatos**: JSON Schema completo (para grammar decoding) e **formato compacto estilo xLAM** (sem wrapper `properties`) para prompt. Fonte: [model card xLAM](https://huggingface.co/Salesforce/xLAM-1b-fc-r) — o formato compacto é o que o modelo de 1B consome melhor.
- **C4.** **Nunca expor o catálogo inteiro de comandos ao modelo**: por turno, o contrato da tarefa atual + seus comandos de resolução (≤5). Fonte: LongFuncEval (queda 7–85% com nº de ferramentas) [arXiv 2505.10570](https://arxiv.org/abs/2505.10570); tool retrieval do TinyAgent [arXiv 2409.00608](https://arxiv.org/abs/2409.00608).
- **C5.** **Uma chamada por turno**: não exigir chamadas paralelas do modelo; o workflow serializa. Fonte: fraqueza medida do xLAM-1B em `parallel` [emergente: GitCode](https://blog.gitcode.com/f5a468ae02f076f90eded7b063a345b9.html).

**Saída e erro (S1–S3)**

- **S1.** Saída de comando: **JSON compacto ≤200–500 tokens**, paginado com resumo + ponteiros quando grande; sem prosa misturada. Fonte: LongFuncEval (queda 7–91% com respostas longas). `[inferência do pesquisador]` no número específico.
- **S2.** Erro: objeto máquina-legível com `codigo/campo/esperado/recebido/sugestao` e bloco `retentar_com`; **máximo ~2 retries automáticos**, depois HITL — autocorreção de SLM tem retorno medido de 4.4pp mesmo com a resposta dada. Fontes: [arXiv 2606.08471](https://arxiv.org/abs/2606.08471), [arXiv 2310.01798](https://arxiv.org/abs/2310.01798), padrão Aider [hermes-agent#536](https://github.com/NousResearch/hermes-agent/issues/536). `[inferência do pesquisador]` no formato exato.
- **S3.** Estado do workflow vive **no CLI (arquivo), não no contexto**: o modelo recebe resumo de estado por turno. Fonte: degradação multi-turn 13–40% (LongFuncEval) + Lost-in-the-Middle. `[inferência do pesquisador]`

**Ajuda e exemplos (H1)**

- **H1.** Cada comando tem **2–3 exemplos few-shot curtos (≤100–200 tokens cada)** servidos de forma estruturada (`--examples`), para o runtime injetar **como mensagens**; cobrir o caso feliz + 1 caso de correção de erro. Fonte: [LangChain few-shot](https://www.langchain.com/blog/few-shot-prompting-to-improve-tool-calling-performance) (Haiku 11%→75% com 3 exemplos; k=3 ≈ k=13; mensagens > strings).

**Observabilidade para fine-tuning (T1)**

- **T1.** Logar trajetória JSONL por turno: prompt renderizado, chamada, saída do CLI, contagem de tokens, veredito final da tarefa, versão do contrato. Separar supervisionável (chamada) de mascarável (observação). Fontes: FireAct [arXiv 2310.05915](https://arxiv.org/pdf/2310.05915), AgentOhana [arXiv 2503.02197](https://arxiv.org/pdf/2503.02197), observation masking [OpenReview VcT9KJeB89](https://openreview.net/pdf?id=VcT9KJeB89). `[inferência do pesquisador]` no schema exato do log.

**Princípio guarda-chuva (P1)**

- **P1.** A divisão de trabalho com o 0.8B é: **gramática garante sintaxe, CLI garante semântica, modelo só escolhe e preenche**. Tudo que exigir raciocínio (match de entidade, inferência de default, decisão de risco) é pré-computado ou delegado a HITL — nunca pedido como raciocínio livre ao modelo. Fontes: seção 2.2 (constraint ≠ semântica) + seção 4.1 (SLMs não se autocorrigem). `[inferência do pesquisador]` como formulação; os dois componentes são validados.

---

## Lacunas desta pesquisa

- Não encontrei benchmark público de **Qwen2.5-0.5B/1.5B em function calling** com números (só confirmação de treino com tool calling). BFCL V4 pode ter dados novos — verificar [leaderboard](https://gorilla.cs.berkeley.edu/leaderboard.html) antes da bancada.
- Os limites de tokens da seção 5.2 são inferência, não medida — candidatos naturais a validação na bancada do N3.
- Eficácia comparativa de few-shot **com correção de erro** vs. só casos felizes está em aberto na própria fonte (LangChain).
