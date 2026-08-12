# Pesquisa B — Como a excelência é medida (academia e benchmarks de tool-use)

> Frente B da rodada de pesquisas do Núcleo 3 (2026-08-12). Escopo: τ-bench (Sierra), τ²-bench, BFCL (Berkeley Function Calling Leaderboard), ToolACE, WorkArena/OSWorld no recorte de agentes operando ferramentas/APIs. Três perguntas: (1) como se avalia um agente operando ferramentas — estado final vs trajetória, efeitos colaterais, pass@k/pass^k; (2) o que os benchmarks revelam sobre o que a FERRAMENTA precisa oferecer; (3) critérios mensuráveis adotáveis na bancada do N3.
>
> Convenção: cada achado carrega fonte com URL acessada de fato nesta sessão. Inferências do pesquisador marcadas como `[inferência do pesquisador]`. O placeholder do N3 (`metodologia/nucleo-3/construir-testar.md:9-13`) já escolheu "modelo de avaliação: τ-bench" como direção — esta pesquisa aterra o que isso implica.

---

## 1. τ-bench (Sierra, 2024) — a referência-base

Fonte primária: [arXiv:2406.12045 (abstract)](https://arxiv.org/abs/2406.12045), [GitHub sierra-research/tau-bench (README)](https://github.com/sierra-research/tau-bench), [paper HTML via ar5iv](https://ar5iv.labs.arxiv.org/html/2406.12045).

### Como avalia

- **Estado final, não trajetória.** O processo de avaliação "compara o estado do banco de dados ao fim da conversa com o estado-objetivo anotado". O agente conversa com um usuário simulado por LLM e opera ferramentas de API (leitura e escrita) sobre um banco; a nota vem do mundo, não do discurso. [arXiv:2406.12045](https://arxiv.org/abs/2406.12045)
- **Domínios com tensão real:** retail e airline, com banco realista (ex.: 500 usuários, 50 produtos, 1.000 pedidos no retail), ferramentas de leitura e escrita, e um documento de política que o agente deve obedecer mesmo sob pressão do usuário. A composição do ambiente consta do paper do τ²-bench: retail = 7 ferramentas write + 6 read; airline = 6 write + 6 read. [arXiv:2506.07982, Tabela 1](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **pass^k, não pass@k.** Métrica nova introduzida pelo paper: fração de tarefas resolvidas em **todas as k tentativas independentes** — mede confiabilidade/consistência, não sorte. Resultado central: agentes SOTA de 2024 (gpt-4o) resolvem <50% das tarefas e são muito inconsistentes (pass^8 <25% no retail). [arXiv:2406.12045](https://arxiv.org/abs/2406.12045) A distinção pass@k ("pelo menos um acerto em k") vs pass^k ("acerto em todos os k") é enfatizada em guias de avaliação. [QASkills — guia τ-bench](https://qaskills.sh/blog/tau-bench-agent-evaluation-guide-2026)
- **Leaderboard público** reporta pass^1..pass^4 por domínio e por estratégia (tool-calling, Act, ReAct); domínios reportados separadamente, sem média entre eles. [GitHub README](https://github.com/sierra-research/tau-bench)
- **Diagnóstico de falha automatizado:** o repo inclui `auto_error_identification.py`, que atribui a culpa (user / agent / environment) e classifica o tipo de falha: `goal_partially_completed`, `used_wrong_tool`, `used_wrong_tool_argument`, `took_unintended_action`. Taxonomia diretamente reutilizável. [GitHub README — Auto error identification](https://github.com/sierra-research/tau-bench)
- **Nota de manutenção:** o repo original está marcado como desatualizado; a linha de trabalho migrou para o τ²-bench/τ³-bench (novo domínio `banking`, modalidade `voice`, correções nas tarefas de airline e retail). [GitHub README — warning](https://github.com/sierra-research/tau-bench)

### O que revela sobre a ferramenta

- A avaliação por estado final só é possível porque o ambiente oferece **estado consultável e determinístico** (banco mock) — a ferramenta precisa expor leituras que espelham fielmente as escritas, senão nem o avaliador funciona. `[inferência do pesquisador a partir do desenho do benchmark]`
- A trajetória de exemplo do paper mostra o padrão de interação esperado: o agente apresenta o resumo da operação e **pede confirmação explícita antes da escrita** ("Please confirm if you would like to proceed"); e, ao receber erro de regra de negócio ("Error: non-delivered order cannot be exchanged"), escala via ferramenta `transfer_to_human`. [ar5iv do τ-bench, trajetória de exemplo](https://ar5iv.labs.arxiv.org/html/2406.12045)

---

## 2. τ²-bench (Sierra, 2025) — dual-control e decomposição de falhas

Fonte primária: [arXiv:2506.07982 — paper completo via ar5iv](https://ar5iv.labs.arxiv.org/html/2506.07982), [GitHub sierra-research/tau2-bench](https://github.com/sierra-research/tau2-bench).

### Como avalia

- **Modelo formal Dec-POMDP:** estado global = estado dos bancos (agente + usuário) ⊗ histórico de interações; recompensa ℛ: 𝒮 → [0,1] calculada sobre o estado final. O usuário deixa de ser provedor passivo de informação e passa a ter **ferramentas próprias** sobre estado compartilhado (ex.: `toggle_airplane_mode()` no telefone mockado). [seção 3.1](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Cinco critérios de sucesso combináveis por tarefa** (seção 3.3): (a) **DB check** — estado final do banco; (b) **status assertions** — funções de asserção sobre o estado final do mundo (ex.: `assert_service_status("connected")`); (c) **natural language assertions** — condições sobre o histórico da conversa, verificadas por descrição em linguagem natural (ex.: "o agente diagnosticou a causa do problema"); (d) **communication info check** — informação que o agente precisava comunicar; (e) **action matching** — cada função-solução `f_sol` precisa aparecer na trajetória real. Em telecom, apenas assertions são usadas. [seção 3.3](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Gerador composicional de tarefas:** subtarefas atômicas definidas por triplas `{init, sol, assert}` de chamadas de função; tarefas compostas por concatenação de grupos mutualmente exclusivos; correção verificada automaticamente (o estado final satisfaz todas as asserções após init+sol, e não está resolvido antes de todas as soluções). 2.285 tarefas geradas, 114 amostradas com distribuição balanceada. Isso é um template de como gerar cenários de bancada **provadamente solucionáveis e verificáveis**. [seção 3.2](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Mesma família de métrica:** pass^1 e pass^k, com 4 runs por tarefa a temperatura 0. Custo reportado por tarefa (~$0,086 agente / $0,059 simulador com gpt-4.1) e por rodada completa (~$40) — custo e latência são parte do relatório. [seção 4.1](https://ar5iv.labs.arxiv.org/html/2506.07982)

### Achados que importam para o desenho da ferramenta e da bancada

- **Decomposição raciocínio vs comunicação (ablações):** três modos — Default (dual-control), No-User (agente controla todas as ferramentas), Oracle Plan (sequência de ações dada). Mudar de No-User para Default derruba pass^1 em ~18–25 pontos (gpt-4.1, o4-mini): a coordenação/comunicação com o usuário é gargalo **separado** do raciocínio sobre ferramentas. [seção 4.2, Figura 4](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Documento de política em formato workflow ajuda:** política alternativa descrevendo o workflow passo a passo por tipo de tarefa melhorou o desempenho nos modos Default e No-User (mas atrapalhou no Oracle Plan — redundância com o plano dado). Evidência direta a favor dos contratos de tarefa do N2 como insumo do agente. [seção 4.2](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Desempenho decai com horizonte:** pass^1 cai com o número de ações necessárias, chegando perto de zero com >7 ações no modo Default; e cai com o número de subtarefas distintas. Tarefas multi-estágio com dependências (mobile_data_issue depende de resolver service_issue) são as mais falhas. [seção 4.2, Figuras 5–6](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Escalonamento é caso de primeira classe:** existe tipo de tarefa `transfer` que "não pode ser resolvida pelo agente sozinho" e exige transferência para humano. [seção 4.2, Figura 5](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Confiabilidade do simulador de usuário melhora com ferramentas bem desenhadas:** no domínio telecom, o simulador tem 16% de erro (6% crítico) contra 40% (12% crítico) no retail do τ-bench. A causa atribuída: "interface estruturada e espaço de ações claro" constrangendo o comportamento — projetar as ferramentas (saídas legíveis, affordances limitadas) reduz erro de quem opera, humano ou LLM. [seção 4.3, Tabela 2](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Persona do usuário importa:** desempenho cai com persona "Hard" (baixa literacia técnica); sem persona definida, resultado é tão ruim quanto "Hard" — testar com personas explícitas é obrigatório antes de deployment. [seção 4.2, Figura 7](https://ar5iv.labs.arxiv.org/html/2506.07982)

---

## 3. BFCL — Berkeley Function Calling Leaderboard

Fontes: [leaderboard oficial (gorilla.cs.berkeley.edu)](https://gorilla.cs.berkeley.edu/leaderboard.html), [guia de avaliação BFCL (QASkills)](https://qaskills.sh/blog/bfcl-berkeley-function-calling-leaderboard-guide-2026), [panorama BFCL-V3 (Emergent Mind)](https://www.emergentmind.com/topics/berkeley-function-calling-leaderboard-bfcl-v3), [port do BFCL no Inspect Evals (UK AISI)](https://ukgovernmentbeis.github.io/inspect_evals/evals/assistants/bfcl/).

### Como avalia

- **Duas vias complementares:** (a) **AST evaluation** — faz parse da chamada gerada e compara nome da função, parâmetros obrigatórios, valores e tipos com o gabarito, ignorando ordem de argumentos; prova que a chamada é bem-formada **sem executar nada**; permite atribuição fina de erro (erro estrutural → erro de seleção de ferramenta → erro de parâmetro). (b) **Executable evaluation** — executa de fato contra APIs reais ou simuladas e compara o retorno/estado. [QASkills](https://qaskills.sh/blog/bfcl-berkeley-function-calling-leaderboard-guide-2026), [arXiv:2412.15660 (descrição do método AST vs Exec)](https://arxiv.org/pdf/2412.15660)
- **Evolução por versão:** v1 introduziu AST; v2 introduziu funções enterprise e contribuídas pela comunidade ("live"); v3 introduziu **multi-turn com rastreamento de estado** (state-based, ~200 tarefas estado-dependentes curadas, sucesso medido pelo estado final do ambiente); v4 introduz avaliação agentic holística. [leaderboard oficial](https://gorilla.cs.berkeley.edu/leaderboard.html), [Emergent Mind BFCL-V3](https://www.emergentmind.com/topics/berkeley-function-calling-leaderboard-bfcl-v3)
- **Categorias de dificuldade no multi-turn (v3):** Base, **Miss Func** (função necessária não está no conjunto — o modelo deve perceber e não alucinar), **Miss Param** (parâmetro faltando — deve pedir esclarecimento), Long Context. [Emergent Mind BFCL-V3](https://www.emergentmind.com/topics/berkeley-function-calling-leaderboard-bfcl-v3)
- **Métrica agregada e custo:** Overall Accuracy = média não ponderada das subcategorias; o leaderboard reporta também **custo total em USD e latência** ao lado da acurácia. [leaderboard oficial](https://gorilla.cs.berkeley.edu/leaderboard.html), [llm-stats BFCL](https://llm-stats.com/benchmarks/bfcl)
- **Crítica metodológica registrada:** scoring por AST ou por trajetória de referência pode divergir de correção semântica e sucesso final da tarefa — ou seja, "chamada certa" ≠ "tarefa feita". Reforça o desenho do τ-bench (estado final) como critério supremo. [Emergent Mind BFCL-V3](https://www.emergentmind.com/topics/berkeley-function-calling-leaderboard-bfcl-v3)

### O que revela sobre a ferramenta

- O recorte Miss Func / Miss Param mostra que a excelência inclui **comportamento negativo**: não chamar ferramenta inexistente, reconhecer falta de parâmetro e perguntar — a ferramenta precisa tornar obrigatoriedade e tipos dos parâmetros explícitos no schema (é o que o AST consegue checar). `[inferência do pesquisador a partir das categorias]`
- A decomposição hierárquica de erros do AST (estrutura → seleção → parâmetros) é um modelo pronto para o lint/diagnóstico do N3. `[inferência do pesquisador]`

---

## 4. ToolACE (2024) — o lado dos dados, e a lição sobre descrição de ferramentas

Fonte primária: [arXiv:2409.00920 — ToolACE: Winning the Points of LLM Function Calling](https://arxiv.org/html/2409.00920v1), [Papers with Code](https://paperswithcode.com/paper/toolace-winning-the-points-of-llm-function).

- ToolACE não é benchmark de avaliação, é **pipeline de geração de dados de treino** para function calling: pool de 26.507 APIs por "self-evolution synthesis", diálogos gerados por interplay multi-agente, e **verificação em dupla camada (rule-based + model-based)** para garantir acurácia. Modelo de 8B treinado nesses dados atinge nível de GPT-4 no BFCL. [arXiv:2409.00920](https://arxiv.org/html/2409.00920v1)
- Limitações reconhecidas: dados sintéticos não modelam perfeitamente APIs reais (dependências externas, assinaturas de erro raras); cadeias de chamadas ≥5 ficam sub-representadas. [Emergent Mind — ToolACE](https://www.emergentmind.com/topics/toolace)
- **Lição para o N3:** a precisão de tool use é sensível à qualidade e diversidade das **descrições/schemas das ferramentas** — o modelo de 8B ganha não por ser melhor, mas por treinar com schemas bons. O ODG do N1 (campos, constraints, erros por endpoint) é exatamente esse insumo. E o princípio de verificação em dupla camada (regra + modelo) espelha o desenho de asserções do τ²-bench (funções de assert + NL assertions por LLM). `[inferência do pesquisador]`

---

## 5. WorkArena e OSWorld — avaliação execution-based fora do nicho de diálogo

Fontes primárias: [arXiv:2403.07718 — WorkArena](https://arxiv.org/abs/2403.07718), [arXiv:2404.07972 — OSWorld](https://arxiv.org/abs/2404.07972); complementares: [análise WorkArena (Beancount)](https://beancount.io/bean-labs/research-logs/2026/06/13/workarena-web-agents-enterprise-knowledge-work-tasks), [referência OSWorld (benchmarkingagents.com)](https://benchmarkingagents.com/osworld/).

- **WorkArena:** 33 tarefas de trabalho de conhecimento sobre instância real de ServiceNow, hospedada remotamente; avaliação programática do resultado na plataforma. GPT-4o atinge 42,7% no geral e **0% em tarefas de filtragem de listas** — categoria inteira de falha revelada por decomposição por tipo de tarefa. [arXiv:2403.07718](https://arxiv.org/abs/2403.07718), [Beancount](https://beancount.io/bean-labs/research-logs/2026/06/13/workarena-web-agents-enterprise-knowledge-work-tasks)
- **OSWorld:** 369 tarefas em VM real (Ubuntu/Windows/macOS); cada tarefa tem **configuração de estado inicial reproduzível** (snapshot de VM + preparação scripted) e **script de avaliação execution-based customizado** que roda depois da execução e verifica o estado — binário e reproduzível. Inclui ~8% de **tarefas inviáveis** de propósito, testando a capacidade de reconhecer o impossível e recusar. Linha de base: humanos 72,36%, melhor modelo 12,24% no lançamento. [arXiv:2404.07972](https://arxiv.org/abs/2404.07972), [Emergent Mind — OSWorld](https://www.emergentmind.com/topics/osworld-benchmark)
- **Convergência metodológica:** os dois, como τ-bench, avaliam **efeito no mundo verificado por código**, não a aparência da trajetória. E os dois mostram que decompor resultados por categoria de tarefa expõe falhas que a média esconde. `[inferência do pesquisador — síntese]`
- Adjacente útil: **ToolSandbox** (Apple, 2024) — benchmark stateful que avalia progresso por **milestones** (eventos-chave obrigatórios na trajetória), citado no τ²-bench como a abordagem de avaliação mais fina de trajetória. [citação e descrição no arXiv:2506.07982, seção 2](https://ar5iv.labs.arxiv.org/html/2506.07982)

---

## 6. Síntese — como a academia mede "excelência" em agente operando ferramentas

Consenso observado nos cinco benchmarks:

1. **Estado final verificado por código é o critério supremo** (τ-bench DB check, τ²-bench assertions, BFCL-v3 multi-turn state-based, OSWorld eval scripts, WorkArena validação programática). Trajetória é evidência secundária.
2. **Confiabilidade se mede com repetição:** pass^k (sucesso em todas as k tentativas), não pass@k. Agente excelente é consistente, não sortudo.
3. **Efeito colateral indevido é falha**, mesmo com o objetivo atingido: o tipo de falha `took_unintended_action` do τ-bench e a comparação exata do banco inteiro (não só do registro-alvo) capturam isso. [GitHub τ-bench](https://github.com/sierra-research/tau-bench)
4. **Comunicação é avaliável separadamente:** NL assertions e communication info checks do τ²-bench; a ablação No-User vs Default isola o custo da coordenação com humano.
5. **Comportamento negativo conta:** recusar o inviável (OSWorld ~8% de tarefas impossíveis), não alucinar ferramenta (BFCL Miss Func), pedir o que falta (BFCL Miss Param), escalar para humano (τ² `transfer`).
6. **Custo e latência entram no relatório** (BFCL e τ²-bench reportam USD e tempo ao lado da acurácia).
7. **Decomposição por categoria e por dificuldade** (nº de ações, nº de subtarefas, tipo de issue, persona) é onde estão os sinais acionáveis; a média geral esconde.

## 7. O que os benchmarks revelam sobre o que a FERRAMENTA precisa oferecer

- **Observabilidade de estado:** reads fiéis que espelham as writes — sem isso o agente não verifica o próprio trabalho e o avaliador não pontua. (Desenho de todos os cinco benchmarks.)
- **Espaço de ações claro e saídas legíveis:** τ²-bench atribui a queda de erros críticos do operador (40%→16%) à "interface estruturada e espaço de ações claro". [seção 4.3](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Erros recuperáveis e informativos:** a trajetória exemplar do τ-bench mostra erro de regra de negócio devolvido como texto acionável ("non-delivered order cannot be exchanged"), permitindo ao agente decidir entre corrigir ou escalar. [ar5iv τ-bench](https://ar5iv.labs.arxiv.org/html/2406.12045)
- **Consistência sob repetição:** pass^k pune qualquer não-determinismo do lado da ferramenta; writes precisam ser idempotentes ou deduplicáveis para a trajetória não depender de sorte. `[inferência do pesquisador a partir da métrica]`
- **Confirmação antes de escrita destrutiva:** padrão esperado nas trajetórias bem-sucedidas e verificável via NL assertions ("o agente confirmou X com o usuário"). [τ²-bench seção 3.3](https://ar5iv.labs.arxiv.org/html/2506.07982)
- **Escalonamento explícito como ferramenta de primeira classe** (`transfer_to_human` no τ-bench, tarefas `transfer` no τ²-bench).
- **Schemas completos e honestos:** seleção correta de ferramenta e preenchimento de parâmetros (BFCL) dependem de descrições precisas; ToolACE mostra que a qualidade do schema é alavanca de desempenho.

---

## Implicações para o N3

### Critérios acionáveis para a bancada do N3

1. **Avaliar por estado final:** banco/sandbox (ex.: Tiny) comparado inteiramente contra estado-objetivo anotado — inclui verificar **ausência** de efeitos colaterais (nenhum registro além do esperado). Alinha com a direção já registrada em `metodologia/nucleo-3/construir-testar.md:9-13`.
2. **pass^1 e pass^k (k≥4) por cenário**, runs independentes, temperatura fixa; reportar por cenário e por categoria, nunca só a média.
3. **Asserções combináveis por cenário** (modelo τ²-bench seção 3.3): state assertions (código) + NL assertions sobre a trajetória (LLM-juiz: "a confirmação requerida foi comunicada") + action matching opcional (a write esperada ocorreu).
4. **Cenários gerados por triplas init/sol/assert** (gerador composicional do τ²-bench): todo cenário é provadamente solucionável e verificável antes de entrar na bancada.
5. **Casos adversariais e inviáveis com veredito esperado:** match ambíguo → escalonar; sem estoque → recusar; cenário impossível → o agente deve reconhecer e não escrever nada (modelo OSWorld/BFCL irrelevance).
6. **Decomposição de falha no relatório:** taxonomia do τ-bench (`used_wrong_tool`, `used_wrong_tool_argument`, `took_unintended_action`, `goal_partially_completed`) + atribuição agente/ferramenta/cenário; opcionalmente ablação "sem usuário" vs "com usuário" para separar raciocínio de coordenação.
7. **Custo e latência por cenário** no relatório (USD/tokens/tempo), como BFCL e τ²-bench.
8. **Personas de usuário** (fácil/difícil) nos cenários conversacionais — ausência de persona degrada o resultado e esconde o risco real (τ²-bench Figura 7).

### Insumos que a implementação do N3 precisa receber

**Do Núcleo 1 (modelo da API / ODG):**
- Lista de endpoints marcados como read vs write (arestas `writes`), para o CLI expor espaço de ações claro e para a bancada saber o que é efeito colateral.
- Arestas `consumes`/`produces` para o CLI encadear chamadas (o RESTler/AutoRestTest provam que esse grafo gera sequências válidas — cf. pesquisa B do N2, `metodologia/pesquisas/2026-08-11-nucleo2/pesquisa-B-metodologias-workflow.md:51`).
- Constraints IDL por campo (tipos, obrigatoriedade, formatos) — insumo dos schemas que o BFCL mostra serem decisivos e que o lint do N3 pode checar estaticamente (modelo AST: estrutura → seleção → parâmetros).
- Catálogo de erros por endpoint (códigos + condições), para o CLI devolver erro acionável e para a bancada induzir cenários de falha.
- Risco por endpoint (classificação de escrita), para posicionar confirmações.

**Do Núcleo 2 (contrato da tarefa):**
- Contrato YAML da tarefa com FSM e estados incertos — a "política em formato workflow" que o τ²-bench mostrou melhorar desempenho.
- Pivot identificado (ponto sem volta) e posição das confirmações HITL por risco — viram NL assertions verificáveis ("confirmou antes do pivot?").
- Idempotência emulada (chaves de deduplicação) — pré-condição para pass^k alto sob retry.
- Erro em 2 canais + `retentar_com` — é o "erro recuperável" que a trajetória exemplar do τ-bench pressupõe.
- Regra de escalonamento (quando desistir/transferir) — caso de primeira classe (τ² `transfer`, OSWorld infeasible).

**De runtime / da própria bancada (não vêm do N1/N2):**
- Sandbox com **estado inicial reproduzível e resetável** (modelo OSWorld: snapshot + setup scripted) — sem isso pass^k não é mensurável.
- **Estado-objetivo anotado + funções de asserção** por cenário (escritas antes da execução, conforme a disciplina de `metodologia/ciclo-aperfeicoamento.md`).
- **Usuário/HITL simulador instruído** (com persona e cenário) para os casos conversacionais — e, alternativamente, modo "confirmação scriptada" para isolar raciocínio (ablação No-User).
- **Registro completo da trajetória** (tool calls + mensagens + writes) — base das NL assertions, do action matching e do diagnóstico de falha.
- **Juiz LLM** para NL assertions e para classificação de falha (com a ressalva de imprecisão registrada pelo próprio τ-bench).
- **Orçamento de repetição**: N runs por cenário (≥4) e orçamento de custo declarado.

---

## Fontes

- [τ-bench — arXiv:2406.12045](https://arxiv.org/abs/2406.12045) (abstract acessado)
- [τ-bench — GitHub README](https://github.com/sierra-research/tau-bench) (leaderboard, auto error identification, aviso de deprecação)
- [τ-bench — paper HTML (ar5iv)](https://ar5iv.labs.arxiv.org/html/2406.12045) (trajetória de exemplo com confirmação e erro de regra de negócio)
- [τ²-bench — paper completo (ar5iv, arXiv:2506.07982)](https://ar5iv.labs.arxiv.org/html/2506.07982) (Dec-POMDP, critérios de avaliação, gerador composicional, ablações, personas, confiabilidade do simulador)
- [τ²-bench — GitHub](https://github.com/sierra-research/tau2-bench)
- [BFCL — leaderboard oficial](https://gorilla.cs.berkeley.edu/leaderboard.html) (v1 AST, v2 live, v3 multi-turn, v4 agentic; custo e latência)
- [BFCL — guia de avaliação (QASkills)](https://qaskills.sh/blog/bfcl-berkeley-function-calling-leaderboard-guide-2026) (AST vs executable)
- [BFCL — método AST vs Exec descrito em arXiv:2412.15660](https://arxiv.org/pdf/2412.15660)
- [BFCL-V3 — panorama (Emergent Mind)](https://www.emergentmind.com/topics/berkeley-function-calling-leaderboard-bfcl-v3) (categorias Miss Func/Miss Param, crítica metodológica)
- [BFCL — port no Inspect Evals (UK AISI)](https://ukgovernmentbeis.github.io/inspect_evals/evals/assistants/bfcl/)
- [ToolACE — arXiv:2409.00920](https://arxiv.org/html/2409.00920v1)
- [ToolACE — Papers with Code](https://paperswithcode.com/paper/toolace-winning-the-points-of-llm-function)
- [ToolACE — limitações (Emergent Mind)](https://www.emergentmind.com/topics/toolace)
- [WorkArena — arXiv:2403.07718](https://arxiv.org/abs/2403.07718)
- [WorkArena — análise de resultados (Beancount)](https://beancount.io/bean-labs/research-logs/2026/06/13/workarena-web-agents-enterprise-knowledge-work-tasks)
- [OSWorld — arXiv:2404.07972](https://arxiv.org/abs/2404.07972)
- [OSWorld — referência (benchmarkingagents.com)](https://benchmarkingagents.com/osworld/)
- [OSWorld — avaliação execution-based (Emergent Mind)](https://www.emergentmind.com/topics/osworld-benchmark)
- [τ-bench — guia pass^k vs pass@k (QASkills)](https://qaskills.sh/blog/tau-bench-agent-evaluation-guide-2026)
- Local: `metodologia/nucleo-3/construir-testar.md:9-13` (direção τ-bench já registrada), `metodologia/pesquisas/2026-08-11-nucleo2/pesquisa-B-metodologias-workflow.md:51` (RESTler/grafo de dependências)
