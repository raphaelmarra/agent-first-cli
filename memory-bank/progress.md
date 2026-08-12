# progress — CLI AGENT-FIRST

## 2026-08-12 (fim) — N2 executado no RAVI: workflow tasks desenhado e verificado

- `[marco]` **N2 rodou como processo num domínio estrangeiro** (`tests/bench/2026-08-12-ravi-audit/workflow-tasks/`, commit `a4efbd7`): agent-68 executou as 4 passadas sobre tasks do RAVI (openapi + SDK como modelo, código como evidência) → contrato `contrato-tasks.v1.yaml` (parse OK, 15 slots, 14 passos, FSM dupla, 19 warnings, 8 lacunas). Adaptações honestas: ER "não se aplica" declarado; lista-mestra derivada na execução.
- `[descoberta]` Demandas mapeadas que nem a auditoria tinha visto: **launch plan armado** (dispatch com deps não satisfeitas arma auto-dispatch), sub-pivot embutido em `create --agent`, `done` aceito de qualquer status (sem guard), **sucesso-falso** (`report` em terminal = 200 silencioso), supersede de assignment ativo, cancel/reopen inexistentes.
- `[sucesso]` **Ganho do exercício (veredito honesto):** não é fluxo "melhor" que o original — é o mesmo fluxo **explícito e verificável** + 6 guards novos (status antes de done/fail, busca antes de retry, wasNoop, ramo launch-plan na prévia, correção preservada, side effects declarados). RAVI já tinha dry-run default no dispatch (= nossa confirmação única nativa).
- `[próximo]` Decidir com o Gouve: N3, segunda API do N1, ou v0.3.3 (peças do RAVI: outcome `blocked`, `nextCommand` invocável, `suggestions[]`).

## 2026-08-12 (meio) — N2 executado como processo no RAVI + estado consolidado

- `[em andamento]` agent-68 executando as 4 passadas do N2 sobre o domínio tasks do RAVI (openapi + SDK como modelo, código como evidência) → `tests/bench/2026-08-12-ravi-audit/workflow-tasks/`. Pergunta respondida ao Gouve: SDK é o contrato tipado pronto — poupa a modelagem.
- `[registro]` Estado consolidado em `activeContext.md`: trajetória completa do N2 (10 frentes → v0.3.2 oficial), escala 3/3, auditoria RAVI + issue #410, pendências (N3, segunda API N1, candidatas v0.3.3 do RAVI).
- `[nota]` Modelo dos subagentes: não é selecionável por tarefa (herda o runtime). Se quiser testar k2.7 vs atual: mesmo briefing, 2 modelos, comparar contratos — desenho A/B pronto.

## 2026-08-12 — Auditoria do RAVI com a lente N2 (mão dupla)

- `[marco]` **Primeira aplicação externa da skill N2** (`tests/bench/2026-08-12-ravi-audit/`): agente com SOMENTE a skill como referencial auditou SDK + CLI (domínio tasks) do RAVI (`github.com/filipexyz/ravi`). Parecer: **SDK bem implementado; CLI tasks parcialmente** (infra rica, mas caminho quente de falha a contorna); **API parcialmente** (spec não documenta envelope).
- `[fracasso no objeto]` 2 gaps críticos no RAVI: (1) **correção embutida apagada no caminho quente** — `fail()` vira "Command could not be completed." genérico (~20 call sites); (2) **escritas de tasks sem idempotência** (sem `idempotencyKey`, embora o padrão exista em outros domínios).
- `[descoberta]` **RAVI tem peças MELHORES que a nossa lente** — candidatas a v0.3.3 da skill: (1) taxonomia "blocked não é erro" (exit 3 + `outcome: blocked` como canal de primeira classe, com invariantes validados); (2) paginação com `nextCommand` **invocável** no payload (a melhor forma de `next_steps[]` já vista); (3) `suggestions[]` com candidatos por similaridade no erro NOT_FOUND (a correção embutida em forma madura).
- `[próximo]` Decidir: v0.3.3 absorvendo as 3 peças do RAVI; e/ou devolver os 2 gaps críticos ao RAVI (issue/sugestão).

## 2026-08-12 — N2: política de confirmação pesquisada, acoplada (v0.3.2) e validada

- `[sucesso]` **Pesquisa L** (`pesquisa-L-politica-confirmacao.md`, commit `0d4b99f`): a política do Goupe tem modelo formal canônico — **4 bandas por confiança** (Jurafsky & Martin SLP3 cap.15: `<α` pergunta aberta, `≥α` confirmação explícita, `≥β` implícita, `≥γ` aceitação silenciosa), modulada pelo **custo do erro** (= reversibilidade OWASP); RavenClaw (thresholds aprendíveis de logs), Horvitz (valor esperado), CrowdER/active learning (verificar > rotular), OWA/data profiling (instâncias > enum da doc). Contraponto Shopify: pré-preenchidos são pulados → irreversível precisa de saliência.
- `[marco]` **Skill v0.3.2** (commit `b916b76`): política "fechamento proativo com confirmação" (confirm, don't ask) nas Regras inegociáveis + fonte **vocabulário observado** na passada de autonomia (classe c alargada: histórico + dataset).
- `[sucesso]` **Validação (`tests/bench/2026-08-12-n2-v032-confirmacao/`): VALIDADA** — `unidade` virou sugestão de vocab observado; `origem` virou confirmação explícita com profiling (de "n/a" seco); 4 bandas visíveis na estrutura; sem regressão (parse, 89/89, passada 3 com 4 correções). Lacuna nova descoberta: **L-WF-1 vocab legível mas não enumerável** (pesquisa obrigatória impede listagem).
- `[próximo]` N3 (CLI simulado) ou segunda API do N1. Cadência: checagem leve para iteração, bancada blind para consolidar.

## 2026-08-11 (sessão 3, fim 2) — N2 em escala: 3 cadastros, pipeline N1→N2 ponta a ponta

- `[marco]` **Primeiro teste de escala do N2 (`tests/bench/2026-08-11-n2-escala-3-cadastros/`): 3/3 tarefas** — cadastro de pedido (referência), cliente e produto com contratos válidos, varredura 89/89 da lista-mestra, zero invenção.
- `[sucesso]` **Pipeline N1→N2 ponta a ponta:** `incluir-produto` saiu de fonte raw congelada → modelo N1 (16 lacunas) → contrato N2 no mesmo dia, sem adaptação de processo. Dependências externas tratadas certo (sub-pivot, stubs declarados, omissão com warning).
- `[descoberta]` Padrões se repetem entre tarefas (dedupe-first, gate único, incerto, parser 2 camadas) — a skill transfere **processo**, não resposta: é a resposta empírica ao postmortem 0001 (valor está em escala).
- `[descoberta]` `origem` (fiscal, obrigatório, vocab indocumentado) **bloqueia o pivot** com prova de esgotamento — validação dinâmica (credencial Tiny) destrava tarefas inteiras.
- `[próximo]` N3 (CLI simulado a partir dos contratos) ou segunda API do N1.

## 2026-08-11 (sessão 3, fim) — Skill N2 v0.3.1 PROMOVIDA A PRODUÇÃO

- `[marco]` **v0.3.1 oficial** (`skills/projetar-workflow-agent-first/`): série completa de validação — baseline 6,0 → v0.1 9,0 → v0.2 10,0 (blind) → v0.3 11,5/12 (blind) → estresse v0.3.1 PASSOU (auditoria orquestrador: parse OK + 73 lacunas mapeadas). AGENTS.md atualizado com as 2 skills oficiais (N1 v3.3 + N2 v0.3.1).
- `[registro]` `activeContext.md` reescrito: estado atual consolidado (N1 MVP + N2 oficial), evidências das 5 bancadas, pendências (v0.4 backlog, segunda API N1, N3, artefatos pipeline).
- `[limpeza]` `.venv-avaliador/` (temp do avaliador cancelado) removido; `.gitignore` ganha `.venv/` e `__pycache__/`.

## 2026-08-11 (sessão 3, noite 2) — N2: skill v0.3 reescrita e validada (11,5/12 blind)

- `[sucesso]` **Skill v0.3** (commit `5e8ff95`): reescrita em óticas — passada 0 (escopo/inventário), 1 (criação), 2 (auditoria mecânica + completude de warnings), 3 (estresse adversarial), 4 (coerência) + gate externo; autonomia cobre slots de match; histórico por blocking-key; saída em YAML (fonte única).
- `[resultado]` **Bancada mesmo briefing (`tests/bench/2026-08-11-n2-v03-mesmo-briefing/`): MELHOROU — 11,5/12 blind.** 10,0/10 nos itens originais (teto mantido), **item 11 (variação/frete do histórico) FECHOU**, item 12 (completude warnings) parcial — 3 lacunas escaparam da varredura (L-INC-2, L-OBP-2, L-OBPR-1). Série blind: baseline 6,0 → v0.1 9,0 → v0.2 10,0 → v0.3 11,5/12.
- `[fracasso de forma]` Contrato YAML não parseia (linha 285, scalar não citado) — passada 2 não incluía gate de parse/lint → input v0.3.1.
- `[próximo]` v0.3.1 (gate de parse) + N3 (CLI simulado usando o contrato) ou segunda API do N1.

## 2026-08-11 (sessão 3, noite) — N2: gaps de formato fechados (contrato YAML + inventário + auditoria)

- `[marco]` **Contrato da tarefa em YAML v0.1** (`metodologia/nucleo-2/formato/`, commit `386ff0c`): workflow criar-pedido destilado da prosa para YAML canônico (~720 linhas, 21 chaves) — slots com fontes esgotadas, Helland×OWASP, FSM, ER, mapa de erros com `retentar_com`, lacunas tipadas inline. **Nada normativo se perdeu**; perdas são renderizáveis. `envelope.schema.json` normativo (4 ramos).
- `[sucesso]` **Inventário de tarefas (Passo 0 do N2):** hipótese "tarefa = 1 pivot + fecho transitivo de leituras" **VALIDADA COM 3 EMENDAS** (pesquisa-K): fecho inclui escritas aninhadas como sub-pivots; canal separado p/ leitura-puras; MECE só sobre escritas-como-pivot + vínculo `compensa → tarefa-mãe`. Inventário Tiny: 5 tarefas-pivot + 6 stubs + N leitura-puras.
- `[fracasso parcial]` **Auditoria de warnings[]: cobertura 52%** (ponderada ~68%) — mecanismo existe, falta **regra de completude**: 11 lacunas operativas no fluxo e nenhuma virava warning. Top ausentes: L-LES-5, L-OBP-2 (afeta read-after-write), L-INC-7. Input direto p/ v0.3.
- `[sucesso]` **Avaliação blind do rerun v0.2** (`tests/bench/2026-08-11-n2-v02-igual-v01/`): **B(v0.2)=10,0 · A(v0.1)=9,0 · C(baseline)=6,0** — MELHOROU sob instrumento idêntico. Blind mais estrito que o orquestrador nos dois braços anteriores (~0,5–1,0 inflado). Persiste: nenhum braço infere frete/variação do histórico.
- `[próximo]` Acoplar na skill v0.3: regra de completude de warnings + Passo 0 (inventário) na spec + teste com o mesmo briefing da v0.1.

## 2026-08-11 (sessão 3, fim) — N2: skill v0.1 criada e testada (INCONCLUSIVO honesto)

- `[marco]` **Skill N2 v0.1** `skills/projetar-workflow-agent-first/SKILL.md` (commit `6728293`): core das 10 frentes acoplado com nomes citados (Helland, Fellegi-Sunter, terraform plan→apply, rustc, MCP, OWASP, Platt, BFCL V4, APIGen, Stripe).
- `[resultado]` Bancada A/B (`tests/bench/2026-08-11-n2-skill-workflow/`): **candidato 9,5 vs baseline 7,0** nos 10 itens críticos — Δ +2,5 < +3 → **INCONCLUSIVO**. Empate nos itens deriváveis do modelo N1 puro (side effects, idempotência, erros, confirmação única — baseline cobriu por cultura geral de treinamento); skill ganhou nos **arquiteturais** (classificação formal de risco, FSM+`incerto`, formato de erro, ER formal). Mesma lição do postmortem 0001: valor da skill é consistência/escala, não qualidade em caso único.
- `[descoberta]` Achados p/ v0.2: skill não é auto-contida (manda ler pesquisas — L-WF-0); **nenhum braço inferiu de histórico de pedidos** (pagamento/frete — visão original do Gouve); convergência dos braços nas decisões de risco.
- `[próximo]` Decidir: v0.2 da skill (auto-contida + histórico) com novo caso de teste, ou seguir para N3 (CLI simulado) usando o artefato do candidato como contrato de referência.

## 2026-08-11 (sessão 3, fim) — N2: Onda 3 concluída — caso real + bancada desenhada

- `[sucesso]` **Frente I (engenharia reversa, commit `02a0be9`):** workflow `pedido.criar` completo derivado dos 16 modelos reais com fonte por passo (A1–A7 coleta → B1 prévia → B2 confirmação única → B3 pivot → B4 read-after-write → B5 lançamentos). Achados que só o caso real revela: idempotência concreta via `numero_pedido_ecommerce` (rejeição de duplicata documentada); **pivot escreve em 3 recursos** (atualiza cliente por padrão!); erros reais deformam o runtime (cod 20 exige 3º rótulo de outcome; erro por registro com status OK exige parser 2 camadas; cod 30 polissêmico); **R1–R16** requisitos para a spec; só 2 grupos de lacunas do N1 bloqueiam o piloto.
- `[sucesso]` **Frente J (bancada desenhada):** `tests/bench/2026-08-11-n2-workflow-piloto/cenario.md` pronto (6 experimentos, thresholds 15pp, ~700 runs locais custo ~zero). Piso medido brutal: Qwen3-0.6B = **1,38% multi-turn no BFCL V4** — sem estado no CLI a meta é impossível; a bancada mede quanto o desenho N2 recupera. Modelos: Qwen3-0.6B + xLAM-2-1b-fc-r. Recomendação: CLI simulado agora + gate de replicação no CLI real (N3).
- `[próximo]` **Spec v1 do N2** (`metodologia/nucleo-2/`) — acoplar R1–R16 + ~60 candidatas `[N]` das 3 ondas; inferências carregadas a revisar com o Gouve.

## 2026-08-11 (sessão 3, noite) — N2: Onda 2 de pesquisa concluída (5 frentes)

- `[sucesso]` Onda 2 (`metodologia/pesquisas/2026-08-11-nucleo2/`, commit `d742c6c`): **(D)** erro — modelo MCP 2 canais detalhado, Anthropic prescreve 2–3 retries→HITL, `retentar_com` tem precedente (SERF, rustc `MachineApplicable`); **(E)** ER/HITL — **"confirmação única" promovida de inferência a padrão validado** (terraform plan→apply, CloudFormation change sets, GOV.UK, LangGraph interrupt), Platt p/ amostra pequena, reversibilidade OWASP 4 níveis funde com Helland; **(F)** Arazzo — **correção à Onda 1: 1.1 TEM retry e branch nativos**; faltam HITL/compensação/pivot → estratégia Arazzo 1.1 + extensões `x-n2-*`; **(G)** trajetória — "logar rico, render tarde" (Salesforce), function-calling nativo > ReAct p/ ≤1B, outcome obrigatório via read-after-write, PII: log local, dataset derivado anonimizado; **(H)** descobribilidade — clispec permite `additionalProperties` (extensão oficial p/ metadados N1/N2), gws já gera SKILLs do contrato, **llms.txt descartado** (97% zero requests), ninguém gera tools de tarefa de negócio (gap nosso).
- `[triagem]` Prontas para spec [N]: 2 canais de erro, retries→HITL, confirmação única, Platt, OWASP×Helland, Arazzo 1.1 + `x-n2-*`, log-rico-render-tarde, clispec + additionalProperties. Para bancada [E]: formato exato do erro (quíntupla), piso de rótulos ER, budgets numéricos, function-calling vs ReAct A/B.
- `[próximo]` Onda 3 (engenharia reversa do caso `pedido.criar` + desenho da bancada 0.8B) → triagem → spec v1 do N2.

## 2026-08-11 (fim de sessão 3) — N2 iniciado: pesquisa de 3 frentes concluída

- `[marco]` Gouve deu partida no **Núcleo 2 — Workflow do agente**: de endpoints para tarefas de negócio, com meta explícita — uma **LLM ~0.8B** deve usar o CLI resultante com perfeição.
- `[sucesso]` Pesquisa swarm 3 frentes (`metodologia/pesquisas/2026-08-11-nucleo2/`): **(A)** estrutura de CLI agent-first — convergência de facto 2026 (clispec v0.2, gws/Google, Arcjet, Algolia), taxonomia de erro MCP em 2 canais, gaps de mercado: `warnings[]` e `next_steps[]` ninguém faz; **(B)** workflow à prova de falhas — taxonomia Helland (retriable/compensatable/**pivot**), ER em 3 bandas (Fellegi-Sunter→MDM), HITL por classe de risco, idempotência emulada no CLI; **(C)** LLM 0.8B — xLAM-1B chama ferramenta bem só no formato treinado, constrained decoding garante sintaxe (não semântica), schema ≤10–30 campos / ≤2 níveis, **modelo pequeno não se autocorrige** (erro deve carregar a correção embutida), contexto é o gargalo real.
- `[próximo]` Acoplar achados na spec v1 do N2 (`metodologia/nucleo-2/`) — 46 candidatas a instrução normativa nas 3 pesquisas; revisar as `[inferência do pesquisador]`.

## 2026-08-11 (fim de sessão) — Estratégia: funcional primeiro, otimizar depois

- `[decisão]` Gouve definiu a ordem de ataque: **não otimizar o N1 agora.** Deixar funcional → avançar N2 → N3 → validar E2E completo (lista raw → CLI agent-first) → só então voltar melhorando cada núcleo.
- `[registro]` Backlog de gaps e melhorias do N1 versionado em `metodologia/nucleo-1/proximas-etapas.md`: cross-page, 9 gaps do braço B, `odg.yaml` + linter, pipeline determinístico, custo instrumentado, validação dinâmica, inventário v2, higiene de pastas.
- `[regra]` Gap novo durante o E2E entra no backlog, não vira desvio de rota — salvo se bloquear o próximo núcleo.
- `[próximo]` Segunda API (Meli ou Inter) com a skill v3.3 sem adaptar passos — critério único para declarar o N1 funcional e abrir o N2.

## 2026-08-11 (noite/fim) — Estado atual consolidado + auditoria de estrutura

- `[marco]` **Núcleo 1 declarado funcional como MVP.** Skill v3.3 provou que sai de links raw e entrega modelos + grafo + lacunas com 98,4% fidelidade e sem alucinação pós-auditoria.
- `[decisão]` Estado atual registrado em `memory-bank/activeContext.md`: **N1 funcional, mas não otimizado/generalizado.**
- `[auditoria]` Estrutura de pastas revisada. Artefatos bem colocados: `memory-bank/`, `AGENTS.md`, `docs/`, `metodologia/`, `skills/`, `tests/bench/`, `tests/tiny/`, `tests/tiny-b/`, `casos/`.
- `[pendente]` Artefatos fora da estrutura identificados e **não movidos** (aguardando decisão do Gouve):
  - `pipeline/` — código do pipeline Etapa 1 na raiz;
  - `tests_pipeline/` — testes do pipeline na raiz;
  - `casos/tiny/odg/` — ODG gerado pelo pipeline pausado (agent-9);
  - `contratos/` — diretório vazio desde a fundação;
  - `metodologia/nucleo-1/etapa-1-ingestao-documentacao.v1.md` — slug fora do padrão.
- `[próximo]` Decidir destino dos artefatos fora da estrutura; depois v3.4 (cross-page + 9 gaps) → segunda API → endurecimento.

## 2026-08-11 — Sessão de fundação + Núcleos 0 e 1

- `[marco]` Projeto fundado: meta-framework que levanta APIs e produz CLIs agent-first (ADRs [0001](../docs/adr/0001-framework-que-constroi-clis.md)–[0003](../docs/adr/0003-padroes-como-mapa-cognitivo.md)).
- `[sucesso]` Núcleo 1 pesquisado via swarm e pilotado à mão no `pedido.incluir` — metodologia produtor–consumidor provada no conteúdo.
- `[fracasso]` Piloto artesanal não escala: auditoria (`metodologia/auditorias/2026-08-11-nucleo1-escala.md`) achou grafo em prosa sem integridade referencial, sem Passo 0, sem arestas `writes`. Aprendizado virou [TIL](../docs/til/2026-08-11-grafo-em-prosa-nao-escala.md) — **pego antes de virar retrabalho em 300 endpoints**.
- `[decisão]` [ADR 0004](../docs/adr/0004-grafo-yaml-fonte-unica.md): ODG em YAML como fonte única, pipeline 4 passadas, Arazzo adiado para o Núcleo 2 (só export).
- `[sucesso]` Segundo swarm: ODG em escala (RestTestGen/AutoRestTest/KAT), formato (Arazzo + CycloneDX), inventário multi-fonte. Descoberta: ninguém exporta o grafo — é o gap de mercado do framework.
- `[marco]` **Etapa 0 validada em 3 APIs reais** (Inter 112 ops, Tiny v3 197 ops, Meli sem spec mas com MCP oficial). 7 correções incorporadas ao [Núcleo 0](../metodologia/nucleos/00-inventario.md). Consolidação: `casos/validacao-3-apis.md`.
- `[sucesso]` Núcleo 1 v2 especificado (`nucleos/01-grafo-dependencias.md`): schema, confidence normativa, disparo do LLM, linter.
- `[decisão]` Repo organizado: 9 commits convencionais, AGENTS.md + memory-bank criados.

**Próximo:** Núcleo 1 executável (passadas 1–3 + linter + render) rodando no Tiny v3 contra `tests/bench/2026-08-11-nucleo1-escala/cenario.md`.

## 2026-08-11 — Renomeação: Núcleos 0/1/2 → Etapas do Núcleo 1

- `[decisão]` Modelo mental corrigido pelo Gouve: o que o projeto chamava de Núcleos 0, 1 e 2 são, na verdade, **Etapas 0, 1 e 2 do Núcleo 1** — o núcleo que cobre o caminho inteiro **da lista raw até a entrega**. Mapa: Núcleo 0 → Etapa 0 (inventário), Núcleo 1 → Etapa 1 (grafo ODG), Núcleo 2 → Etapa 2 (orquestração).
- `[refactor]` Specs vivos movidos para `metodologia/nucleo-1/` (`etapa-0-inventario.md`, `etapa-1-grafo-dependencias.md`, `etapa-2-orquestracao.md` — placeholder novo); README, AGENTS.md, metodologia.md e activeContext atualizados. Documentos datados (auditorias, pesquisas, bench, casos, TIL) **não** foram reescritos — seguem com a nomenclatura histórica.
- `[nota]` ADR 0004 recebeu nota de renomeação no topo (ADRs não se reescrevem).
- `[decisão]` [ADR 0005](../docs/adr/0005-nucleos-viram-etapas-do-nucleo-1.md) registra a decisão e as alternativas rejeitadas.

**Próximo:** Etapa 1 executável (passadas 1–3 + linter + render) rodando no Tiny v3 contra `tests/bench/2026-08-11-nucleo1-escala/cenario.md`.

## 2026-08-11 — Bancada de enriquecimento: skill v3.1 testada de ponta a ponta

- `[marco]` Primeira execução completa do ciclo de aperfeiçoamento (`metodologia/ciclo-aperfeicoamento.md`): pesquisa (3 frentes) → spec v3.1 + skill `modelar-api-agent-first` → bancada com cenario commitado → **agente isolado executando só a skill** → auditoria adversarial → gabarito independente → 10 avaliadores blind → veredito.
- `[sucesso]` Qualidade do processo: executor isolado produziu artefato com **98,4% de fidelidade à fonte** (125/127 afirmações confirmadas pelo auditor; 2 correções cirúrgicas), **18/18 lacunas legítimas**, zero alucinação pós-auditoria. A disciplina "lacuna, não suposição" sobreviveu a um agente que nunca viu o projeto.
- `[sucesso]` Score operacional: enriquecido **10/10 (mediana, 5 rodadas)** vs. baseline **7,5/10** — ganho concentra-se em semântica de erros e idempotência, exatamente onde a pesquisa previu.
- `[fracasso parcial]` Veredito **INCONCLUSIVO**: Δ +25 p.p. < threshold commitado de +30 p.p. Causa: threshold calibrado assumindo mesma fonte nos dois braços, mas a **doc do Tiny regrediu** (página nova perdeu as notas numeradas) — confundidor que corta nos dois sentidos. Detalhes e 3 bancadas de destrave em `tests/bench/2026-08-11-enriquecimento-piloto/resultados.md`.
- `[descoberta]` 8 achados do executor para a skill v3.2 (estabilidade 3× não operacionalizável, falta "unknown" em match_role, quem dispara auditoria, citação "nota N" frágil, etc.) — listados no resultados.md.

**Próximo:** decidir — skill v3.2 com os 8 achados + bancada "mesma fonte, dois métodos" (pipeline novo sobre a doc antiga) para destravar o veredito; ou retomar pipeline Etapa 1 (agent-9 pausado).

## 2026-08-11 (tarde) — Macroestrutura 3 núcleos + bancada mesma-fonte: hipótese reprovada no caso feliz

- `[decisão]` [ADR 0006](../docs/adr/0006-macroestrutura-3-nucleos.md) formaliza a macroestrutura do Gouve (supersedes ADR 0005, que durou um dia): **N1 Modelo da API → N2 Workflow do agente → N3 Construir e testar**. Etapa 2 saiu de `nucleo-1/` e virou `nucleo-2/orquestracao-workflows.md`; N3 nasceu placeholder.
- `[sucesso]` Spec/skill **v3.2** — 8 achados do executor incorporados (âncora textual, slot "data", match_role "unknown", procedimento de estabilidade, auditoria disparada pelo orquestrador, etc.).
- `[fracasso]` **Hipótese reprovada no caso feliz:** bancada mesma-fonte (`tests/bench/2026-08-11-mesma-fonte-dois-metodos/`) — com skill 10/10 vs. **sem skill 9,5/10** (Δ +0,5 < +2 commitado). LLM forte documenta bem 1 endpoint sem metodologia. [Postmortem 0001](../docs/postmortems/0001-skill-single-endpoint.md): o valor da skill não está em qualidade single-endpoint — está em escala, auditabilidade e insumo estruturado pro N2.
- `[aprendizado]` Próxima bancada tem que medir escala (5–10 endpoints, consistência + custo marginal + degradação) e/ou consumo pelo N2; thresholds só depois de medir baseline; métricas de processo (auditabilidade) entram na régua.

**Próximo:** desenhar a bancada de escala (5–10 endpoints de um domínio do Tiny) — é ela que decide se o Núcleo 1 como processo formal se justifica.

## 2026-08-11 (noite) — E2E 16 endpoints + A/B: skill v3.3 oficial

- `[marco]` **E2E de verdade:** 1 agente, zero facilitação, 16 endpoints Tiny v2 (dependências do criar pedido) em ~40 min → 16 modelos + GRAFO (61 arestas) + 73 lacunas. Descobertas de negócio críticas: zero-resultados-é-erro (cod 20), erro por registro com status global OK, `idListaPreco` recalcula preços (default de valor_unitario), render `.md` oficial por página. Entrega em `tests/tiny/`.
- `[sucesso]` **A/B v3.2 vs. v3.3exp (6 patches):** MELHOROU — 6/6 gaps cobertos por instrução, fidelidade 98,4% vs. 98,1% (auditoria cruzada, mesma amostra), cobertura mantida. Merge na skill estável: **v3.3 oficial** (`652421b`).
- `[descoberta]` Falha nova (input v3.4): extração cross-page incompleta — lacuna declarada onde página irmã respondia. Regra candidata: buscar em todas as fontes congeladas antes de lacunar. Mais 9 gaps no RELATORIO do braço B.
- `[pendente]` Custo por endpoint segue não medido (autorrelato inválido) — próxima bancada precisa instrumentar tokens.
- `[pendente]` Post LinkedIn: rascunho aprovado? (Gouve decidir)

**Próximo:** N1 curto prazo = v3.4 (cross-page + 9 gaps) → segunda API (critério de validação: mesma skill, sem adaptar passos). Endurecimento: `odg.yaml` real + linter, pipeline determinístico (agent-9), validação dinâmica (credencial Tiny), inventário completo v2. Gate de saída do N1 (ao abrir o N2): desenhar `pedido.criar` só com o modelo — **é teste de prontidão, não tarefa do N1** (correção da sessão: desenhar workflow é N2).

## 2026-08-12 (tarde) — N3: especificado e em piloto

- `[feito]` Estudo N3 completo (pesquisas A–E + matriz 42 insumos) → gaps N1/N2 fechados: N1 v3.4 e N2 v0.3.3 oficiais, ambas MELHOROU em bancada. Envelope v0.2 normativo.
- `[feito]` Pesquisa F (métodos de verificação de implementação) — 5 frentes paralelas, 87 instruções N3-R candidatas, 21 lacunas. HITL scriptado não existe na literatura (contribuição potencial).
- `[feito]` Spec N3 v0.1: `metodologia/nucleo-3/spec/` (9 blocos, 152 requisitos numerados, fatiamento núcleo/extensão) + auditoria de coerência (4 ALTAS corrigidas) + ADR 0008 (runtime/Python/journal/fatiamento).
- `[descoberta]` `casos/tiny/odg/odg.yaml` já existia (pipeline, 197 nós) — matriz procurou no lugar errado; mas é estrutural (sem erros/constraints enriquecidos).
- `[em andamento]` Piloto: executor isolado implementa `cli/` (criar-pedido). Cenario commitado antes (`tests/bench/2026-08-12-n3-v01-cli-tiny/`).
- `[desvio]` Suíte de conformidade independente adiada (budget de token) — gates verificados pelo coordenador; suíte completa pendente.
