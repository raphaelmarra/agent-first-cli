# Pesquisa C — Codegen vs interpretação em runtime (engenharia)

> **Frente:** estudo pré-N3 — como transformar os artefatos N1 (ODG YAML) + N2 (contrato de tarefa YAML com FSM) em um CLI executável: geração de código a partir de spec ou interpretação em runtime.
> **Data:** 2026-08-12 · **Método:** WebSearch + FetchURL (fontes citadas inline) + leitura local (âncoras `arquivo:linha`).

---

## 1. O caso concreto que a comparação precisa responder

Antes de comparar arquiteturas genéricas, convém fixar o que o N3 recebe e o que precisa produzir:

- **Insumo N1:** `odg.yaml` — grafo máquina-legível da API (endpoints, campos, constraints IDL, erros, arestas `consumes`/`produces`/`writes`, proveniência obrigatória). YAML é fonte única; Markdown é render (ADR 0004, `AGENTS.md` do projeto).
- **Insumo N2:** contrato de tarefa em YAML com chaves nomeadas estáveis (`slots`, `passos`, `fsm`, `entity_resolution`, `mapa_erros`, `previa`, `idempotencia`, `lacunas`) — ver `metodologia/nucleo-2/formato/notas-design.md:11` (D-F1). Semânticas que o executor precisa honrar:
  - FSM com estado `incerto` e recuperação por `busca_conteudo` como **dados executáveis** (`notas-design.md:26-28`, D-F5);
  - **mapa de erros como tabela de decisão** separada do envelope — "quem decide retry é o CLI por tabela, nunca o modelo" (`notas-design.md:19-24`, D-F4);
  - erro em 2 canais + `retentar_com` com `aplicabilidade` enum `[machine_applicable, needs_confirmation]` (`notas-design.md:21`);
  - idempotência emulada, HITL por risco (4 bandas de confirmação), gates e prévia (`memory-bank/activeContext.md:15`).
- **Produto do N3:** CLI agent-first executável, avaliado por estado final + confirmações comunicadas, modelo τ-bench (`metodologia/nucleo-3/construir-testar.md:11`). Peças de runtime já identificadas no projeto: "controlador FSM, transporte, geradores (render/Arazzo/introspecção), persistência, linter" (`memory-bank/activeContext.md:28`).
- **Restrição metodológica:** o meta-framework está em iteração rápida (skill N2 mudou 6 vezes em um dia: v0.1→v0.3.2). O que quer que transforme contrato em CLI será re-executado a cada bancada.

A pergunta da frente: **compilar esses YAMLs em código de CLI (codegen) ou executá-los com um interpretador que os lê em runtime?**

---

## 2. Arquitetura 1 — Geração de código a partir de spec

### 2.1 Estado da arte (OpenAPI → CLI/SDK)

| Ferramenta | O que gera | Observações ancoradas |
|---|---|---|
| **OpenAPI Generator** | Scaffolding de cliente em 50+ linguagens | "outputs client scaffolding that requires extensive manual refinement before it works as a CLI" — você mantém build e publicação ([Fern, 2026-06](https://buildwithfern.com/post/generate-cli-from-openapi-spec)). Repositório com 4.500+ issues abertas, +10%/ano; times enterprise dedicam 3+ FTEs a manter forks (afirmação de concorrente, ler com viés: [Speakeasy, 2026-02](https://www.speakeasy.com/blog/comparison-sdk-generators-openapi/)) |
| **Fern** (adquirida pela Postman jan/2026) | CLI como binário Rust estático; resource-based, flags tipadas, dry-run, introspecção JSON em runtime, publish automático | CLI generator em *early access*; Fern é DSL-based, OpenAPI tratado como formato de importação, não fonte única ([Fern blog](https://buildwithfern.com/post/generate-cli-from-openapi-spec); [Speakeasy comparison](https://www.speakeasy.com/blog/comparison-sdk-generators-openapi/)) |
| **Stainless** | SDKs tipados (TS/Python/Go...) com retries, paginação; usado por OpenAI/Anthropic | Camada de config proprietária entre OpenAPI e o SDK — "OpenAPI isn't the single source of truth" ([Speakeasy comparison](https://www.speakeasy.com/blog/comparison-sdk-generators-openapi/)); geração exige cloud da Stainless |
| **Speakeasy** | CLI Go/Cobra completo: comandos por operação, auth com keychain, `--dry-run`, `--debug`, paginação `--all`, outputs pretty/json/yaml/table/toon, `--usage` (schema KDL máquina-legível), **agent-mode** que auto-detecta Claude Code/Cursor/etc. e torna erros estruturados e superfícies interativas suprimidas | ([Speakeasy docs CLI](https://www.speakeasy.com/docs/cli-generation/create-cli/); [Speakeasy product](https://www.speakeasy.com/product/cli-generation)) |
| **commandspec** | Gerador open-source: OpenAPI → projeto de CLI | validação/preview dry-run, geração a partir de URL ([GitHub](https://github.com/theaiteam-dev/commandspec)) |
| **openapi-cli-gen** | Gera CLI Python tipado **e** oferece modo runtime sem codegen | tabela comparativa própria vs specli/restish/Stainless ([GitHub](https://github.com/shivaam/openapi-cli-gen)) |

### 2.2 O que o codegen provou que importa para nós

- **Drift se resolve com regeneração contínua**: Fern regenera o CLI a cada mudança de spec e abre PR; a promessa é "spec → CLI sincronizado sem reconciliação manual" ([Fern blog](https://buildwithfern.com/post/generate-cli-from-openapi-spec)). Esse é exatamente o problema que nosso ADR 0004 já resolve por fonte única YAML + render — codegen adicionaria uma *segunda* fonte derivada (o código gerado) para revisar, commitar e versionar.
- **O que os geradores comerciais entregam de valor é a camada de UX do terminal, não o transporte**: dry-run, `--usage` máquina-legível, agent-mode, keychain, outputs formatados ([Speakeasy docs CLI](https://www.speakeasy.com/docs/cli-generation/create-cli/)). Ou seja: o estado da arte de "CLI agent-first" **já é uma checklist de features** que podemos copiar sem adotar a arquitetura deles.
- **Nenhum gerador parte de nada que não seja OpenAPI/DSL própria.** Nosso ODG YAML (grafo com arestas e proveniência) e o contrato N2 (FSM, HITL, `retentar_com`, lacunas como dado) não são entrada de nenhum deles. Usar codegen exigiria primeiro projetar ODG → OpenAPI (perdendo arestas `consumes`/`produces` e metadados de risco) e contrato N2 → ??? — não há target.

### 2.3 Custos do codegen no nosso caso

- **Fidelidade ao contrato:** a semântica N2 é comportamental (FSM com estado `incerto`, gate de confirmação em 4 bandas, retry por tabela). Geradores de CLI mapeiam *operação → comando*; nenhum gera *máquina de estados com pausa HITL e log de auditoria*. O código gerado seria scaffolding de transporte e a semântica inteira teria que ser escrita à mão por cima — ou seja, o codegen resolveria a parte que já é fácil.
- **Depuração:** código gerado + código escrito à mão = duas camadas com fronteira móvel (o clássico "não edite o gerado" vs. customização). A literatura de workflow nota o inverso também: abstração declarativa "may hinder effective debugging" enquanto desenhos procedurais dão "full visibility and control" ([Ahmed 2025, FAU, §4.7.3](https://oss.cs.fau.de/wp-content/uploads/2025/07/m.ahmed_2025.pdf)) — ou seja, nem codegen nem interpretação escapam do custo de depuração; a questão é *onde* ele mora.
- **Manutenção:** mais um pipeline (gerador + templates + regeneração) versionado junto com o produto; o próprio ecossistema reconhece "significant ongoing maintenance costs" no caso OpenAPI Generator ([Speakeasy comparison](https://www.speakeasy.com/blog/comparison-sdk-generators-openapi/)).

---

## 3. Arquitetura 2 — Interpretação em runtime

### 3.1 CLIs genéricos que consomem spec em runtime

**Restish** é o exemplar mais desenvolvido ([rest.sh blog, 2026-06](https://rest.sh/blog/turn-an-openapi-spec-into-a-cli-without-generating-code/); [GitHub](https://github.com/danielgtaylor/restish/blob/main/README.md)):

- Carrega a descrição OpenAPI em runtime (`restish api connect`), faz cache local, e transforma `operationId` em comando, path params em posicionais, schemas em validação de body, security schemes em binding de credenciais por perfil.
- Argumento central do autor: "That does not have to mean generating a new repository, choosing a language runtime, publishing a package, and keeping a client binary in sync with every operation change" — o artefato cacheado é "local operational state, not a generated client project that must be reviewed, published, installed, and eventually forgotten".
- Extensões `x-cli-*` pequenas para vocabulário de comando, mantendo OpenAPI como fonte.
- Mesma fonte alimenta humano (CLI) e agente (plugin `restish-mcp`; output TOON para consumo por LLM).
- Sinais de maturidade a registrar: issue aberta de crash de reflect com `anyOf` mostra que interpretação de schema em runtime herda os edge cases do parser ([issue #63](https://github.com/danielgtaylor/restish/issues/63)).

**specli / openapi-cli-gen (modo runtime)**: mesma família em Python; o próprio openapi-cli-gen oferece os dois modos e tabula a diferença: modo runtime não gera código distribuível ([GitHub](https://github.com/shivaam/openapi-cli-gen)).

### 3.2 Runners de Arazzo (workflow declarativo executado por engine)

A [Arazzo Specification v1.1.0](https://spec.openapis.org/arazzo/latest.html) (OpenAPI Initiative, Linux Foundation) define workflows como sequências de passos sobre operações OpenAPI/AsyncAPI, com:

- `successCriteria` (condições com runtime expressions, JSONPath, regex), `onSuccess` (`end`/`goto`), `onFailure` (`end`/`retry`/`goto` com `retryAfter`/`retryLimit`), `dependsOn`, outputs por expressão (`$steps.X.outputs.Y`).
- **O que Arazzo NÃO tem** (relevante para nós, lido da spec): nenhum conceito de pausa/confirmação humana (HITL), nenhum estado `incerto` com recuperação, nenhuma tabela de decisão de retry por código de erro de negócio polissêmico, nenhum envelope de erro 2-canais. O máximo de "decisão" é `criteria` sobre status code/body. As semânticas centrais do N2 teriam que viver em extensões `x-*` (o projeto já prevê `x-n2-*`: `notas-design.md:59`).

Implementações:

- **Arazzo Runner (Jentic)** — CLI + biblioteca Python que executa workflows Arazzo: auth automática (API Key/OAuth2/Basic), resolução dinâmica de server URL, blob storage. **Status: Beta** ([docs](https://docs.jentic.com/getting-started/arazzo-runner/)). O repo guarda-chuva inclui também um *Generator* que infere workflows Arazzo a partir de OpenAPI — análogo ao nosso N2, mas sem HITL/risco ([jentic/arazzo-engine](https://github.com/jentic/arazzo-engine)).
- **Specmatic** — authoring visual de workflows exportando Arazzo para teste de contrato OpenAPI+AsyncAPI ([specmatic.io, 2025-11](https://specmatic.io/updates/authoring-leveraging-arazzo-spec-for-openapi-asyncapi-workflow-testing/)).
- **pb33f/libopenapi** — suporte de parsing a Arazzo em Go ([pb33f.io](https://pb33f.io/libopenapi/arazzo/)).

### 3.3 Motores de workflow declarativos (lição de arquitetura, não de produto)

A divisão do campo de orquestração espelha a nossa: **Temporal = workflow-as-code**; **Conductor/Kestra = workflow como configuração YAML interpretada por engine** ([Orkes vs Temporal](https://orkes.io/compare/orkes-conductor-vs-temporal); [Kestra alternatives](https://kestra.io/resources/infrastructure/orkes-conductor-alternatives); [procycons comparison](https://procycons.com/en/blogs/workflow-orchestration-platforms-comparison-2025/)). Padrões observáveis nesse campo:

- Motores declarativos concentram a semântica no engine e tratam definições como **dados versionáveis** — "declarative rather than embedded in code" facilita colaboração, com o trade-off "it's still YAML" ([procycons](https://procycons.com/en/blogs/workflow-orchestration-platforms-comparison-2025/)).
- A tese da FAU registra o custo: camadas de abstração declarativas dificultam depuração quando o comportamento sai do padrão ([Ahmed 2025, §4.7.3](https://oss.cs.fau.de/wp-content/uploads/2025/07/m.ahmed_2025.pdf)). Mitigação conhecida: o engine precisa expor estado interno observável (log estruturado por transição — no nosso caso, o `wire.jsonl` já é disciplina do projeto: `memory-bank/activeContext.md:18`).

### 3.4 O precedente híbrido que mais se parece com o nosso caso: botocore/AWS CLI

A AWS CLI não é nem codegen clássico nem interpretação de spec remota: é **um interpretador estável + modelos de dados empacotados**. Botocore carrega definições de serviço de arquivos JSON (`service-2.json`) em vez de código hardcoded — "data-driven approach where service definitions are loaded from JSON files... allows AWS to add new services or update existing ones without changing the core code" ([DeepWiki botocore](https://deepwiki.com/boto/botocore/1-overview-of-botocore)). O modelo (metadados, operações, shapes, **erros**) é dado; o engine é código. Este é, em essência, o desenho que ODG + contrato N2 sugerem: runner estável, contratos como dados versionados.

---

## 4. Comparação no nosso caso (ODG + contrato N2 → CLI)

| Critério | Codegen (spec → código de CLI) | Interpretação em runtime (runner lê YAML) |
|---|---|---|
| **Manutenção** | Pipeline de geração + templates + regeneração a cada mudança de contrato; código gerado vira 2ª fonte derivada a revisar/commitar (custos documentados: [Speakeasy](https://www.speakeasy.com/blog/comparison-sdk-generators-openapi/), [Fern](https://buildwithfern.com/post/generate-cli-from-openapi-spec)) | Runner único estável; contratos são dados. Mudança de skill N2 = mudança de YAML, zero rebuild — casa com a cadência de iteração observada (6 versões da skill em 1 dia) |
| **Depuração** | Duas camadas (gerado + handwritten) com fronteira móvel | Uma camada (engine), mas comportamento depende de dados: exige observabilidade de estado (transições de FSM logadas). Custo conhecido da abordagem declarativa ([FAU §4.7.3](https://oss.cs.fau.de/wp-content/uploads/2025/07/m.ahmed_2025.pdf)) |
| **Fidelidade ao contrato** | Baixa no nosso caso: geradores mapeiam operação→comando; FSM/HITL/`retentar_com`/idempotência emulada não têm target em nenhum gerador — seriam código à mão por cima do gerado | Alta: o engine implementa a semântica N2 uma vez; o contrato YAML é literalmente a entrada executada — "a tabela existe como dado, não como parágrafo" (`notas-design.md:24`) |
| **Esforço de implementação** | Alto: nenhum gerador aceita ODG/contrato N2 como entrada; exigiria projeção ODG→OpenAPI (com perdas) + templates custom | Moderado: parser YAML + validação contra `envelope.schema.json` + controlador FSM + transporte HTTP + persistência. Peças já enumeradas pelo projeto (`activeContext.md:28`). Reutilizável: Arazzo Runner como referência, não como dependência (Beta, sem HITL: [docs Jentic](https://docs.jentic.com/getting-started/arazzo-runner/)) |
| **Testabilidade (τ-bench)** | Testes rodam contra binário gerado; cada iteração de contrato exige regenerar antes de testar | Cenário = contrato + mock de API; o runner é constante, o contrato é variável — exatamente a disciplina de bancada do projeto (critério commitado antes de executar, `construir-testar.md:13`) |
| **Versionamento/diff** | Diff de contrato obscurecido por diff de código gerado | Diff do contrato é o diff de comportamento — "bancada v0.3 muda a regra de gate → diff de 3 linhas no YAML" (`notas-design.md:48`) |
| **Distribuição** | Binário estático por API (Fern/Speakeasy mostram o caminho maduro) | Binário do runner + contratos empacotados (modelo botocore: [DeepWiki](https://deepwiki.com/boto/botocore/1-overview-of-botocore)) ou contratos como arquivos locais |
| **Risco de ecossistema** | Dependência de vendor/DSL (Fern/Stainless: camada proprietária, cloud) | Arazzo ainda jovem (v1.1.0; único runner maduro é Beta); mitigável tratando Arazzo como *export*, não como runtime |

**Lacuna registrada:** não encontrei evidência pública comparando codegen vs runtime especificamente para CLIs agent-first com FSM + HITL (confirmação humana como cidadão de primeira classe). Os geradores comerciais têm "agent-mode" (Speakeasy) e "dry-run/introspecção" (Fern), mas nenhum publica semântica de gate de confirmação por risco ou estado `incerto`. A comparação acima nesse ponto é inferência das specs, não benchmark.

---

## 5. Recomendação

**Direção: interpretação em runtime com runner próprio, contratos como dados — com export Arazzo como superfície de interop, não como caminho de execução.**

Justificativa ancorada:

1. **A semântica que diferencia o produto (FSM com `incerto`, HITL por risco, retry por tabela, idempotência emulada) não é gerável por nenhuma ferramenta existente e não é expressável em Arazzo puro** (spec v1.1.0 não tem HITL nem tabela de decisão: [spec](https://spec.openapis.org/arazzo/latest.html)). Codegen resolveria só o transporte — a parte commodity que o Restish prova ser interpretável em runtime com qualidade ([rest.sh](https://rest.sh/blog/turn-an-openapi-spec-into-a-cli-without-generating-code/)).
2. **Fonte única e cadência de iteração.** O projeto já instituiu "YAML fonte única, render é derivado" (ADR 0004) e itera contratos em bancada semanalmente. Um interpretador preserva "diff do contrato = diff do comportamento"; codegen introduziria uma segunda fonte derivada e um pipeline de regeneração entre a bancada e o teste.
3. **Precedente de escala.** O desenho "engine estável + modelos como dados" é o da AWS CLI/botocore ([DeepWiki](https://deepwiki.com/boto/botocore/1-overview-of-botocore)) — prova de que interpretação de modelo versionado sustenta o maior CLI de API do mercado, incluindo erros modelados como dados (exatamente nosso `mapa_erros`).
4. **Arazzo entra como export** (já previsto: `notas-design.md:59`, `x-n2-*`), ganhando interop com Jentic/Specmatic/pb33f quando amadurecerem, sem herdar o status Beta do único runner nem amputar as semânticas N2.
5. **Da arquitetura de codegen, copiar as features, não a arquitetura:** dry-run, `--usage`/schema máquina-legível, agent-mode com detecção de ambiente, keychain, outputs pretty/json/toon ([Speakeasy docs](https://www.speakeasy.com/docs/cli-generation/create-cli/); [Fern](https://buildwithfern.com/post/generate-cli-from-openapi-spec)) — todas são propriedades do runner, independentes de como o código nasce.

**Ressalva honesta:** se o N3 evoluir para distribuir CLIs por API a terceiros (binário estático por contrato, sem Python), codegen do *esqueleto de transporte* passa a fazer sentido como otimização — decisão adiável sem custo, pois o contrato executável é o mesmo artefato nos dois mundos.

---

## 6. Implicações para o N3

### 6.1 Critérios acionáveis (o que o CLI deve ter, copiando o estado da arte)

1. **Dry-run** que mostra a requisição exata sem enviar (Fern/Speakeasy) — no nosso caso, a `previa` do contrato N2 é o dry-run natural.
2. **Introspecção máquina-legível** do vocabulário (`--usage` KDL da Speakeasy; schema/help JSON da Fern) — o comando `schema` já previsto no N2 (`notas-design.md:49`).
3. **Agent-mode:** detecção de ambiente agente + supressão de interatividade + erro estruturado (Speakeasy) — casa com o envelope 2-canais + `retentar_com` do N2.
4. **Contrato de saída de terminal disciplinado:** stdout = dados, stderr = diagnóstico, exit codes HTTP-aware, nada de cor em pipe (Restish: "Output Is A Contract").
5. **Auth por perfil** com precedência flags → env → keychain → config (Speakeasy/Restish) — e redaction de segredos em `--debug`.
6. **Observabilidade do engine:** log estruturado por transição de FSM (mitiga o custo de depuração da abordagem declarativa; o `wire.jsonl` do projeto é o ponto de partida).
7. **Validação de entrada antes da rede** (flags tipadas, required enforced localmente — Fern/Speakeasy) — alimentada pelos constraints IDL do ODG.
8. **Retry com política em dado, não em código:** `retryAfter`/`retryLimit` do Arazzo mostram o mínimo; nosso `mapa_erros` é mais rico (tabela por código de negócio).

### 6.2 Insumos que a implementação precisa receber

**Do N1 (por API):**
- `odg.yaml` completo: endpoints com método/path/parâmetros, **shapes de request/response**, constraints IDL por campo, catálogo de erros por endpoint (códigos + padrões de mensagem — o `padrao_mensagem` regex informal é trabalho N3: `notas-design.md:65`), arestas `consumes`/`produces`/`writes` (para ordem de leituras e detecção de side effects), metadados de risco por endpoint, defaults inferíveis, proveniência (lint de âncoras).
- Catálogo de lacunas do N1 referenciável por ID (o contrato herda lacunas: `lacunas.herdadas_operativas`).

**Do N2 (por tarefa):**
- Contrato YAML validável contra `envelope.schema.json`: `slots` (com defaults e fontes), `passos[]` (com endpoints ancorados), `fsm` (estados + transições + condições), `recuperacao_incerto[]` (endpoint + parâmetro + regra de ramos por pivot), `entity_resolution` (thresholds, mesmo `calibracao.status: bancada`), `mapa_erros[]` (código API + padrão → `codigo_n2` + `retentar_com` com `aplicabilidade`), `previa.conteudo_obrigatorio` (checklist do dry-run), `idempotencia` (estratégia de chave/janela), `passada_autonomia` (o que é auto vs. sugestão vs. HITL), política de confirmação (4 bandas), `lacunas` como dados.
- Gramática formalizada de `padrao_mensagem` (hoje regex informal em string — pendência declarada, `notas-design.md:65`).
- Export Arazzo 1.1 + `x-n2-*` (gerado, para interop — não para execução).

**De runtime (o runner precisa prover/receber):**
- **Transporte HTTP** com auth por perfil (API key/Bearer/OAuth), retries de transporte, timeout, paginação, dry-run, `--debug` com redaction.
- **Avaliador de expressões/condições** para critérios de sucesso e transições de FSM (subconjunto: status code, JSONPath sobre body, regex sobre mensagem — cf. Criterion Object da spec Arazzo).
- **Controlador FSM** com estado `incerto`, execução de `recuperacao_incerto`, e log por transição (auditoria `wire.jsonl`).
- **Canal HITL:** pausa, apresentação da prévia, recebimento de confirmação (4 bandas), supressão em agent-mode.
- **Persistência:** ledger de idempotência emulada (chave → fingerprint do request + resposta), estado de FSM para retomada, cache de resolução de entidades se aplicável.
- **Executor de `retentar_com`:** aplicação de patch declarado no mapa de erros (`machine_applicable` automático; `needs_confirmation` via HITL).
- **Emissor de envelope:** 2 canais (stdout estruturado validável contra `envelope.schema.json`; stderr diagnóstico), exit codes disciplinados.
- **Linter de contrato** (integridade referencial: âncoras, lacunas, pivots, endpoints existem no ODG) — rodando em CI e no load do runner.
- **Mock/simulador de API dirigido pelo ODG** para a bancada τ-bench (cenários isolados sem credencial real — pendência conhecida da validação dinâmica Tiny, `activeContext.md:31`).

### 6.3 Gap-check que esta frente habilita

Confrontar 6.2 com o que N1+N2 já emitem hoje. Suspeitas a verificar (não confirmadas nesta frente): (a) o ODG emite `padrao_mensagem`/catálogo de erros em forma suficiente para o mapa_erros executar?; (b) o contrato emite estratégia de idempotência concreta ou só princípio?; (c) thresholds de ER estão `bancada` — o runner precisa de política default quando `calibracao.status != calibrado`; (d) nada no N1/N2 especifica auth/perfis — é insumo de runtime puro e precisa de formato próprio.
