# Pesquisa F1 — Conformidade de contrato e golden testing

**Data:** 2026-08-12
**Frente:** F1 do estudo pré-N3 (Pesquisa F — métodos de implementação e verificação para o N3)
**Método:** pesquisa web (fontes acessadas de fato, citadas inline) + análise ancorada nos artefatos locais do projeto (envelope v0.2, bancada N2 v0.3.3).
**Perguntas:** (a) validação de JSON Schema como gate de runtime vs suíte de testes; (b) meta-testes de conformidade de CLI (exit codes, cobertura de `--json`, `--help` parsível, saída estável); (c) golden/snapshot testing de envelopes JSON; (d) suítes de conformidade independentes como modelo industrial; (e) contract testing (Pact e afins) aplicável CLI↔API.

---

## 0. Ponto de partida ancorado

O N2 já consolidou o artefato contra o qual a conformidade será medida: o `envelope.schema.json` v0.2 é o formato normativo de saída (outcomes `sucesso | erro_negocio | erro_protocolo | previa | dry_run`, erro em 2 canais, `plano_hash`, chave `WF-<16 hex>`), e o contrato de referência `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml` é o primeiro que valida contra o schema (`memory-bank/activeContext.md:7-16`).

O projeto também já tem um precedente local de **gate de conformidade**: a bancada 2026-08-12-n2-v033 rodou "gates parse+envelope PASS 0 violações" como critério de aceite — o log `tests/bench/2026-08-12-n2-v033-envelope-er/execucao/validacao-envelope.txt` registra validação estrutural dos 5 outcomes + parse, com veredito binário. Esta frente pesquisa como profissionalizar e saturar exatamente esse tipo de verificação no N3, cuja bancada τ-style com mock dirigido pelo ODG (INS-40..42 da matriz) é onde ela vai viver.

Pergunta-mãe: "como garantir, profissionalmente e de forma saturada, que o CLI do N3 foi corretamente implementado?" — a resposta da literatura converge em três camadas complementares: **validação de schema em runtime** (o CLI se auto-fiscaliza), **suíte de conformidade externa** (a bancada fiscaliza o CLI) e **goldens** (a bancada detecta drift de comportamento). As seções abaixo detalham cada uma.

---

## 1. (a) Validação de JSON Schema: gate de runtime vs suíte de testes

### 1.1 As duas coisas não competem — medem populações diferentes

A suíte de testes valida o CLI contra **entradas enumeradas** (os cenários que alguém escreveu); o gate de runtime valida contra **todas as saídas reais**, inclusive as de entradas nunca testadas. A limitação estrutural das suítes é documentada pela própria referência do gênero: a JSON-Schema-Test-Suite declara explicitamente que só consegue testar comportamento que um schema consegue expressar ("the suite of tests can test against any behavior a schema can describe, and conversely cannot test against any behavior which a schema is incapable of representing") — ou seja, até a suíte canônica tem fronteira de cobertura declarada ([JSON-Schema-Test-Suite, Known Limitations](https://github.com/json-schema-org/JSON-Schema-Test-Suite)). Conclusão: a suíte prova conformidade nos casos conhecidos; o gate de runtime impede que violação em caso desconhecido saia silenciosamente pela stdout.

### 1.2 Gate de runtime é viável e barato — a engenharia está resolvida

A objeção clássica contra validar schema em produção era custo de compilação. Ajv, o validador de referência em JS, resolve isso gerando **código de validação standalone em build time**: "the validation and compilation of schemas will happen during build time", reduzindo start-up e dispensando o validador em runtime ([Ajv — Standalone validation code](https://ajv.js.org/standalone.html)). O próprio post da v7 explicita o modelo: "schema compilation should only happen once, when the application is started" ([OpenJS Foundation — Ajv v7](https://openjsf.org/blog/project-news-ajv-version-7-big-changes-and-improvements)). Tradução para o N3: compilar o validador do envelope uma vez na inicialização do processo e validar cada envelope antes de emiti-lo custa microssegundos por saída — não há justificativa de performance para omitir o gate.

Ferramentas de gate standalone também já existem como padrão de CI: `check-jsonschema` valida arquivos contra schemas como comando de pipeline ([GitHub — python-jsonschema/check-jsonschema](https://github.com/python-jsonschema/check-jsonschema)) — modelo direto para o gate "parse+envelope" da bancada N3.

### 1.3 O gate como processo com exit code binário é o padrão industrial

O modelo de gate mais maduro da indústria de testes de contrato é o `can-i-deploy` do Pact: comando que consulta a matriz de verificações e responde por **exit code** — "exit code 0 means yes", "exit code 1 means no" — podendo rodar em modo dry-run ("exit code is always successful") até o gate ser ligado de vez ([Pact Docs — can-i-deploy](https://docs.pact.io/pact_broker/can_i_deploy)). O mesmo formato serve ao N3: a bancada emite veredito binário por exit code (como o `RESULTADO: PASS (0 violacoes)` do precedente local), e o gate pode nascer em modo informativo antes de virar bloqueante.

### 1.4 Síntese para o N3

Três níveis, todos necessários, nenhum redundante:

1. **Self-check de runtime:** o CLI valida todo envelope contra o `envelope.schema.json` antes de escrevê-lo na stdout; violação é bug interno, não saída válida (deve sair por canal de erro com exit code próprio). Viabilidade: §1.2.
2. **Gate de bancada:** comando automatizado que roda todos os cenários e valida parse + schema de todas as saídas, com exit code binário (§1.3; precedente local `validacao-envelope.txt`).
3. **Suíte de conformidade:** cenários enumerados com expectativas semânticas (não só "valida no schema", mas "o outcome é `previa`", "o exit code é X") — seção 4.

---

## 2. (b) Meta-testes de conformidade de CLI

Meta-teste = teste que verifica propriedades da **superfície inteira** do CLI, independentemente da lógica de negócio de cada comando. Os padrões verificáveis vêm de quatro fontes convergentes:

**Exit codes honrados.** clig.dev normatiza: sair com código não-zero em falha, e usar códigos com significado ([clig.dev](https://clig.dev/)). A convenção numérica de referência é `sysexits.h`: 0 sucesso, 64 erro de uso (CLI_USAGERR), 65 erro de dados, 66 entrada indisponível, 70 erro interno de software, 74 erro de I/O ([OpenBSD man — sysexits](https://man.openbsd.org/sysexits)). Meta-teste derivável: cada cenário da bancada declara o exit code esperado e o harness assere o código real — o que transforma "documentado" em "verificado". (O mapeamento dos outcomes do envelope — `previa`, `erro_negocio`, `incerto` — para códigos concretos não tem convenção industrial; é decisão de design N3, registrada como lacuna.)

**Cobertura de `--json` em toda a árvore.** O padrão de referência é o GitHub CLI: comandos que retornam dados aceitam `--json <fields>`; omitir o argumento **lista os campos disponíveis** — a superfície é auto-descritiva ([GitHub CLI manual — gh formatting](https://cli.github.com/manual/gh_help_formatting)). A direção agent-first vai além: pscale tem comando dedicado `agent-guide` que emite bootstrap máquina-legível para agentes (`pscale agent-guide --format json`) ([PlanetScale Docs — agent-guide](https://planetscale.com/docs/cli/agent-guide)), e há convenção emergente de `--help --json` (ajuda máquina-legível em cada nó da árvore, com schemas de input/output por comando — [metabase/metabase-cli README](https://github.com/metabase/metabase-cli)). Meta-teste derivável: **caminhar a árvore inteira de comandos** (a partir de `--help` ou de um índice máquina-legível) e, para cada folha, executar com `--json` e asseverar (i) exit 0 ou código documentado, (ii) stdout é JSON válido, (iii) JSON valida contra o schema do outcome.

**Saída estável e separação de canais.** clig.dev: stdout é para o output (consumível por outros programas), stderr para mensagens; em modo máquina, nada que não seja o documento pode poluir stdout ([clig.dev — Output](https://clig.dev/)). Meta-teste derivável: em cenário com `--json`, stdout parseia integralmente como um único documento JSON e warnings/progresso aparecem exclusivamente em stderr. CLIs agent-first recentes normatizam exatamente isso ("stdout: machine-readable results only; stderr: progress, warnings" — [openrouter-cli, padrões agent-friendly](https://github.com/mrgoonie/openrouter-cli/blob/main/plans/reports/researcher-260417-1441-cli-agent-friendly-patterns.md), fonte secundária de mercado).

**`--help` parsível.** clig.dev exige help conciso, com exemplos, e descoberta por `--help` em todo comando ([clig.dev — Help](https://clig.dev/)). Como meta-teste: todo nó da árvore responde a `--help` com exit 0 e saída não-vazia; se o CLI adotar ajuda máquina-legível (o projeto já prevê introspecção offline — `saidas_n2.introspeccao_gerada`, "sem auth e sem rede", contrato linha 715 citado na pesquisa D), o meta-teste valida o documento de introspecção contra seu próprio schema e cruza com a árvore real de comandos (toda folha introspetável existe e responde).

**Padrão agregado.** Nenhum dos CLIs de referência (gh, stripe-cli — que documenta cada comando e flag em referência gerada, [Stripe CLI Reference](https://docs.stripe.com/cli), pscale) publica uma "suíte de conformidade de CLI" reutilizável; a conformidade é verificada internamente. O N3 tem a oportunidade de formalizar como suíte externa — o que conecta com a seção 4 (e é lacuna registrada: não há modelo industrial pronto de conformance suite para CLIs).

---

## 3. (c) Golden/snapshot testing de envelopes JSON

### 3.1 O padrão consolidado (duas tradições convergentes)

**Tradição Go (golden files):** saída esperada gravada em arquivos em `testdata/`, comparação byte-a-byte, e um **flag explícito de atualização** (`go test -update`) que regrava os goldens quando a mudança é intencional ([Ivo Ieftimov — Testing in Go: Golden Files](https://ieftimov.com/posts/testing-in-go-golden-files/); aplicado a CLI end-to-end em [Luca Pette — Writing integration tests for a Go CLI application](https://lucapette.me/writing/writing-integration-tests-for-a-go-cli-application/)). Bibliotecas dedicadas encapsulam o padrão ([sebdah/goldie, via LogRocket — Advanced unit testing patterns in Go](https://blog.logrocket.com/advanced-unit-testing-patterns-go/)).

**Tradição Jest (snapshots):** snapshots **commitados e revisados como código** ("treat snapshots as code"), nunca escritos automaticamente em CI (desde o Jest 20, CI sem `--updateSnapshot` **falha** em snapshot novo — "new snapshots automatically pass, they should not pass a test run on a CI system"), atualização via `-u` ou modo interativo, e nomes descritivos que dizem o que o snapshot contém ([Jest — Snapshot Testing](https://jestjs.io/docs/snapshot-testing)).

A política de atualização convergente: goldens são **artefato versionado revisado por humano**; a regeneração é sempre um ato explícito (flag), nunca um efeito colateral de rodar os testes; CI é o lugar onde drift é detectado, não corrigido.

### 3.2 As três armadilhas clássicas e suas soluções documentadas

**Valores dinâmicos (timestamps, IDs, UUIDs).** Jest resolve com *property matchers*: o matcher assimétrico (`expect.any(Date)`, `expect.any(Number)`) é verificado antes da gravação e o snapshot guarda o matcher no lugar do valor ([Jest — Property Matchers](https://jestjs.io/docs/snapshot-testing)). insta (Rust) generaliza com *redactions*: seletor por caminho (`.id`, `.created_at`) substituído por placeholder, podendo ainda asseverar o formato do valor redigido via filtro ([insta — Redactions](https://insta.rs/docs/redactions/)). A alternativa estrutural é **congelar a fonte de não-determinismo**: Jest recomenda mockar `Date.now()` ("You're responsible for making sure your generated snapshots do not include platform specific or other non-deterministic data") — para o N3, isso significa injetar relógio e gerador de chave `WF-<hex>` determinísticos no harness, o que casa com a arquitetura de "decisões por tabela" do CLI.

**Ordem de chaves.** JSON define objeto como **coleção não-ordenada** ("An object is an unordered collection of zero or more name/value pairs" — [RFC 8259, §4](https://datatracker.ietf.org/doc/html/rfc8259)); comparar texto cru faz o teste depender de detalhe de serialização. Soluções: comparação semântica (parse + deep-equal), canonicalização com chaves ordenadas na gravação, ou — para coleções com ordem não-determinística — redação ordenada (o `sorted_redaction` do insta existe exatamente para "non deterministic serialization order", [insta — Sorted Redactions](https://insta.rs/docs/redactions/)).

**Granularidade e revisão.** Snapshots grandes demais viram "aprova sem ler" — Jest recomenda mantê-los curtos e focados e cita tooling de enforcement (`no-large-snapshots`, `snapshot-diff`) para combater "the habit of regenerating snapshots when test suites fail instead of examining the root causes" ([Jest — Best Practices](https://jestjs.io/docs/snapshot-testing)).

### 3.3 Síntese para o N3

O envelope é um alvo ideal de golden testing (JSON serializável, fronteira nítida), com três adaptações: (i) comparação **semântica**, nunca textual (RFC 8259); (ii) relógio e gerador de chave injetados como determinísticos no harness + redaction com asserção de formato para o que não puder ser congelado (`plano_hash`, `expira_em`, chave `WF-<16 hex>`); (iii) goldens commitados, revisados como código, atualizáveis só por flag explícita, com CI falhando em drift.

---

## 4. (d) Suítes de conformidade independentes como modelo industrial

### 4.1 JSON-Schema-Test-Suite — o modelo mais próximo do nosso caso

Estrutura documentada no README oficial ([JSON-Schema-Test-Suite](https://github.com/json-schema-org/JSON-Schema-Test-Suite)):

- **Testes são dados, não código:** "language agnostic and should require only a JSON parser"; a conversão em testes executáveis é trabalho de cada implementador (o "test runner" é externo ao repo da suíte).
- **Terminologia formal:** *test suite* (o repo inteiro) → *test case* (um schema + descrição + array de *tests*) → *test* (descrição, `data`, `valid` booleano). Cada teste é um julgamento binário: a implementação concorda ou não com o veredito declarado.
- **Versionamento por diretório:** um subdiretório por versão da spec (draft-03 … 2020-12), mais `latest/` como symlink para a mais recente; drafts antigos "frozen" (sem backport de testes novos). Consumo recomendado: **git submodule/subtree pinado** ("The `main` branch is always stable").
- **Tiers de obrigatoriedade:** `optional/` (comportamento não exigido pela spec) e `proposals/` (testes voláteis de propostas em desenvolvimento — "implementations claiming to support the proposal are expected to pass its tests").
- **Invariantes auto-verificadas:** a suíte garante propriedades sobre si mesma (todo arquivo de teste é JSON válido; todo `schema` é schema válido na versão correspondente) e tem sanity checks próprios ("sanity checks in place for testing the test suite", rodados em CI).
- **Escopo honesto:** "should not be confused with a style guide... tests exist solely to exercise behavior prescribed by the specification" — a suíte testa a spec, não bom gosto.

**"Certificação" = relatório público contínuo, não selo único.** O projeto Bowtie executa a suíte contra dezenas de implementações e publica o placar por dialeto (ex.: 368 casos / 1257 testes, com contagens de falha por implementação — ajv: 241 testes falhos no dialeto filtrado) ([Bowtie report](https://bowtie.report)). Não há cerimônia de certificação: a implementação é "conforme" na medida do seu placar público e reproduzível contra a suíte pinada.

### 4.2 test262 — o modelo mais maduro

A suíte oficial de conformidade do ECMAScript (norma ECMA TR/104) declara como meta "cover every observable behavior specified" ([tc39/test262](https://github.com/tc39/test262)). Mecânica relevante ([INTERPRETING.md](https://github.com/tc39/test262/blob/master/INTERPRETING.md) e [Test262 Technical Rationale Report](https://github.com/tc39/test262/wiki/Test262-Technical-Rationale-Report,-October-2017)):

- **Metadados por teste em frontmatter YAML** (`flags: [module]`, `raw`, `includes`...) — o teste carrega sua própria configuração de execução; o harness é genérico e interpreta os metadados.
- **Condições de execução normatizadas fora do código dos testes** (INTERPRETING.md): cada teste roda em realm novo; arquivos de harness são carregados antes salvo flag `raw`. Ou seja: **o protocolo de execução é especificado como documento**, permitindo múltiplos runners independentes (Node, Python, web, C++).
- **Runners voluntários e múltiplos:** a suíte não executa nada sozinha; a conformidade de cada engine é medida por harnesses mantidos separadamente, com dashboards públicos de resultado (modelo idêntico ao Bowtie).

### 4.3 ACID tests — o contraexemplo didático

Os Acid tests (Acid1/2/3, Web Standards Project) verificavam conformidade de browsers por **renderização contra imagem de referência** — um único artefato fixo, passa/falha visual ([Wikipedia — Acid2](https://en.wikipedia.org/wiki/Acid2), [Wikipedia — Acid3](https://en.wikipedia.org/wiki/Acid3)). Lição útil ao N3: a suíte Acid era pequena e binária, mas **não era granular nem diagnóstica** — falhava sem dizer qual comportamento violou; e foi aposentada quando a web passou a exigir cobertura comportamental exaustiva (a função migrou para suites granulares tipo test262/WPT). Para a bancada N3: preferir muitos cenários pequenos com veredito individual a um "megatest" único.

### 4.4 Padrões extraídos (o que as três têm em comum)

1. Suíte vive em artefato/versionamento **independente da implementação** (repo próprio; consumo pinado por submodule/commit).
2. Testes são **dados declarativos** com veredito ou expectativa embutida; o harness é genérico e separado.
3. **Metadados por teste** (frontmatter, `valid`, flags) configuram a execução — nada de convenção implícita.
4. **Tiers** obrigatório/opcional/proposta permitem evoluir a spec sem quebrar a certificação.
5. **Auto-verificação da suíte** (invariantes + sanity checks em CI) — a suíte que testa o implemento também é testada.
6. Conformidade é **relatório reproduzível** (implementação × versão da suíte → placar), não cerimônia.

---

## 5. (e) Contract testing (Pact e afins) aplicável CLI↔API

**O modelo Pact.** Consumer-driven contracts: o consumidor escreve testes contra um mock do provider; as interações esperadas são gravadas num **pact file**; o provider verifica o pact contra sua implementação real; os resultados são publicados num Broker que monta a **matriz de compatibilidade** (versão consumidor × versão provider × sucesso) ([Pact Docs — can-i-deploy / Matrix](https://docs.pact.io/pact_broker/can_i_deploy)). O deploy é bloqueado por gate binário (`can-i-deploy`, exit 0/1) — a certificação é contínua e versionada pelos dois lados.

**Aplicabilidade ao N3 — onde encaixa e onde não encaixa.**

- **Encaixa perfeitamente na ponta consumidora:** o CLI do N3 é um consumidor da API alvo. Rodar o binário contra um mock e gravar as interações esperadas é exatamente o consumer-side do Pact — e o mock "dirigido pelo ODG" da bancada τ-style (INS-40..42) é o análogo local do mock server. Os envelopes gravados nos cenários funcionam como pact files de fato.
- **Não encaixa na ponta provedora:** verificação provider-side exige cooperação do provider (rodar a verificação contra a API real com estados controlados). Para APIs de terceiros sem sandbox controlável (caso Tiny), não há quem rode a verificação — **a fidelidade do mock à API real fica sem procedimento padrão na literatura de Pact** (lacuna registrada abaixo). A mitigação disponível vem de outra tradição: testar a API real contra sua especificação com geração automática de casos (Schemathesis faz property-based testing de APIs contra OpenAPI — [GitHub — schemathesis/schemathesis](https://github.com/schemathesis/schemathesis)); como a API alvo não tem OpenAPI, o ODG do N1 teria que fazer o papel da spec — caminho inédito, a validar em bancada.
- **O gate versionado transplanta direto:** a ideia "can-i-deploy" — bloquear release por veredito binário de uma matriz (versão do CLI × versão da suíte × versão do envelope) — é o modelo de gate de release do N3, sem necessidade de Broker: a matriz local é um arquivo de resultados versionado.

---

## Instruções candidatas a requisito N3-R

Cada instrução é normativa e testável, ancorada no achado com fonte. Numeração provisória desta frente (F1-x); o coordenador reenumera como N3-R-xxx.

**Camada 1 — self-check de runtime**

1. **F1-1.** O CLI DEVE validar todo envelope contra o `envelope.schema.json` vigente antes de emiti-lo na stdout, com validador compilado uma única vez na inicialização do processo. (Âncora: §1.2 — [Ajv standalone](https://ajv.js.org/standalone.html), [OpenJS/Ajv v7](https://openjsf.org/blog/project-news-ajv-version-7-big-changes-and-improvements).)
2. **F1-2.** Uma violação de schema na própria saída do CLI DEVE ser tratada como erro interno: nada do envelope inválido vai para stdout; diagnóstico vai para stderr com exit code dedicado e documentado. (Âncora: §1.1 + §2 — separação de canais [clig.dev](https://clig.dev/); classes de código [sysexits](https://man.openbsd.org/sysexits).)

**Camada 2 — meta-testes da superfície**

3. **F1-3.** A bancada DEVE ter meta-teste que caminha a árvore completa de comandos e, para cada folha executável, assevera: stdout é JSON válido em modo máquina, o documento valida contra o schema do outcome correspondente, e stderr não vaza para stdout. (Âncora: §2 — [gh formatting](https://cli.github.com/manual/gh_help_formatting), [clig.dev Output](https://clig.dev/).)
4. **F1-4.** Todo comando do CLI DEVE responder a `--help` com exit 0 e saída não-vazia, e a bancada DEVE verificar isso para 100% dos nós da árvore. (Âncora: §2 — [clig.dev Help](https://clig.dev/); convenção `--help --json` de mercado: [metabase-cli](https://github.com/metabase/metabase-cli).)
5. **F1-5.** Todo exit code do CLI DEVE constar de tabela documentada coerente com as classes de `sysexits` (ex.: 64 uso, 65 dados, 70 interno), e cada cenário da bancada DEVE declarar o exit code esperado e o harness DEVE asserir o código real. (Âncora: §2 — [sysexits](https://man.openbsd.org/sysexits), [clig.dev](https://clig.dev/).)
6. **F1-6.** O documento de introspecção offline do CLI (análogo ao `saidas_n2.introspeccao_gerada` do N2) DEVE validar contra seu próprio schema e DEVE ser cruzado com a árvore real de comandos em meta-teste (toda folha introspetada existe; toda folha existente é introspetável). (Âncora: §2 — superfície auto-descritiva do [gh](https://cli.github.com/manual/gh_help_formatting) e `agent-guide` do [pscale](https://planetscale.com/docs/cli/agent-guide).)

**Camada 3 — goldens**

7. **F1-7.** Envelopes esperados dos cenários DEVEm ser gravados como goldens versionados, commitados e revisados como código no review. (Âncora: §3.1 — [Jest Best Practices](https://jestjs.io/docs/snapshot-testing).)
8. **F1-8.** A comparação com goldens DEVE ser semântica (parse + comparação estrutural profunda), nunca textual; quando textual for inevitável, a serialização DEVE ser canônica (chaves ordenadas). (Âncora: §3.2 — [RFC 8259 §4](https://datatracker.ietf.org/doc/html/rfc8259), [insta sorted redactions](https://insta.rs/docs/redactions/).)
9. **F1-9.** Toda fonte de não-determinismo do envelope (relógio, gerador de chave `WF-<16 hex>`, UUIDs) DEVE ser injetável/determinística no harness da bancada; o que não puder ser congelado DEVE ser coberto por redaction com asserção de formato (ex.: pattern da chave, `Any<Date>`), nunca por exclusão silenciosa do campo. (Âncora: §3.2 — [Jest Property Matchers + determinismo](https://jestjs.io/docs/snapshot-testing), [insta redactions](https://insta.rs/docs/redactions/).)
10. **F1-10.** Goldens DEVEm ser atualizáveis apenas por flag/comando explícito de regeneração (padrão `-update`/`-u`); o modo padrão e o CI DEVEm falhar em qualquer drift, e snapshots novos NÃO DEVEm ser criados implicitamente em CI. (Âncora: §3.1 — [Go golden -update](https://ieftimov.com/posts/testing-in-go-golden-files/), [Jest — snapshots não escritos em CI](https://jestjs.io/docs/snapshot-testing).)

**Camada 4 — suíte de conformidade independente**

11. **F1-11.** A bancada do N3 DEVE ser uma suíte de conformidade em que cenários são **dados declarativos** (arquivos próprios, não código do CLI), cada um com metadados executáveis: descrição, setup do mock, comando, outcome esperado, exit code esperado. O harness DEVE ser genérico e interpretar os metadados. (Âncora: §4.1 — [JSON-Schema-Test-Suite, estrutura e runner](https://github.com/json-schema-org/JSON-Schema-Test-Suite); §4.2 — [test262 INTERPRETING.md](https://github.com/tc39/test262/blob/master/INTERPRETING.md).)
12. **F1-12.** A suíte DEVE separar cenários em tiers de obrigatoriedade (obrigatório / opcional / proposta), e o veredito de conformidade DEVE considerar apenas o tier obrigatório. (Âncora: §4.1 — `optional/` e `proposals/` da [JSON-Schema-Test-Suite](https://github.com/json-schema-org/JSON-Schema-Test-Suite).)
13. **F1-13.** A suíte DEVE ter invariantes auto-verificadas em CI: todo cenário é válido contra o meta-schema da suíte e todo envelope esperado nele é válido contra o `envelope.schema.json` — a suíte que certifica o CLI também é testada. (Âncora: §4.1 — "sanity checks in place for testing the test suite", [JSON-Schema-Test-Suite](https://github.com/json-schema-org/JSON-Schema-Test-Suite).)
14. **F1-14.** O veredito da bancada DEVE ser emitido como relatório reproduzível que registra o par (versão do CLI × versão da suíte × versão do envelope schema), com resultado por cenário — conformidade é placar público, não cerimônia. (Âncora: §4.1 — [Bowtie](https://bowtie.report); §4.2 — dashboards test262, [tc39/test262](https://github.com/tc39/test262).)
15. **F1-15.** A suíte DEVE ser versionada de forma independente do binário e pinada por referência exata (commit/tag) em cada execução registrada. (Âncora: §4.1 — consumo por submodule pinado, "main is always stable", [JSON-Schema-Test-Suite](https://github.com/json-schema-org/JSON-Schema-Test-Suite).)
16. **F1-16.** Cenários DEVEm ser granulares e diagnósticos (um comportamento verificável por cenário, veredito individual) — não um megatest binário único. (Âncora: §4.3 — contraexemplo Acid, [Acid2](https://en.wikipedia.org/wiki/Acid2)/[Acid3](https://en.wikipedia.org/wiki/Acid3).)

**Camada 5 — contrato CLI↔API e gate de release**

17. **F1-17.** O mock de API da bancada DEVE ser dirigido pelo ODG (endpoints, envelopes e erros documentados no N1), e as interações gravadas nos cenários DEVEm ser preservadas como artefatos de contrato do lado consumidor (pact files de fato). (Âncora: §5 — consumer-side do [Pact](https://docs.pact.io/pact_broker/can_i_deploy).)
18. **F1-18.** O release do CLI DEVE ser bloqueado por gate binário estilo `can-i-deploy`: suíte tier-obrigatório verde + gate parse+envelope 0 violações + zero drift de goldens, respondido por exit code; o gate PODE nascer em modo informativo (dry-run, exit sempre 0) antes de virar bloqueante. (Âncora: §1.3/§5 — [Pact can-i-deploy](https://docs.pact.io/pact_broker/can_i_deploy); precedente local `tests/bench/2026-08-12-n2-v033-envelope-er/execucao/validacao-envelope.txt`.)

---

## Lacunas registradas nesta frente

- **L-F1-1 (fidelidade do mock):** a literatura de contract testing (Pact) assume provider cooperativo para verificação provider-side. Para APIs de terceiros sem sandbox controlável (caso Tiny), não há procedimento padrão citado para certificar que o mock dirigido pelo ODG é fiel à API real. Mitigação candidata (testar a API real contra o ODG como se fosse spec, estilo [Schemathesis](https://github.com/schemathesis/schemathesis)) é inédita no projeto — a validar em bancada.
- **L-F1-2 (modelo de suíte para CLIs):** as suítes de conformidade industriais encontradas cobrem linguagens (test262), schemas (JSON-Schema-Test-Suite) e renderização (Acid); **não foi encontrada conformance suite independente para CLIs** como artefato reutilizável (gh, stripe-cli e pscale verificam internamente). A bancada N3 será transposição do modelo de §4.4, não adoção de padrão pronto.
- **L-F1-3 (versionamento de goldens entre versões do envelope):** Jest e a tradição Go silenciam sobre política de goldens quando o formato versionado muda (goldens por versão do schema? migração em massa?). Decisão de design N3.
- **L-F1-4 (exit codes por outcome do envelope):** `sysexits` cobre classes genéricas; o mapeamento dos outcomes específicos do N2 (`previa` aguardando decisão, `erro_negocio` retentável, estado `incerto`) para códigos concretos não tem convenção industrial encontrada. Decisão de design N3, a normatizar na spec.

---

## Fontes

Web (acessadas em 2026-08-12):
- [JSON-Schema-Test-Suite — README oficial](https://github.com/json-schema-org/JSON-Schema-Test-Suite)
- [Bowtie — relatório público de conformidade JSON Schema](https://bowtie.report)
- [tc39/test262 — Official ECMAScript Conformance Test Suite](https://github.com/tc39/test262)
- [test262 — INTERPRETING.md](https://github.com/tc39/test262/blob/master/INTERPRETING.md)
- [test262 — Technical Rationale Report (wiki)](https://github.com/tc39/test262/wiki/Test262-Technical-Rationale-Report,-October-2017)
- [Wikipedia — Acid2](https://en.wikipedia.org/wiki/Acid2) · [Wikipedia — Acid3](https://en.wikipedia.org/wiki/Acid3)
- [Ajv — Standalone validation code](https://ajv.js.org/standalone.html)
- [OpenJS Foundation — Ajv v7: big changes and improvements](https://openjsf.org/blog/project-news-ajv-version-7-big-changes-and-improvements)
- [GitHub — python-jsonschema/check-jsonschema](https://github.com/python-jsonschema/check-jsonschema)
- [Jest — Snapshot Testing (docs oficiais)](https://jestjs.io/docs/snapshot-testing)
- [insta — Redactions (incl. sorted redactions)](https://insta.rs/docs/redactions/)
- [Ivo Ieftimov — Testing in Go: Golden Files](https://ieftimov.com/posts/testing-in-go-golden-files/)
- [Luca Pette — Writing integration tests for a Go CLI application](https://lucapette.me/writing/writing-integration-tests-for-a-go-cli-application/)
- [LogRocket — Advanced unit testing patterns in Go (goldie)](https://blog.logrocket.com/advanced-unit-testing-patterns-go/)
- [RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format](https://datatracker.ietf.org/doc/html/rfc8259)
- [clig.dev — Command Line Interface Guidelines](https://clig.dev/)
- [OpenBSD man — sysexits](https://man.openbsd.org/sysexits)
- [GitHub CLI manual — gh formatting](https://cli.github.com/manual/gh_help_formatting)
- [PlanetScale Docs — CLI agent-guide](https://planetscale.com/docs/cli/agent-guide)
- [Stripe — CLI Reference](https://docs.stripe.com/cli)
- [metabase/metabase-cli — convenção `--help --json` (sinal de mercado)](https://github.com/metabase/metabase-cli)
- [openrouter-cli — padrões agent-friendly (fonte secundária de mercado)](https://github.com/mrgoonie/openrouter-cli/blob/main/plans/reports/researcher-260417-1441-cli-agent-friendly-patterns.md)
- [Pact Docs — can-i-deploy / Pact Matrix](https://docs.pact.io/pact_broker/can_i_deploy)
- [GitHub — schemathesis/schemathesis](https://github.com/schemathesis/schemathesis)

Locais:
- `metodologia/nucleo-2/formato/envelope.schema.json` (v0.2, normativo)
- `tests/bench/2026-08-12-n2-v033-envelope-er/execucao/validacao-envelope.txt` (precedente de gate parse+envelope)
- `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml` (contrato de referência)
- `memory-bank/activeContext.md:7-29` (estado N2 v0.3.3, envelope v0.2, plano da bancada τ-style INS-40..42)
