# Pesquisa F3 — Mutação, cobertura, fuzzing e teste metamórfico

**Data:** 2026-08-12
**Frente:** F3 do estudo pré-N3 ("como garantir, profissionalmente e de forma saturada, que o CLI do N3 foi corretamente implementado")
**Método:** pesquisa web (fontes acessadas de fato em 2026-08-12, citadas inline) + análise ancorada nos artefatos locais do projeto (envelope normativo, contrato N2 v0.3.3, direção de arquitetura do `memory-bank/activeContext.md`).
**Escopo:** quatro técnicas de verificação — mutation testing, cobertura de código, fuzzing/property-based testing, teste metamórfico — o que cada uma mede de verdade, onde cada uma engana, e como combiná-las numa régua mínima honesta para certificar o CLI do N3 (engine FSM interpretada de contrato YAML, transporte HTTP com retry classificado, journal crash→resume, envelope JSON normativo de saída).

---

## 0. Ponto de partida ancorado

O que precisa ser certificado no N3 (de `memory-bank/activeContext.md:9,15,20` e da pesquisa D, `pesquisa-D-runtime-executor.md`):

- **Engine FSM interpretada** (contratos como dados): 6 estados, transições com guardas, estado `incerto` transversal com recuperação por `busca_conteudo` — transição errada aqui = escrita duplicada ou perdida.
- **Transporte com retry por tabela**: classificação de resposta antes de retry, `Retry-After`, backoff com jitter, idempotência emulada por chave `WF-<16 hex>`.
- **Journal de runs**: checkpoint a cada transição, crash→resume, prévia HITL que atravessa o resume com `plano_hash`.
- **Envelope JSON normativo** (`metodologia/nucleo-2/formato/envelope.schema.json` v0.2): toda saída do CLI valida contra o schema.
- **Determinismo como requisito de arquitetura**: decisões por tabela, nunca pelo modelo — o que torna o CLI um alvo *ideal* para as 4 técnicas desta frente (determinismo é pré-condição de mutation testing, replay e MRs de repetição).

Estado atual da verificação no projeto: testes pytest convencionais (`tests_pipeline/test_matchers_e_lint.py`) cobrindo o pipeline N1; **nenhuma configuração de cobertura, mutação, PBT ou fuzzing existe no repositório** (constatado em 2026-08-12: sem `pyproject.toml`/`.coveragerc`/`setup.cfg`). Ou seja, a régua proposta aqui nasce do zero — e vale para o N3 e, retroativamente, para o pipeline N1.

A pergunta que esta frente responde não é "qual ferramenta instalar", mas: **o que cada técnica prova, o que ela finge provar, e qual combinação mínima constitui uma certificação honesta**.

---

## 1. Mutation testing (pergunta a)

### 1.1 O que mede de verdade

O mutation score é a razão de mutantes mortos pela suite; um mutante morre quando algum teste distingue seu comportamento do programa original ([Papadakis et al., Mutation Testing Advances: An Analysis and Survey — preprint](https://mutationtesting.uni.lu/survey.pdf)). A diferença fundamental para cobertura: mutação exige que o defeito injetado **propague até uma saída observável** (modelo RIPR: Reachability, Infection, Propagation, Revealability), enquanto cobertura mede apenas execução — o survey é cáustico: formas de cobertura não-baseadas em mutação "suffer from a more foundational problem; they are essentially unfalsifiable". Ou seja: **cobertura diz que o código rodou; mutação diz que a suite perceberia se o código estivesse errado**. Para uma engine de FSM (onde o bug típico é transição errada, guarda invertida, `break`/`continue` trocado — exatamente os operadores que mutmut/cosmic-ray injetam), mutação é a métrica que mede o que importa.

### 1.2 Custo real e como a indústria reduz

O dado de escala é o do Google: 2 bilhões de linhas, ~150 milhões de testes/dia, ~17 milhões de mutantes gerados, e "resolving a single mutant takes several minutes" — mutação ingênua é inviável ([Petrović et al., Practical Mutation Testing at Scale, IEEE TSE 2021](https://homes.cs.washington.edu/~rjust/publ/practical_mutation_testing_tse_2021.pdf)). As reduções que o Google aplicou e que são diretamente copiáveis para o N3:

- **Diff-based**: mutar só linhas alteradas/cobertas, não o codebase inteiro.
- **1 mutante por linha**: "the vast majority of mutants for a given line share the same fate—either all or none of them survive".
- **Operadores seletivos**: só 5 operadores (AOR, LCR, ROR, UOI, SBR); operadores que geram ruído são descartados.
- **Teto de reporte**: máximo 7 achados por arquivo ("trade-off between test efficacy and cognitive load").

Para o N3 (uma engine pequena, ~6 estados), o análogo honesto é: **escopo de mutação restrito aos módulos de decisão** (engine FSM, classificador de respostas do transporte, lógica de journal/resume) — nunca ao repo inteiro (testes, renders, CLI plumbing diluem o score).

### 1.3 Quando o score é enganoso

Três mecanismos documentados:

1. **Mutantes equivalentes** (mesmo comportamento do original): detectá-los é indecidível; por definição nenhum teste os mata ([Inozemtseva & Holmes, ICSE 2014](http://www.cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf): mutant coverage exclui equivalentes "because they cannot, by definition, be detected"). Eles incham o denominador e deprimem o score artificialmente.
2. **Mutantes redundantes/subsumidos** inflam o score no sentido oposto: "the metric is inflated and becomes hard to interpret... the accuracy of the score metric is questionable" ([Papadakis et al.](https://mutationtesting.uni.lu/survey.pdf)).
3. **Testes change-detector**: perseguir mutantes improdutivos gera testes que verificam a implementação atual em vez da especificação — "violates testing best practices and causes brittle tests and false alarms" ([Petrović et al.](https://homes.cs.washington.edu/~rjust/publ/practical_mutation_testing_tse_2021.pdf)). No Google, 85% dos mutantes reportados eram classificados como improdutivos pelos devs; só com heurísticas de supressão o ruído caiu para ~15%.

Consequência prática radical e verificada: **o Google deliberadamente NÃO computa score global** — "it is neither concrete nor actionable, and it does not guide testing". O modelo acionável é a lista de mutantes sobreviventes triados individualmente no code review.

### 1.4 Ferramentas Python

- **mutmut** ([docs oficiais](https://mutmut.readthedocs.io/en/latest/)): roda pytest, paralelo, incremental (cache/retomada), mutações sutis (`<`→`<=`, inteiro +1, `break`↔`continue`), whitelist por `# pragma: no mutate`, opção de mutar só linhas cobertas, `mutmut apply` aplica o mutante no disco. Categorias de resultado: killed / timeout / **survived** ("this means your tests need to be expanded") / suspicious / skipped. **Restrição de plataforma relevante: requer fork — Windows só via WSL** (este projeto roda Windows; mutação roda em WSL ou CI Linux).
- **cosmic-ray** ([docs oficiais](https://cosmic-ray.readthedocs.io/en/stable/), [teoria](https://cosmic-ray.readthedocs.io/en/stable/theory.html)): sessões em SQLite (`init → baseline → exec → cr-report`), muta o código no disco via AST, timeout absoluto por teste (loop infinito → mutante "incompetent"), filtros para equivalentes conhecidos (`cr-filter-pragma`), e **execução distribuída** por workers HTTP ("mutation testing time will scale down linearly with the number of workers").

### 1.5 Piso razoável para uma engine de FSM

**A literatura não oferece threshold consensual** — registrado como lacuna (§7, L-F3-1). O que a literatura sustenta como posição defensável:

- Gate numérico global é anti-padrão (Google; §1.3).
- O que é exigível: **zero mutantes sobreviventes não triados no escopo de decisão** — todo sobrevivente ou vira teste novo (que mata o mutante asserindo comportamento da spec, não a implementação) ou é marcado como equivalente com justificativa e `# pragma: no mutate`. Isso é o modelo Google adaptado a um projeto pequeno.
- Para uma FSM, a densidade de decisões por linha é máxima (toda linha da tabela de transição é comportamento de negócio), então o escopo restrito torna a triagem completa economicamente viável — ao contrário do Google, aqui dá para mirar "todos os sobreviventes explicados", que é um piso mais forte que qualquer percentual arbitrário.

---

## 2. Cobertura de código (pergunta b)

### 2.1 O que 100% NÃO garante

O estudo canônico: 31.000 suites geradas sobre 5 sistemas Java de até 724 mil linhas, efetividade medida por mutation testing. Resultado: **a correlação entre cobertura e efetividade é baixa a moderada quando se controla o tamanho da suite**, e "stronger forms of coverage do not provide greater insight into the effectiveness of the suite". A recomendação explícita: cobertura "is useful for identifying under-tested parts of a program, **should not be used as a quality target**" ([Inozemtseva & Holmes, ICSE 2014](https://dl.acm.org/doi/10.1145/2568225.2568271)).

O mecanismo do engano é o teste sem asserção: "high coverage numbers are too easy to reach with low quality testing. At the most absurd level you have AssertionFreeTesting" ([Fowler, TestCoverage](https://martinfowler.com/bliki/TestCoverage.html) — que é, aliás, a referência [13] do próprio paper). E a observação de Brian Marick ali citada é a mais útil para o N3: "if a part of your test suite is weak in a way that coverage can detect, it's likely also weak in a way coverage can't detect" — cobertura é detector de piso (o que nunca rodou), não certificado de teto.

### 2.2 Hierarquia de critérios e o caso das engines de transição

Hierarquia por subsunção verificada em [Rechtberger et al., Test Coverage Criteria for FSMs as Directed Graphs, 2022 (preprint arXiv)](https://arxiv.org/abs/2203.09604): Node Coverage (todos os estados) ⊂ Edge Coverage (todas as transições, = 0-Switch) ⊂ Edge-Pair Coverage (pares de transições adjacentes, = 1-Switch) ⊂ ... ⊂ All Path Coverage. E o resultado que encerra a discussão de "path coverage": **"when 𝒢 contains cycles, it is impossible to satisfy this criterion — if there is at least one cycle, the number of possible paths is infinite"**. A FSM do contrato N2 tem ciclos por construção (`aguardando_hitl` com `corrigir` retorna a `coletando`; retry loops) — logo, path coverage é inatingível por definição e qualquer régua que a exija é desonesta.

O ponto mais importante desta frente: **cobertura de código da engine ≠ cobertura da FSM do contrato**. A engine é genérica (interpreta YAML); rodá-la com um contrato exercita o código da engine, mas o que precisa ser saturado são as **transições declaradas no contrato** — inclusive `qualquer → incerto` e os caminhos de recuperação. O critério correto para a bancada é o de model-based testing clássico ([Chow 1978, via survey verificado](https://arxiv.org/html/2203.09604v1) — texto original em paywall IEEE, citado de segunda mão):

- **0-Switch (todas as transições)**: piso mínimo — toda transição do contrato exercitada ao menos uma vez.
- **1-Switch (pares de transições)**: exigível nos caminhos de erro/recuperação (`executando → incerto → busca → resolvido`), porque o bug de FSM típico é de *sequência* (estado residual da transição anterior corrompe a próxima).
- **W-method**: poder de detecção formalmente superior a branch coverage e 1-Switch (via characterization set), mas custo alto para ganho marginal numa FSM de 6 estados já coberta por 1-Switch — registrar como opção, não como piso.

Em Python, a medição de código é com coverage.py: branch coverage (`--branch`) rastreia destinos linha→linha e flagga decisões exercidas só num sentido ("statement coverage would show all lines executed. But the `if` was never evaluated as false") ([coverage.py docs](https://coverage.readthedocs.io/en/latest/branch.html)). Para software crítico, a referência de critério forte é MC/DC (cada condição afeta independentemente a decisão; exigido por DO-178C nível A; [NASA/TM-2001-210876](https://ntrs.nasa.gov/citations/20010057789)) — desnecessário para o N3, mas útil como âncora: até a aviônica reconhece que statement coverage é o elo mais fraco da cadeia.

---

## 3. Fuzzing de entrada (pergunta c)

### 3.1 Hypothesis como fuzzer dirigido por propriedades

O Hypothesis é o caminho principal para o N3, por três recursos verificados nas [docs oficiais](https://hypothesis.readthedocs.io/en/latest/settings.html):

1. **Shrinking**: todo contraexemplo é reduzido ao caso mínimo (`Phase.shrink` entre as 6 fases explícitas) — um envelope inválido de 200 campos vira o caso mínimo reproduzível.
2. **Stateful testing** ([docs](https://hypothesis.readthedocs.io/en/latest/stateful.html)): `RuleBasedStateMachine` gera "not just data but entire tests... sequences of those actions that result in a failure", com `@rule`, `@precondition` e **`@invariant` checado após cada passo**. É a ferramenta exata para o journal crash→resume: regras = avançar run / matar processo entre transições / resumir; invariantes = journal sempre parseável, nenhuma escrita duplicada, chave de idempotência estável no resume.
3. **Fixação de regressão**: `@example` fixa entradas que sempre rodam antes da geração (não contam no `max_examples`, não sofrem shrink); falhas entram automaticamente na database e re-executam (`Phase.reuse`); perfil `ci` built-in com `derandomize=True` — CI determinístico sem esforço.

O **ghostwriter** (`hypothesis write --roundtrip`, [docs](https://hypothesis.readthedocs.io/en/latest/ghostwriter.html)) gera o teste de roundtrip que o envelope normativo pede: serialize → parse → valida contra `envelope.schema.json`. Para geração schema-dirigida existe `hypothesis-jsonschema` (`from_schema(schema)` → strategy de instâncias válidas, [PyPI](https://pypi.org/project/hypothesis-jsonschema/), [GitHub](https://github.com/python-jsonschema/hypothesis-jsonschema)) — **com ressalva verificada: suporte testado só até JSON Schema draft-07 e última release em 2024-02 (0.23.1)**; compatibilidade com o draft do `envelope.schema.json` e com Hypothesis atual precisa ser validada antes de adotar (lacuna L-F3-4). Se falhar, strategy própria por outcome (`sucesso | erro_negocio | erro_protocolo | previa | dry_run`) é trivial de escrever.

### 3.2 Atheris (coverage-guided fuzzing)

[Atheris (Google)](https://github.com/google/atheris): fuzzer coverage-guided para Python baseado em libFuzzer; "when fuzzing Python, Atheris will report a failure if the Python code under test throws an uncaught exception" — ou seja, **o oráculo do fuzzing é a ausência de exceção não tratada**. Repo ativo (push em 2026-06, suporte Python 3.11–3.14), mas **sem suporte a Windows** — no N3 roda em WSL/CI Linux. Alvos prioritários para o CLI, na ordem: (1) parser de respostas da API externa (a fronteira de entrada não confiável); (2) parser do journal no resume (arquivo pode estar truncado por crash); (3) parser de argumentos/resposta HITL. A seção "Structure-aware Fuzzing" do README documenta por que mutação cega é ineficaz para parsers (entrada rejeitada cedo) — daí a combinação: **geração schema-dirigida (Hypothesis) para o válido, fuzzer (Atheris) para o quase-válido/corrompido**.

### 3.3 Fuzzing de API e de flags de CLI

- **API**: a referência é Schemathesis — gera testes property-based de OpenAPI, "exercises the edge cases that break your API", reprodutor `curl` mínimo por achado ([docs](https://schemathesis.readthedocs.io/en/stable/); usa Hypothesis + hypothesis-jsonschema internamente). No N3 o papel inverte: quem é testado é o **cliente** (o CLI), e o mock da bancada τ-style pode emitir respostas fuzzadas — respostas válidas-por-schema mas semanticamente hostis (campos nulos, arrays vazios, envelope "sucesso" com status "Erro" por registro — o parser de 2 camadas da pesquisa D é exatamente o alvo).
- **Flags de CLI**: **lacuna confirmada** — não há prática/ferramenta consolidada em Python para fuzzar `argv` (fuzzers clássicos fuzzam stdin/arquivos; literatura recente é acadêmica, ex.: [arXiv:2511.20555](https://arxiv.org/html/2511.20555v2)). O caminho pragmático é modelar combinações de flags como properties Hypothesis (`--yes` × `--no-input` × `--dry-run` × `--resume` = propriedades de recusa/precedência) — inferência nossa a partir das docs, sem fonte dedicada (L-F3-3).

---

## 4. Teste metamórfico (pergunta d)

### 4.1 O que é e por que o N3 precisa

Metamorphic testing nasce para o **oracle problem** (Weyuker 1982, citado no paper fundador): sistemas cujo output correto não é computável independentemente. Chen, Cheung & Yiu (1998): derivar casos novos dos casos bem-sucedidos e verificar **relações entre execuções** em vez de outputs absolutos — "can be used in the absence of test oracles" ([arXiv:2002.12543](https://arxiv.org/abs/2002.12543); survey: [Chen et al., ACM Computing Surveys 2018, DOI 10.1145/3143561](https://doi.org/10.1145/3143561); survey sistemático: [Segura et al., IEEE TSE 2016 — PDF aberto](https://eprints.whiterose.ac.uk/id/eprint/110335/1/segura16-tse.pdf)). O caso mais próximo do N3 já tem literatura: metamorphic testing de APIs REST ([Segura et al., IEEE TSE 2018 — preprint](https://javiertroyauma.github.io/publications/TSE2017_REST_prePrint.pdf)).

A conexão com o stack do N3 é direta: "MT can be seen as a very specific kind of PBT... we show how to use PBT tools to automate test generation and verification of MT" ([Alzahrani et al. 2022](https://arxiv.org/abs/2211.12003)) — **MRs se implementam como properties Hypothesis**, sem tooling novo.

### 4.2 Relações metamórficas para o executor do N3

Derivadas dos padrões catalogados (permutation, identity, repetition, idempotence — ver catálogo executável em [MetamorphicGuard mr-library](https://github.com/duhboto/MetamorphicGuard/blob/main/docs/mr-library.md), documentação de projeto não revisada por pares, usada aqui como catálogo prático ancorado nos surveys acadêmicos), aplicadas ao executor:

- **MR-1 · Replay-determinismo**: reexecutar o mesmo run sobre o mesmo journal e o mesmo mock de API produz o mesmo estado final e envelope semanticamente igual. Ancoragem: determinismo como MR já usado em workflows de agentes ([AgentAssay 2026](https://arxiv.org/html/2603.02601v1)); para journal crash→resume especificamente **não há literatura publicada** (lacuna L-F3-2 — a MR é nossa, justificada pelo padrão geral de repetição).
- **MR-2 · Idempotência da escrita**: submeter o mesmo pivot duas vezes com a mesma chave `WF-<16 hex>` produz o mesmo resultado e nenhum efeito adicional no mock ("applying an operation twice should produce the same result as applying it once"). É o teste da emulação de idempotência inteira (duplicata → cod 30 → `busca_conteudo` → adota id).
- **MR-3 · Permutação de campos independentes**: permutar a ordem de campos não relacionados do pedido (ou a ordem de itens sem constraint entre si) produz o mesmo plano e o mesmo resultado ("reordering inputs that should be treated equivalently should not change outputs"). Caça acoplamento acidental a ordem — bug clássico de código gerado de spec.
- **MR-4 · Dry-run ≡ prévia**: executar `--dry-run` e executar até o gate HITL produzem o mesmo plano (`plano_hash` igual) e zero efeitos no mock — o teste da promessa da pesquisa D de que dry-run e prévia são "a mesma montagem de plano".
- **MR-5 · Crash-invariância**: matar o processo em qualquer ponto entre transições e resumir produz o mesmo estado final que o run ininterrupto (com o mock registrando que nenhuma escrita foi enviada duas vezes). É a MR que transforma o requisito "crash-only" (clig.dev, citado na pesquisa D) em propriedade testável.

O valor real das MRs para a bancada τ-style: o mock não precisa saber a resposta certa de negócio (oráculo caro); basta registrar chamadas e comparar execuções entre si — **o oráculo vira uma relação, não um gabarito**.

---

## 5. Como combinar: a régua mínima honesta (pergunta e)

Cada técnica cobre o ponto cego da anterior:

| Técnica | Prova | Não prova | Ponto cego coberto por |
|---|---|---|---|
| Cobertura (branch) | o que nunca executou (piso) | que o comportamento foi verificado (sem assert = 100% inútil — Fowler; correlação baixa/moderada — Inozemtseva & Holmes) | Mutação |
| Mutação | que a suite perceberia defeitos injetados no escopo | que a spec está certa; score global engana (equivalentes, redundantes) | Metamórfica (spec/relações) |
| PBT/Fuzzing | robustez em entradas não antecipadas; invariantes sob sequências (crash/resume) | corretude de negócio | Cenários τ-style com oráculo (frente da bancada) |
| Metamórfica | relações entre execuções sem oráculo | outputs absolutos | Cenários com gabarito |

Princípios da combinação, todos ancorados:

1. **Cobertura como detector de piso, nunca como alvo** ([Inozemtseva & Holmes](https://dl.acm.org/doi/10.1145/2568225.2568271)) — e path coverage é inatingível por definição na presença de ciclos ([Rechtberger et al.](https://arxiv.org/abs/2203.09604)).
2. **Número nenhum certifica sozinho**: cobertura, mutation score, nº de exemplos PBT e nº de MRs são cada um falsificável/inflável isoladamente; a certificação é a conjunção das camadas.
3. **Mutação no modelo Google**: escopo restrito à camada de decisão, sobreviventes triados, equivalentes marcados, sem gate numérico global ([Petrović et al.](https://homes.cs.washington.edu/~rjust/publ/practical_mutation_testing_tse_2021.pdf)).
4. **A FSM se cobre como grafo, não como código**: 0-Switch (piso) + 1-Switch nos caminhos de erro sobre o contrato interpretado ([Rechtberger et al.](https://arxiv.org/html/2203.09604v1); Chow 1978 via survey).
5. **Todo contraexemplo vira cidadão de primeira classe**: failing examples fixados (`@example`/database), CI derandomizado ([Hypothesis docs](https://hypothesis.readthedocs.io/en/latest/settings.html)).

---

## 6. Instruções candidatas a requisito N3-R

Formato: instrução normativa e testável → âncora (fonte). Numeração provisória da frente (F3-R-xx), a renumerar na consolidação da spec.

1. **F3-R-01 (cobertura-piso):** o CLI DEVE medir cobertura com `coverage run --branch` e a suíte DEVE atingir 100% de branch coverage nos módulos da camada de decisão (engine FSM, classificador de respostas do transporte, journal/resume); cobertura abaixo disso é falha de build. A régua DEVE declarar explicitamente que cobertura é detector de piso, não alvo de qualidade. *(Âncora: [coverage.py branch docs](https://coverage.readthedocs.io/en/latest/branch.html); [Inozemtseva & Holmes 2014](https://dl.acm.org/doi/10.1145/2568225.2568271).)*

2. **F3-R-02 (cobertura da FSM como grafo):** a bancada DEVE instrumentar a execução e reportar cobertura de transições do contrato interpretado: 100% das transições declaradas (0-Switch), incluindo `qualquer → incerto`, e 100% dos pares de transição (1-Switch) nos caminhos de erro e recuperação. *(Âncora: [Rechtberger et al. 2022](https://arxiv.org/abs/2203.09604) — EC/EPC/N-Switch; Chow 1978 via survey.)*

3. **F3-R-03 (proibição de all-paths):** a spec e os relatórios da bancada NÃO DEVEM reivindicar "todos os caminhos testados" — toda FSM do contrato contém ciclos; o critério de cobertura usado DEVE ser nomeado explicitamente (ex.: "1-Switch"). *(Âncora: [Rechtberger et al. 2022](https://arxiv.org/abs/2203.09604): "if there is at least one cycle, the number of possible paths is infinite".)*

4. **F3-R-04 (mutação triada, sem gate numérico):** o CLI DEVE passar por mutation testing (mutmut ou cosmic-ray) com escopo restrito à camada de decisão; o critério de aprovação DEVE ser "zero mutantes sobreviventes não triados" — cada sobrevivente ou é morto por teste novo que assere comportamento da spec, ou é marcado como equivalente com justificativa registrada e `# pragma: no mutate`. NÃO DEVE haver gate de score percentual global. *(Âncora: [Petrović et al., Google 2021](https://homes.cs.washington.edu/~rjust/publ/practical_mutation_testing_tse_2021.pdf); equivalentes indecidíveis — [Papadakis et al.](https://mutationtesting.uni.lu/survey.pdf), [Inozemtseva & Holmes](http://www.cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf).)*

5. **F3-R-05 (proibição de change-detector):** testes escritos para matar mutantes DEVEM asserir propriedade derivável da spec/contrato, nunca literais da implementação interna; violação é falta de revisão. *(Âncora: [Petrović et al. 2021](https://homes.cs.washington.edu/~rjust/publ/practical_mutation_testing_tse_2021.pdf): change-detector tests "violate testing best practices and cause brittle tests and false alarms".)*

6. **F3-R-06 (envelope roundtrip property):** todo outcome do envelope DEVE ter property test de roundtrip — serialize → parse → valida contra `envelope.schema.json` — com geração schema-dirigida (`hypothesis-jsonschema` se compatível, senão strategy própria por outcome); instâncias inválidas geradas DEVEM ser rejeitadas pelo validador. *(Âncora: [Hypothesis ghostwriter --roundtrip](https://hypothesis.readthedocs.io/en/latest/ghostwriter.html); [hypothesis-jsonschema](https://pypi.org/project/hypothesis-jsonschema/).)*

7. **F3-R-07 (stateful crash→resume):** o journal DEVE ser testado com `RuleBasedStateMachine` cujas regras incluem matar o run entre transições arbitrárias e resumir, com invariantes checados a cada passo: journal parseável, nenhuma chamada de escrita duplicada no mock, chave de idempotência idêntica antes/depois do resume. *(Âncora: [Hypothesis stateful testing](https://hypothesis.readthedocs.io/en/latest/stateful.html).)*

8. **F3-R-08 (regressão fixada e CI determinístico):** todo contraexemplo encontrado por PBT/fuzzing DEVE ser fixado no repositório (`@example` ou database commitada) e o CI DEVE rodar com o perfil determinístico (`derandomize`). *(Âncora: [Hypothesis settings/database/profiles](https://hypothesis.readthedocs.io/en/latest/settings.html).)*

9. **F3-R-09 (fuzzing das fronteiras de parsing):** o parser de respostas da API, o parser do journal no resume e o parser da disposição HITL DEVEM passar por fuzzing coverage-guided (Atheris, em WSL/CI Linux por não suportar Windows) sem exceções não tratadas; falha = uncaught exception. *(Âncora: [Atheris](https://github.com/google/atheris): "report a failure if the Python code under test throws an uncaught exception"; sem suporte Windows verificado no README.)*

10. **F3-R-10 (suite metamórfica mínima):** a bancada DEVE implementar e executar as MRs MR-1 (replay-determinismo), MR-2 (idempotência da escrita com mesma chave), MR-3 (permutação de campos independentes), MR-4 (dry-run ≡ prévia com `plano_hash` igual e zero efeitos) e MR-5 (crash-invariância do estado final); violação de qualquer MR é falha de certificação. *(Âncora: [Chen et al. 1998](https://arxiv.org/abs/2002.12543); [Segura et al. TSE 2016](https://eprints.whiterose.ac.uk/id/eprint/110335/1/segura16-tse.pdf); [Segura et al. REST 2018](https://javiertroyauma.github.io/publications/TSE2017_REST_prePrint.pdf); implementação como properties PBT — [Alzahrani et al. 2022](https://arxiv.org/abs/2211.12003).)*

11. **F3-R-11 (oráculo ausente vira MR ou lacuna):** para todo comportamento da camada de decisão sem oráculo de gabarito, a bancada DEVE declarar uma MR executável ou registrar lacuna nomeada; é proibido deixar comportamento crítico sem verificação declarada. *(Âncora: oracle problem — [Chen et al. 1998](https://arxiv.org/abs/2002.12543); regra do projeto: lacuna se registra, não se inventa.)*

12. **F3-R-12 (certificação por conjunção):** a certificação de uma implementação N3 DEVE exigir as 4 camadas em conjunto — cobertura-piso (R-01/R-02), mutação triada (R-04), PBT+fuzzing (R-06..R-09), metamórfica (R-10) — e NENHUMA métrica isolada pode ser apresentada como evidência suficiente de corretude. *(Âncora: [Inozemtseva & Holmes 2014](https://dl.acm.org/doi/10.1145/2568225.2568271) — cobertura não é alvo de qualidade; [Papadakis et al.](https://mutationtesting.uni.lu/survey.pdf) — score de mutação questionável como métrica isolada.)*

---

## 7. Lacunas registradas nesta frente

- **L-F3-1 (threshold de mutação):** a literatura não oferece piso numérico consensual de mutation score; a prática de referência (Google) rejeita score global. O critério "zero sobreviventes não triados no escopo" (F3-R-04) é decisão de engenharia ancorada, não consenso da literatura.
- **L-F3-2 (metamórfica de crash→resume):** não há literatura publicada de metamorphic testing aplicada a journal/replay de workflows (MR-1 e MR-5 são derivações nossas dos padrões de repetição/idempotência). Contribuição potencialmente nova do projeto.
- **L-F3-3 (fuzzing de flags de CLI):** sem ferramenta/prática consolidada em Python para fuzzar `argv`; a modelagem via properties Hypothesis é inferência, não prática documentada.
- **L-F3-4 (hypothesis-jsonschema):** suporte testado só até JSON Schema draft-07, última release 2024-02; compatibilidade com o draft usado pelo `envelope.schema.json` e com Hypothesis atual exige validação antes de adotar (alternativa: strategy própria).
- **L-F3-5 (plataforma):** mutmut requer fork (Windows só via WSL) e Atheris não suporta Windows — a bancada de mutação/fuzzing do N3 depende de WSL ou CI Linux; nenhuma fonte avaliou workaround nativo Windows.
- **L-F3-6 (fontes primárias em paywall):** Chow 1978 (W-method), DeMillo/Lipton/Sayward 1978 e Weyuker 1982 citados de segunda mão via surveys verificados; DOI exato do paper REST metamórfico (provável 10.1109/TSE.2017.2734244) não confirmado verbatim.

---

## Fontes

Web (acessadas em 2026-08-12):
- [Papadakis et al. — Mutation Testing Advances: An Analysis and Survey (preprint)](https://mutationtesting.uni.lu/survey.pdf)
- [Petrović, Ivanković, Fraser & Just — Practical Mutation Testing at Scale (Google), IEEE TSE 2021](https://homes.cs.washington.edu/~rjust/publ/practical_mutation_testing_tse_2021.pdf)
- [Inozemtseva & Holmes — Coverage is not strongly correlated with test suite effectiveness, ICSE 2014 (página ACM)](https://dl.acm.org/doi/10.1145/2568225.2568271) e [PDF UBC](http://www.cs.ubc.ca/~rtholmes/papers/icse_2014_inozemtseva.pdf)
- [Fowler — TestCoverage](https://martinfowler.com/bliki/TestCoverage.html)
- [Rechtberger, Bures & Ahmed — Test Coverage Criteria for FSMs as Directed Graphs (arXiv)](https://arxiv.org/abs/2203.09604) / [full text](https://arxiv.org/html/2203.09604v1)
- [coverage.py — Branch coverage](https://coverage.readthedocs.io/en/latest/branch.html) e [Exclusions](https://coverage.readthedocs.io/en/latest/excluding.html)
- [NASA NTRS — A Practical Tutorial on MC/DC (TM-2001-210876)](https://ntrs.nasa.gov/citations/20010057789)
- [mutmut — docs](https://mutmut.readthedocs.io/en/latest/)
- [cosmic-ray — docs](https://cosmic-ray.readthedocs.io/en/stable/) e [teoria](https://cosmic-ray.readthedocs.io/en/stable/theory.html)
- [Hypothesis — settings](https://hypothesis.readthedocs.io/en/latest/settings.html), [stateful testing](https://hypothesis.readthedocs.io/en/latest/stateful.html), [ghostwriter](https://hypothesis.readthedocs.io/en/latest/ghostwriter.html)
- [hypothesis-jsonschema — PyPI](https://pypi.org/project/hypothesis-jsonschema/) / [GitHub](https://github.com/python-jsonschema/hypothesis-jsonschema)
- [Atheris — GitHub google/atheris](https://github.com/google/atheris)
- [Schemathesis — docs](https://schemathesis.readthedocs.io/en/stable/)
- [CLI fuzzing via LLM (arXiv 2511.20555)](https://arxiv.org/html/2511.20555v2) (evidência da lacuna L-F3-3)
- [Chen, Cheung & Yiu — Metamorphic Testing (1998, arXiv)](https://arxiv.org/abs/2002.12543)
- [Chen et al. — Metamorphic Testing: A Review, ACM CSUR 2018 (DOI)](https://doi.org/10.1145/3143561)
- [Segura et al. — A Survey on Metamorphic Testing, IEEE TSE 2016 (PDF aberto)](https://eprints.whiterose.ac.uk/id/eprint/110335/1/segura16-tse.pdf)
- [Segura et al. — Metamorphic Testing of RESTful Web APIs, IEEE TSE 2018 (preprint)](https://javiertroyauma.github.io/publications/TSE2017_REST_prePrint.pdf)
- [Zhou et al. — Metamorphic Relations for Enhancing System Understanding and Use, IEEE TSE 2020](https://research.nottingham.edu.cn/en/publications/metamorphic-relations-for-enhancing-system-understanding-and-use-3/)
- [Alzahrani et al. — PBT Tools for Metamorphic Testing, 2022 (arXiv)](https://arxiv.org/abs/2211.12003)
- [AgentAssay — Token-Efficient Regression Testing for AI Agent Workflows (arXiv)](https://arxiv.org/html/2603.02601v1)
- [MetamorphicGuard — mr-library (catálogo prático de MRs; não revisado por pares)](https://github.com/duhboto/MetamorphicGuard/blob/main/docs/mr-library.md)

Locais:
- `metodologia/nucleo-2/formato/envelope.schema.json` (v0.2, normativo)
- `memory-bank/activeContext.md:9,15,20` (estado N3, direção de arquitetura, pendências da spec)
- `metodologia/pesquisas/2026-08-12-nucleo3/pesquisa-D-runtime-executor.md` (peças do runtime; espelho de formato)
- `tests_pipeline/test_matchers_e_lint.py` (estado atual da verificação: pytest convencional, sem coverage/mutação/PBT)
