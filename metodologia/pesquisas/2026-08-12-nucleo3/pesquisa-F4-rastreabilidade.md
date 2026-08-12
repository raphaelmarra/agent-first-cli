# Pesquisa F4 — Rastreabilidade requisito→teste e verificação independente

**Data:** 2026-08-12
**Frente:** F4 do estudo pré-N3 (Pesquisa F — "métodos de implementação e verificação para o CLI do N3")
**Método:** pesquisa web (fontes acessadas de fato, citadas inline) + análise ancorada nos artefatos locais do projeto (envelope normativo N2, bancada τ-bench em `tests/bench/`, regra scenario-testbench).
**Escopo:** como garantir que cada requisito da spec N3 (futuros `N3-R-xxx`) tem teste e que cada teste verifica um requisito — cobrindo: (a) RTM leve inspirada em DO-178C/ISO 26262; (b) specification-by-example/BDD — quando ajuda e quando vira teatro; (c) suíte derivada independentemente da spec (IV&V, conformance certification, golden master); (d) auditoria adversarial afirmação-por-afirmação; (e) numeração e versionamento de requisitos.

---

## 0. Ponto de partida ancorado

O projeto já tem três peças da disciplina, sem a espinha dorsal que as liga:

- **Cenário antes de execução** — regra scenario-testbench: "`cenario.md` commitado antes de rodar" (`AGENTS.md`, regras do projeto). É o embrião de "teste derivado da spec, não da implementação".
- **Envelope normativo com palavras-chave** — `metodologia/nucleo-2/formato/envelope.schema.json` já carrega normas em prosa ("Retry cego seguro APENAS para read-only", linha 124), mas **sem IDs de requisito nem palavras-chave RFC 2119 sistematizadas**.
- **Casos como evidência imutável** — relatórios datados em `casos/` e `tests/bench/` nunca são reescritos (regra do projeto). É o embrião de audit trail.

O que falta e esta frente cobre: a spec v0 do N3 terá requisitos numerados (`N3-R-xxx`); a pergunta é como garantir, estruturalmente, que "toda cláusula normativa TEM teste e todo teste TEM cláusula" — e quem verifica isso sem ser o próprio implementador.

---

## 1. (a) RTM leve: o que DO-178C e ISO 26262 realmente exigem (e o que sobra para projeto pequeno)

### 1.1 Achados

**O núcleo é bidirecionalidade, não a matriz em si.** DO-178C exige rastreabilidade bidirecional: cada requisito de alto nível (HLR) liga a requisitos de baixo nível (LLR), cada LLR ao código, e cada caso de teste de volta ao requisito que verifica — para DAL A, "every test case must trace back to the requirement it verifies. Gaps are not acceptable" ([Reqlume, DO-178C Requirements Traceability: A Practical Guide](https://reqlume.com/blog/do-178c-requirements-traceability-guide); visão geral em [Jama Software, What Is DO-178C?](https://www.jamasoftware.com/requirements-management-guide/aerospace-and-defense/do-178c/)). As duas direções respondem perguntas diferentes e é essa a lição transferível:

- **Forward coverage:** todo requisito tem ao menos um teste → nada é declarado sem ser verificado.
- **Backward coverage:** todo teste mapeia para ao menos um requisito → não existe "test theatre" (teste que não verifica nada do escopo) — o termo é usado literalmente na fonte.

**Cobertura de requisitos ≠ cobertura de código.** ISO 26262 Parte 6 deriva casos de teste por quatro rotas — análise de requisitos (recomendação mais forte em todo ASIL), classes de equivalência, valores de fronteira, error guessing ([GSAS/Razorcat, ISO 26262 Part 6 Unit Testing Requirements](https://gsasindia.com/blog/razorcat-iso-26262-unit-testing-checklist)). A análise de requisitos em primeiro lugar significa: o teste nasce da cláusula, e cobertura estrutural (MC/DC etc.) é camada separada que detecta funcionalidade não-intencional — código que existe sem requisito. Para o N3, a métrica primária é cobertura de requisitos; cobertura de código é sinal auxiliar para achar "funcionalidade surpresa" (o dual exato do que DO-178C chama de "absence of unintended functionality", [preprints.org, análise DO-178C §5.5](https://www.preprints.org/frontend/manuscript/2c7ad0da8f48187e6a4f1eeed9b9f4e4/download_pub)).

**O rigor escala por criticidade — e projeto pequeno escolhe o degrau.** DO-178C gradua por DAL: DAL A exige cadeia completa HLR→LLR→código→teste com MC/DC; DAL C já dispensa auditoria estrita de rastro ao código; DAL D mantém "traceability at the requirement level" com rigor de verificação reduzido ([Reqlume](https://reqlume.com/blog/do-178c-requirements-traceability-guide)). Não é tudo-ou-nada: o padrão consagrado admite "rastro requisito↔teste, sem rastro requisito→código" como degrau legítimo — exatamente o tamanho certo para a spec N3.

**Os 4 modos de falha documentados valem sem ferramenta nenhuma** ([Reqlume, Common Pitfalls](https://reqlume.com/blog/do-178c-requirements-traceability-guide)):

1. **Requisito órfão** — requisito sem teste = achado de auditoria imediato ("a system has a requirement that is not verified").
2. **Teste sem rastro** — testes criados pelo desenvolvedor que não mapeiam a requisito são "noise" e sinal de controle de configuração pobre.
3. **Link envelhecido (stale)** — requisito revisado, teste não: o link sobrevive mas representa contrato vencido. A contramedida consagrada é o **suspect link**: qualquer mudança em campo significativo do requisito marca os links a jusante para re-revisão.
4. **Matriz em planilha mantida à mão** — "no enforcement, no cycle detection, no automated suspect flagging"; a falha não é o formato, é a ausência de mecanismo. Tradução para projeto pequeno em git: a RTM deve ser **gerada por script** (extrair IDs da spec, extrair citações nos testes, reportar as duas coberturas), nunca mantida manualmente — manual envelhece, gerado roda no CI.

**Prática processual:** "run a coverage report before every design review. Any requirement with 0% coverage is a finding waiting to happen" ([Reqlume](https://reqlume.com/blog/do-178c-requirements-traceability-guide)) — rastreabilidade é disciplina contínua, não entrega de fim de projeto.

### 1.2 O que sobra como "RTM leve" para o N3

Requisito com ID único e estável → cada teste cita o ID no próprio nome/código → script gera a matriz e falha o build com requisito órfão ou teste sem cláusula → mudança em cláusula marca testes ligados como suspeitos. Nada de LLR/código na cadeia (degrau DAL C/D); nada de ferramenta ALM.

---

## 2. (b) Specification-by-example / BDD: quando ajuda, quando é teatro

### 2.1 Achados

**O valor do BDD é a descoberta colaborativa, não a sintaxe Given/When/Then.** O catálogo de anti-padrões mais direto encontrado lista como os mais danosos: escrever Gherkin depois do desenvolvimento ("the team gains syntax but misses discovery"), descrever mecânica de UI em vez de comportamento de negócio, mega-bibliotecas de steps genéricos, acoplamento entre cenários, e — o nomeado explicitamente — **documentation theater**: "stale green feature files" que dão falsa confiança; suíte verde não é prova de entendimento compartilhado ([QAJobFit, BDD anti-patterns to avoid](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid); corrob. [TestQuality, Gherkin best practices and pitfalls](https://testquality.com/cucumber-and-gherkin-language-best-practices/)).

**Três anti-padrões são diretamente pertinentes ao N3:**

1. **Expected value derivado do mesmo algoritmo da produção.** "Step definitions that calculate expected prices with the same algorithm as production can reproduce the defect" ([QAJobFit §6](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid)). Para a bancada do N3: se o oráculo do teste (o que o envelope deveria conter) for computado pela mesma lógica do runtime, o teste certifica o bug. O oráculo deve ser derivado independentemente — da spec/contrato, idealmente por fixture literal.
2. **Mock que contorna a regra = pass decorativo.** "A mock that bypasses the rule creates a decorative pass" ([QAJobFit §10](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid)). Para a bancada τ-bench: o mock de API deve implementar a spec da API (o ODG/contrato N2 — incluindo cod 30 polissêmico, `Retry-After`, timeout pós-escrita), não espelhar o que o CLI espera receber; senão o teste prova que CLI e mock concordam, não que o CLI está certo.
3. **Cenário como inventário exaustivo vira ruído.** Exemplos ensinam regras; varredura combinatória pertence a camadas mais baixas (property-based, parametrizado); "scenario count as a quality metric... rewards duplication and discourages deletion" ([QAJobFit §13](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid)).

**Quando ajuda de verdade:** quando há um humano (ou agente orquestrador) que precisa ler a especificação do comportamento — cenários de negócio da bancada, disposições HITL, prévia confirmável. Verificação prática de saúde: "If nothing can change, the session may be documentation rather than discovery" ([QAJobFit §1](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid)). Quando o "consumidor" da especificação é só o test runner, Gherkin é overhead de parsing sem benefício — teste parametrizado com ID de requisito cumpre melhor.

### 2.2 Conclusão para o N3

BDD/Gherkin **não** é a espinha dorsal da verificação do N3 (a espinha é RTM + suíte de conformidade, seções 1 e 3). Papel legítimo: os cenários da bancada τ-bench como documentação executável legível por humano — desde que cenários sejam independentes (sem estado herdado, rodáveis isolados/em paralelo, [QAJobFit §9](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid)) e revisados quando a regra muda (senão viram "stale green").

---

## 3. (c) Suíte derivada independentemente da spec: como a indústria separa quem testa de quem implementa

### 3.1 Achados

**IEEE 1012 formaliza a independência em três eixos.** IV&V (Independent V&V) é V&V executado por grupo "technically, managerially, and financially independent" do desenvolvedor. Independência **técnica** = o verificador "formulate its own understanding of the problem", usa ferramentas próprias, e — formulação decisiva — procura ativamente razões para o sistema estar errado (falsificação), porque "developers can find it difficult to imagine flaws in their own system" ([IEEE-USA, Trustworthy Evidence for Trustworthy Technology](https://ieeeusa.org/assets/public-policy/committees/aipc/IEEE_Trustworthy-Evidence-for-Trustworthy-Technology_Sept22.pdf); [SEI/Carnegie Mellon, Incorporating Agile Principles into IV&V](https://www.sei.cmu.edu/blog/incorporating-agile-principles-into-independent-verification-and-validation/); tabela de formas de IV&V com graus de independência em [SCIRP, Lessons Learned from Practical IV&V Based on IEEE 1012](https://www.scirp.org/html/23958.html)). Ponto importante da tabela de formas: independência é **espectro** (classical/modified/integrated/internal/embedded) — mesmo "internal" (mínima nos três eixos) é forma reconhecida. Um projeto pequeno não contrata um segundo time; ele instancia independência *técnica* por processo.

**Testes derivados da especificação, não da implementação — para eliminar confirmation bias.** A formulação mais nítida encontrada: "Tests are generated from the requirements specification — not from the implementation. This eliminates confirmation bias: agents test what the system is _supposed_ to do, not what it currently does" ([50 Ants, Independent V&V](https://independentverificationandvalidation.com/) — vendor, mas a formulação é o princípio consagrado). É a regra scenario-testbench do projeto ("cenario.md commitado antes de rodar") generalizada: a suíte nasce da spec, com o implementador fora da sala.

**W3C operacionaliza "independente" com critério verificável.** Para sair de Candidate Recommendation, o CSS 2.1 exigiu "at least two independent, interoperable implementations of each feature", definindo *independent*: "each implementation must be developed by a different party and cannot share, reuse, or derive from code used by another qualifying implementation" ([W3C, CSS 2.1 Candidate Recommendation Exit Criteria](https://www.w3.org/Style/css2-updates/draft-PR-CSS21-201103XX/css2.pdf); ver também [W3C, Test Development FAQ](https://www.w3.org/QA/WG/2005/01/test-faq)). O mecanismo: a spec só se consolida quando duas leituras independentes dela produzem o mesmo comportamento — o teste de verdade da não-ambiguidade da spec. Para o N3, o análogo acessível: um **executor isolado** (o projeto já usa essa figura no ciclo de aperfeiçoamento — `metodologia/ciclo-aperfeicoamento.md`) implementa/verifica a partir só da spec; divergência entre as duas leituras evidencia ambiguidade da spec, não só bug do CLI.

**Conformance certification institucionaliza o segundo verificador.** Padrões industriais separam: (1) suíte de teste de conformidade publicada junto com a spec, (2) auto-teste do implementador, (3) validação por terceira parte independente. O DMTF DASH: empresa auto-testa com a Conformance Test Suite e submete resultados assinados a um "Conformance Program Administrator (an independent third party) for validation" ([DMTF, DASH Conformance Program](https://www.dmtf.org/conformance/dash)). ODVA/DeviceNet exige submissão a lab independente após auto-teste ([DeviceNet Conformance Test & Procedure](https://modbusbacnet.wordpress.com/2012/08/07/devicenet-conformance-test-procedure/)). NIST: a suíte de conformidade deve ser "platform independent, non-biased, objective" ([NIST, ebXML Test Framework white paper](https://www.nist.gov/document/ebxml-test-frameworkpdf)). E há o contra-exemplo honesto: a spec ICNLI declara "conformance is currently self-declared. There is no automated test suite... This is a known gap" ([ICNLI Specification v2.0, §13.5](https://icnli.org/icnli-specification/)) — uma spec MUST sem suíte é declaração de intenção, não contrato verificado.

**Golden master tem duas naturezas — e só uma serve à verificação contra spec.** O mecanismo comum de "Golden Master / Snapshot / Characterization / Approval testing" é rodar o software, capturar a saída e comparar depois ([Emily Bache, Why we should be saying 'Approval Testing' instead of 'Golden Master'](https://coding-is-like-cooking.info/2021/03/why-we-should-be-saying-approval-testing-instead-of-golden-master/)). Mas há uma distinção de origem: **characterization test** descreve "the actual behavior of the code without worrying about intent" ([Mark Pearl, Setting up the Golden Master](https://blog.markpearl.co.za/Setting-Up-The-Golden-Master); [Fabrizio Duroni, Golden master testing](https://www.fabrizioduroni.it/blog/post/2018/03/20/golden-master-test-characterization-test-legacy-code)) — ferramenta de código legado, que **congela inclusive os bugs**. Já **approval testing** pressupõe um humano que *aprova* a saída como correta. Para o N3: golden masters (fixtures de envelope JSON) só têm valor de verificação se **derivados da spec/contrato N2 e aprovados contra ela** — nunca capturados do comportamento observado do CLI. Golden master capturado da implementação é characterization test: útil contra regressão, inútil contra erro de especificação.

### 3.2 Conclusão para o N3

A independência viável num projeto conduzido por agentes é **processual**: (1) cenário/teste derivado da spec commitado antes da implementação (já é regra); (2) executor/verificador isolado sem acesso ao código do CLI, trabalhando só da spec (a figura já existe no ciclo de aperfeiçoamento); (3) oráculos como fixtures literais derivadas da spec, não computadas; (4) divergência implementação↔leitura-independente registrada como achado sobre a spec.

---

## 4. (d) Auditoria adversarial afirmação-por-afirmação

### 4.1 Achados

**Existe padrão formal para "toda cláusula normativa vira afirmação testável": o Test Assertion da OASIS.** Uma test assertion é "a testable or measurable expression for evaluating the adherence of an implementation to a normative statement in a specification" — camada intermediária entre spec e suíte de testes ([OASIS TAG, Test Assertions Guidelines v1.0](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html)). Estrutura (partes núcleo):

- **Identifier** — único, facilita o mapeamento afirmação↔cláusula.
- **Normative Source** — "identifies the precise specification requirements or normative statements that the test assertion is addressing"; idealmente cada cláusula normativa é unicamente identificada (daí a necessidade de IDs de requisito na spec — seção 5).
- **Target** — o que está sob teste (para o N3: o CLI, a bancada, o journal...).
- **Predicate** — expressão booleana, redigida **sem** o MUST (o nível de prescrição sai do predicado e vira campo próprio): "The predicate is worded as an assertion, not as a requirement".
- **Prescription Level** — mandatory (MUST/MUST NOT) / preferred (SHOULD) / permitted (MAY), mapeando 1:1 às palavras-chave RFC 2119 ([OASIS TAG §3.2.1](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html)).

**Duas regras de granularidade diretamente aplicáveis.** (1) Cláusula composta vira duas assertions: "A widget MUST use exactly one AA battery encased in a battery holder" → dois predicados independentes, senão o teste não distingue qual metade falhou ([OASIS TAG §3.2.2](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html)). (2) Cláusula **parcialmente testável** se registra como interpretação declarada (maior: teste só conclui na falha; menor: só no sucesso) — nunca se finge cobertura total ([OASIS TAG §4.6](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html)). É a versão formal da regra do projeto "lacuna se registra, não se inventa" — aplicada à testabilidade.

**Efeito colateral documentado: escrever assertions melhora a spec.** "Any ambiguities, gaps, contradictions... can be noted as they become apparent during test assertion creation"; melhor resultado quando desenvolvidas em paralelo com a spec ou por outra parte com revisão dos autores ([OASIS TAG §2.1](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html)). A auditoria afirmação-por-afirmação é, portanto, também um método de revisão da spec — cada cláusula que não vira predicado booleano é um sinal de ambiguidade.

**O vocabulário normativo precisa ser declarado e usado com disciplina.** BCP 14 (RFC 2119 + RFC 8174) é o padrão de fato: MUST/SHOULD/MAY com semântica fixa; specs sérias declaram a convenção explicitamente e reservam o significado normativo à forma em maiúsculas (ex.: [W3C WAI-ARIA, seção Conformance](https://www.w3.org/TR/wai-aria-1.0/normative) — inclusive distinguindo seções normativas de informativas; [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119)). Sem isso, "deve" em prosa não é auditável.

**O checklist adversarial resultante** (síntese das fontes acima + pitfalls DO-178C da seção 1.1):

1. Extrair toda sentença com palavra-chave normativa da spec → cada uma tem ID e vira test assertion (predicado booleano + prescription level).
2. Para cada assertion: existe teste que a exerce? (forward) — incluindo as MUST NOT (proibições são as mais esquecidas).
3. Para cada teste: qual assertion/cláusula ele verifica? (backward) — teste sem cláusula é removido, promovido a requisito, ou classificado como teste de regressão caracterizado (declarado como tal).
4. Predicados compostos foram quebrados? Cláusulas parcialmente testáveis estão com interpretação declarada?
5. O oráculo do teste é independente da lógica da implementação? (seção 2.1, item 1)

---

## 5. (e) Numeração e versionamento de requisitos

### 5.1 Achados

**ID único, estável, sem significado estrutural.** A numeração por outline (1.2.3) "will renumber if a new [requirement is inserted]" — a discussão consagrada recomenda identificadores que não mudam quando o documento é reorganizado ([Software Engineering Stack Exchange, How to label software requirements?](https://softwareengineering.stackexchange.com/questions/191013/how-to-label-software-requirements)). O guia prático de RTM repisa: "Assign clear, unique identifiers to requirements and artifacts" ([SixSigma DSI, How to Make a RTM](https://sixsigmadsi.com/requirements-traceability-matrix/)). DO-178C na prática usa esquema por camada com prefixo (SYS-XXX, HLR-XXX, LLR-XXX) — "agree on... the identifier scheme" antes de escrever o primeiro requisito ([Reqlume, Practical Steps](https://reqlume.com/blog/do-178c-requirements-traceability-guide)). Para o N3: `N3-R-xxx` (prefixo de núcleo + natureza requisito + sequencial) já cumpre — desde que o número **nunca seja reatribuído** e requisito extinto fique marcado como tal (o projeto já tem a cultura: "nada se apaga", constituição gouve-os; ADRs usam "superseded").

**Qualidade do requisito individual é pré-condição da rastreabilidade.** INCOSE Guide to Writing Requirements (INCOSE-TP-2010-006-04, 5ª edição jul/2023): características C3 (unambiguous), C4 (complete), C5 (singular — uma afirmação por requisito), C7 (verifiable) ([edVirtus, INCOSE GtWR](https://www.edvirtus.com/courses/systems-engineering-and-project-management/requirements-writing/incose-guide-to-writing-requirements); resumo das 42 regras em [reqi.io](https://reqi.io/articles/incose-requirements-quality-42-rule-guide); formulação estruturada em [arXiv 2410.21288, INCOSE-derived structured requirement](https://arxiv.org/html/2410.21288v1)). C5 e C7 são exatamente o que permite o predicado booleano da seção 4: requisito não-singular ou não-verificável não vira teste sem distorção.

**Versionamento: o requisito muda, o ID fica, os links suspeitam.** O mecanismo consagrado não é "versão por requisito" para o consumidor externo, e sim: requisito revisado mantém ID, e mudança em campo significativo (título, descrição, critério de aceitação) **marca links a jusante como suspeitos** para re-revisão ([Reqlume, suspect links](https://reqlume.com/blog/do-178c-requirements-traceability-guide)). Ferramentas de ALM versionam item a item (major.minor por requisito, baseline no documento — [PTC Community, esquema major.minor por item](https://community.ptc.com/t5/Systems-Software-Engineering/Trigger-rule-for-quot-Versioning-quot-like-own-numbering-scheme/td-p/582169)), mas em texto plano + git a âncora natural é: a **versão da spec** (v0 → v1) é o baseline; o diff do git é o histórico; o que falta adicionar manualmente é só a regra de marcação de suspeito — um requisito editado entre baselines invalida a confiança dos testes citados até re-revisão.

**Baseline e release são eventos separados do requisito.** A numeração do documento (v0.1, v1.0) segue o ciclo de release da spec; os IDs internos são independentes dela — requisito N3-R-007 em v0.1 e em v2.0 é o mesmo requisito (ou explicitamente sucedido). Isso preserva referências cruzadas de outros artefatos (casos, ADRs, testes) através de bumps de versão.

---

## 6. Instruções candidatas a requisito N3-R

Formato: "o CLI / a bancada / a spec DEVE ...", cada uma ancorada em achado com fonte. Numeração local desta pesquisa (F4-I-xx); o coordenador remapeia para N3-R-xxx.

1. **A spec N3 DEVE atribuir a cada cláusula normativa um identificador único, estável e nunca reatribuído** (esquema `N3-R-xxx`), declarado antes do primeiro requisito; requisito extinto é marcado `superseded`, jamais removido ou renumerado. Âncoras: [StackExchange — outline numbering renumera](https://softwareengineering.stackexchange.com/questions/191013/how-to-label-software-requirements), [Reqlume — identifier scheme primeiro](https://reqlume.com/blog/do-178c-requirements-traceability-guide), [SixSigma DSI — unique IDs](https://sixsigmadsi.com/requirements-traceability-matrix/).
2. **A spec N3 DEVE declarar convenção de palavras-chave normativas estilo RFC 2119/BCP 14** (DEVE/DEVE NÃO/DEVERIA/PODE, com a forma convencionada reservada ao sentido normativo) e marcar seções normativas vs informativas. Âncoras: [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119), [W3C WAI-ARIA Conformance](https://www.w3.org/TR/wai-aria-1.0/normative), [OASIS TAG §3.2.1 — prescription level ↔ keyword](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html).
3. **Todo requisito N3-R DEVE ser singular e verificável** (uma afirmação testável por ID; requisito composto é quebrado em dois IDs). Âncoras: [INCOSE GtWR C5/C7](https://www.edvirtus.com/courses/systems-engineering-and-project-management/requirements-writing/incose-guide-to-writing-requirements), [OASIS TAG §3.2.2 — granularidade](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html).
4. **Todo teste da bancada DEVE citar, no próprio código ou nome, o(s) ID(s) N3-R que verifica** (backward coverage); teste sem cláusula é removido, promovido a requisito, ou explicitamente classificado como regressão caracterizada. Âncoras: [Reqlume — untraceable test cases / test theatre](https://reqlume.com/blog/do-178c-requirements-traceability-guide), [DO-178C via Jama](https://www.jamasoftware.com/requirements-management-guide/aerospace-and-defense/do-178c/).
5. **Toda cláusula DEVE/DEVE NÃO da spec N3 DEVE ter ao menos um teste que a exerce** (forward coverage = 100% das cláusulas mandatory); cláusula DEVERIA sem teste exige registro de decisão; cláusula não totalmente testável exige interpretação declarada (maior/menor) com direção do veredito conclusivo. Âncoras: [Reqlume — orphaned requirement = finding](https://reqlume.com/blog/do-178c-requirements-traceability-guide), [OASIS TAG §4.6 — partial testability](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html), [OASIS TAG §3.2.1 — prescription levels](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html).
6. **A RTM do N3 DEVE ser gerada por script** (extrair IDs da spec + citações nos testes → relatório das duas coberturas), executada em CI e antes de toda consolidação de versão; cobertura forward < 100% de cláusulas mandatory bloqueia a consolidação. Âncoras: [Reqlume — spreadsheet pitfall / coverage report before every review](https://reqlume.com/blog/do-178c-requirements-traceability-guide).
7. **Toda edição de cláusula normativa entre baselines DEVE marcar como suspeitos os testes que a citam**, até re-revisão explícita registrada (suspect link); a RTM gerada DEVE reportar suspeitos pendentes. Âncora: [Reqlume — stale links / automated suspect marking](https://reqlume.com/blog/do-178c-requirements-traceability-guide).
8. **A suíte de conformidade do N3 DEVE ser derivada da spec, não da implementação**: cenário (`cenario.md`) commitado antes da execução (regra scenario-testbench já vigente) e verificação final por executor isolado sem acesso ao código do CLI, trabalhando somente da spec; divergências entre as duas leituras são registradas como achados sobre a spec. Âncoras: [IEEE-USA/IEEE 1012 — independência técnica, falsificação](https://ieeeusa.org/assets/public-policy/committees/aipc/IEEE_Trustworthy-Evidence-for-Trustworthy-Technology_Sept22.pdf), [SCIRP — independência como espectro](https://www.scirp.org/html/23958.html), [W3C CSS 2.1 — "independent" definido operacionalmente](https://www.w3.org/Style/css2-updates/draft-PR-CSS21-201103XX/css2.pdf).
9. **O mock de API da bancada DEVE implementar o modelo da API (ODG/contrato N2), não o que o CLI espera receber** — incluindo os comportamentos adversos documentados (cod 30 polissêmico, 429/`Retry-After`, timeout pós-escrita); mock que contorna a regra sob teste invalida o cenário ("decorative pass"). Âncora: [QAJobFit §10 — mocking misuse](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid).
10. **Os oráculos dos testes (valores esperados, envelopes JSON de referência) DEVEM ser fixtures literais derivadas e aprovadas contra a spec/contrato** — nunca capturadas da saída observada do CLI nem computadas pela mesma lógica do runtime; golden master capturado da implementação só pode servir de characterization/regressão, declarado como tal. Âncoras: [QAJobFit §6 — mesmo algoritmo reproduz o defeito](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid), [Mark Pearl — characterization test não sabe a intenção](https://blog.markpearl.co.za/Setting-Up-The-Golden-Master), [Bache — approval vs golden master](https://coding-is-like-cooking.info/2021/03/why-we-should-be-saying-approval-testing-instead-of-golden-master/).
11. **Antes de cada consolidação de versão da spec N3, DEVE ocorrer auditoria afirmação-por-afirmação**: extrair todas as sentenças com palavra-chave normativa, verificar ID + predicado booleano + teste para cada uma (e cláusula para cada teste), com relatório datado em `metodologia/auditorias/`. Âncoras: [OASIS TAG — test assertions entre spec e suíte](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html), [Reqlume — bidirectional link model](https://reqlume.com/blog/do-178c-requirements-traceability-guide).
12. **Cenários legíveis por humano (bancada τ-bench) PODEM usar formato Given/When/Then**, mas DEVEM ser independentes entre si (rodáveis isolados e em qualquer ordem), com outcomes observáveis explícitos (não "a operação é bem-sucedida"), e contagem de cenários NÃO DEVE ser usada como métrica de qualidade. Âncoras: [QAJobFit §3, §9, §13](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid).

---

## 7. Lacunas registradas nesta frente

- **L-F4-1 (formato):** a literatura de RTM pressupõe ferramentas ALM (Polarion, DOORS, Jama) ou planilhas; não encontrei padrão consagrado de "RTM leve em texto plano + git" para projeto pequeno. O desenho do item 6 (script gerador + gate de CI) é composição fundamentada dos princípios, não citação de padrão existente — decisão de engenharia local.
- **L-F4-2 (processo):** para um projeto solo conduzido por agentes, não há fonte que defina "independência suficiente" quando spec, implementação e testes saem do mesmo autor/agente em momentos diferentes. IEEE 1012 assume organizações; W3C assume partes distintas. A instanciação processual (executor isolado, cenário pré-commitado) é extrapolação — o projeto terá que julgar na bancada se ela detecta os mesmos defeitos que um segundo time detectaria.
- **L-F4-3 (métrica):** nenhuma fonte fora do contexto safety-critical define limiar quantitativo de cobertura de requisitos por nível de prescrição (mandatory 100% é consenso implícito; para SHOULD/preferred não há regra encontrada — o item 5 propõe "registro de decisão" como saída, sem fonte direta).
- **L-F4-4 (versionamento fino):** versionamento item-a-item (major.minor por requisito) existe em ferramentas ALM, mas não há convenção encontrada para specs em Markdown versionadas por git; a regra "ID estável + baseline = versão da spec + suspect link" é a síntese, não um padrão citável.
- **L-F4-5 (escopo):** como rastrear requisitos sobre artefatos gerados (journal, Arazzo export) quando o próprio artefato é derivado — a literatura cobre código e teste, não "artefato renderizado de fonte única" (regra ADR 0004 do projeto). Sem fonte; tratar como extensão local da cadeia de rastro.

---

## Fontes

Web (acessadas em 2026-08-12):
- [Reqlume — DO-178C Requirements Traceability: A Practical Guide for Engineers](https://reqlume.com/blog/do-178c-requirements-traceability-guide)
- [Jama Software — What Is DO-178C?](https://www.jamasoftware.com/requirements-management-guide/aerospace-and-defense/do-178c/)
- [GSAS/Razorcat — ISO 26262 Part 6 Unit Testing Requirements](https://gsasindia.com/blog/razorcat-iso-26262-unit-testing-checklist)
- [preprints.org — análise da cadeia de requisitos DO-178C §5 (inclui §5.5 bidirectional)](https://www.preprints.org/frontend/manuscript/2c7ad0da8f48187e6a4f1eeed9b9f4e4/download_pub)
- [SixSigma DSI — How to Make a Requirements Traceability Matrix](https://sixsigmadsi.com/requirements-traceability-matrix/)
- [QAJobFit — BDD anti-patterns to avoid](https://qajobfit.com/resources/bdd-anti-patterns-to-avoid)
- [TestQuality — Gherkin/Cucumber best practices and pitfalls](https://testquality.com/cucumber-and-gherkin-language-best-practices/)
- [IEEE-USA — Trustworthy Evidence for Trustworthy Technology (IEEE 1012, independência técnica/gerencial/financeira)](https://ieeeusa.org/assets/public-policy/committees/aipc/IEEE_Trustworthy-Evidence-for-Trustworthy-Technology_Sept22.pdf)
- [CMU SEI — Incorporating Agile Principles into IV&V](https://www.sei.cmu.edu/blog/incorporating-agile-principles-into-independent-verification-and-validation/)
- [SCIRP — Lessons Learned from Practical IV&V Based on IEEE 1012 (tabela de formas de independência)](https://www.scirp.org/html/23958.html)
- [50 Ants — Independent V&V (formulação "specification-derived testing"; vendor, referência secundária)](https://independentverificationandvalidation.com/)
- [W3C — CSS 2.1 Candidate Recommendation Exit Criteria (definição operacional de "independent")](https://www.w3.org/Style/css2-updates/draft-PR-CSS21-201103XX/css2.pdf)
- [W3C — Test Development FAQ](https://www.w3.org/QA/WG/2005/01/test-faq)
- [DMTF — DASH Conformance Program](https://www.dmtf.org/conformance/dash)
- [ODVA/DeviceNet — Conformance Test & Procedure](https://modbusbacnet.wordpress.com/2012/08/07/devicenet-conformance-test-procedure/)
- [NIST — Conformance Testing and Certification Framework (ebXML Test Framework white paper)](https://www.nist.gov/document/ebxml-test-frameworkpdf)
- [ICNLI Specification v2.0, §13.5 (contra-exemplo: conformidade auto-declarada registrada como lacuna)](https://icnli.org/icnli-specification/)
- [OASIS TAG — Test Assertions Guidelines v1.0](https://docs.oasis-open.org/tag/guidelines/v1.0/cnd02/guidelines-v1.0-cnd02.html)
- [IETF — RFC 2119 (BCP 14)](https://www.rfc-editor.org/rfc/rfc2119)
- [W3C — WAI-ARIA 1.0, Normative Requirements (normativo vs informativo)](https://www.w3.org/TR/wai-aria-1.0/normative)
- [Emily Bache — Why we should be saying 'Approval Testing' instead of 'Golden Master'](https://coding-is-like-cooking.info/2021/03/why-we-should-be-saying-approval-testing-instead-of-golden-master/)
- [Mark Pearl — Setting up the Golden Master (characterization tests)](https://blog.markpearl.co.za/Setting-Up-The-Golden-Master)
- [Fabrizio Duroni — Golden master testing aka Characterization test](https://www.fabrizioduroni.it/blog/post/2018/03/20/golden-master-test-characterization-test-legacy-code)
- [Software Engineering Stack Exchange — How to label software requirements?](https://softwareengineering.stackexchange.com/questions/191013/how-to-label-software-requirements)
- [edVirtus — INCOSE Guide to Writing Requirements (INCOSE-TP-2010-006-04, 5ª ed. 2023)](https://www.edvirtus.com/courses/systems-engineering-and-project-management/requirements-writing/incose-guide-to-writing-requirements)
- [reqi.io — INCOSE Requirements Quality: the 42 rules](https://reqi.io/articles/incose-requirements-quality-42-rule-guide)
- [arXiv 2410.21288 — INCOSE-derived Model-Based Structured Requirement](https://arxiv.org/html/2410.21288v1)
- [PTC Community — esquema de versionamento major.minor por item de requisito](https://community.ptc.com/t5/Systems-Software-Engineering/Trigger-rule-for-quot-Versioning-quot-like-own-numbering-scheme/td-p/582169)

Locais:
- `AGENTS.md` (regra scenario-testbench: `cenario.md` commitado antes de rodar; casos como evidência)
- `metodologia/ciclo-aperfeicoamento.md` (figura do executor isolado)
- `metodologia/nucleo-2/formato/envelope.schema.json` (normas em prosa, sem IDs nem RFC 2119)
- `metodologia/pesquisas/2026-08-12-nucleo3/pesquisa-D-runtime-executor.md` (espelho de formato; L-D-1..5)
