# Pesquisa B — Metodologias de workflow seguro e à prova de falhas (o COMO)

> Frente B da rodada de pesquisas do Núcleo 2 (2026-08-11). Escopo: metodologias validadas para construir workflows sobre APIs, entity resolution, HITL, idempotência, verificação transacional, gates de erro e DMN. Alvo: workflow "criar pedido" (buscar cliente → match → histórico → preço → itens → pagamento/frete inferidos → confirmação única) executável por LLM pequena (~0.8B).
>
> Convenção: cada achado carrega fonte com URL. Inferências do pesquisador marcadas como `[inferência do pesquisador]`. Status de cada item: **validado** (paper/spec/prática documentada de player grande) ou **emergente/proposta**.

---

## 1. Metodologias de workflow sobre APIs

### 1.1 Saga pattern e transações de compensação — **validado (paper 1987 + prática dominante em microsserviços)**

- Origem: Garcia-Molina & Salem, "Sagas" (ACM SIGMOD 1987). A transação longa é decomposta em sub-transações locais, cada uma commitando imediatamente; se uma falha, executam-se **transações de compensação** em ordem reversa — operações de negócio (estornar, cancelar, liberar reserva), não rollback de storage. O sistema abre mão de serializabilidade entre sagas em troca de não segurar locks. Fontes: [resumo do paper e adoção](https://systemdesigntutorial.com/m30-sagas.html), [Saga Pattern — Conduktor](https://www.conduktor.io/glossary/saga-pattern-for-distributed-transactions), referência do paper em [agentconcepts.io](https://agentconcepts.io/concepts/saga).
- Dois estilos de coordenação: **coreografia** (eventos, sem coordenador) vs **orquestração** (Saga Execution Controller com log da sequência). Para um CLI agent-first, orquestração é a escolha natural — o próprio CLI é o orquestrador. [microservices.io / Richardson, citado em](https://www.jsbits.com/backend-design/distributed-transactions).
- Requisitos práticos documentados: compensações desenhadas com cuidado, operações idempotentes, observabilidade do estado da saga, e **recuperação human-in-the-loop** para falhas não compensáveis. [DocTree — Saga Pattern deep dive](https://www.doctree-ai.com/documents/ddd0dc48-a420-49c1-b23a-e5240cab626c).
- **Versão mínima viável**: uma lista `compensations[]` preenchida a cada passo bem-sucedido; em falha terminal, executar em ordem reversa. É exatamente assim que Restate implementa sagas em ~20 linhas. [Restate — Tour: Microservice Orchestration](https://docs.restate.dev/tour/microservice-orchestration), [Restate — Sagas guide](https://docs.restate.dev/guides/sagas).
- Taxonomia útil de passos (Helland, "Life beyond Distributed Transactions: an Apostate's Opinion", CIDR 2007): passos se classificam em **retriable** (repetir até sucesso), **compensatable** (desfazível) e **pivot** (ponto sem volta — depois dele, só resta seguir em frente ou falhar a saga). Desenhar o workflow identificando o pivot é a decisão-chave. [paper (UCI PDF)](https://www.ics.uci.edu/~cs223/papers/cidr07p15.pdf), [versão ACM Queue 2016](https://queue.acm.org/detail.cfm?id=3025012).
- Para o caso criar-pedido (uma única escrita), saga completa é peso morto — o parecer interno já concluiu isso. O que se aproveita: a disciplina de classificar cada passo (retriable/compensatable/pivot) e manter `compensations[]` desde o dia 1, barato de ter e caro de adicionar depois. `[inferência do pesquisador]`
- Sinal emergente: já há pesquisa aplicando compensação a agentes de IA — "Robust Agent Compensation (RAC): Teaching AI Agents to Compensate" (arXiv, 2026). [arXiv 2605.03409](https://arxiv.org/html/2605.03409v1). **Emergente**, não validado.

### 1.2 FSM persistida — **validado (prática pré-durable-execution, ainda recomendada como baseline)**

- Antes de "durable execution" ter nome, a resposta padrão para "como um processo multi-passo sobrevive a crash?" era: máquina de estados + banco — enum `status` persistido por linha, worker que avança uma transição por vez, com transições idempotentes, dead-letter handling e sweeps de timeout. Funciona; o custo é escrever tudo à mão. [Durable Execution Architecture: Temporal, Restate and DBOS](https://iotdigitaltwinplm.com/durable-execution-architecture-temporal-restate-dbos-2026/).
- A Temporal posiciona-se explicitamente como substituta de FSMs manuais: event sourcing durável + execução idempotente, ações e decisões logadas. [Temporal — Why Temporal replaces traditional state machines](https://temporal.io/blog/temporal-replaces-state-machines-for-distributed-applications).
- **Versão mínima viável**: enum de ~5 estados persistido a cada transição (arquivo/JSON/banco), função `avancar(estado) -> proximo`. Confirmado como suficiente pelo parecer interno; a literatura confirma que é o baseline correto antes de adotar engine. `[inferência do pesquisador — síntese das fontes acima com o parecer]`

### 1.3 Process Manager (Hohpe, Enterprise Integration Patterns) — **validado (catálogo EIP, 2003)**

- Process Manager = coordenador central que mantém estado de um processo de negócio longo e decide o próximo passo a cada mensagem/evento, suportando fluxos com loops e decisões dinâmicas (o que um roteador simples não faz). [Enterprise Integration Patterns — resumo cap. 7](https://www.bookey.app/book/enterprise-integration-patterns), [Advent of EIP Day 10: Process Manager](https://james-carr.org/posts/2026-01-05-advent-of-eip-day-10-process-manager/).
- No desenho do N2, o módulo da tarefa (`pedido.criar`) É um Process Manager: mantém o estado da FSM e decide transições. Nomear isso importa porque o padrão define a separação: **estado do processo ≠ estado dos recursos de negócio** (o pedido no Tiny). `[inferência do pesquisador]`
- **Versão mínima viável**: uma função `avancar` por tarefa (já no parecer). Não requer engine.

### 1.4 Durable execution (Temporal, Restate) — **validado como prática industrial; emergente como padrão nomeado**

- Modelo: cada passo observável externamente (chamada HTTP, timer, leitura/escrita de estado) é registrado num **journal/event history** durável; em crash, o motor re-executa a função e o replay devolve os resultados já gravados, retomando exatamente de onde parou. [Temporal — Understanding Temporal](https://docs.temporal.io/evaluate/understanding-temporal), [Restate — What is Durable Execution?](https://restate.dev/what-is-durable-execution), [Restate — Key Concepts](https://docs.restate.dev/foundations/key-concepts).
- Restrição fundamental: o código do workflow deve ser **determinístico**; tudo não-determinístico (HTTP, relógio, random) precisa ser encapsulado em passos journalados, senão o replay diverge. [Hypermedia-Driven Apps — Restate gotchas](https://hda.daz.is/integrations/background-jobs-restate/), [Durable Execution: The Replay Determinism Trap](https://www.tiarebalbi.com/en/blog/durable-execution-replayable-backend-workflows-restate).
- Armadilha at-least-once: crash entre o efeito colateral externo e o registro no journal faz o passo re-executar — **idempotência no lado da API continua obrigatória mesmo com durable execution** (exceção: Restate anuncia exactly-once na fronteira do serviço, mas para APIs de terceiros a regra é a mesma). [Durable Execution for Agents: Temporal vs Inngest vs Restate](https://particula.tech/blog/durable-execution-ai-agents-temporal-inngest-restate).
- **Versão mínima viável para um CLI**: persistir o estado a cada transição (parecer interno: "é só isso") — é o mesmo invariante do journal, sem engine. Engine real só faz sentido se o CLI virar processo longo/servidor. `[inferência do pesquisador]`

### 1.5 OpenAPI Arazzo — **validado (spec oficial OpenAPI Initiative, v1.0 2024 / v1.1 2026); adoção ainda emergente**

- O que é: especificação da OpenAPI Initiative para descrever **sequências de chamadas de API e suas dependências** como workflows declarativos, referenciando `operationId` de documentos OpenAPI (e, na v1.1, AsyncAPI). [Arazzo Specification v1.1.0](https://spec.openapis.org/arazzo/latest.html), [anúncio v1.1](https://www.openapis.org/blog/2026/05/19/announcing-arazzo-specification-1-1).
- Estrutura: `sourceDescriptions` (docs OpenAPI de origem) → `workflows[]` com `steps[]`, cada step referenciando `operationId`, com `parameters`, `successCriteria` e `outputs` que alimentam passos seguintes (data flow explícito entre steps). [exemplo completo em zuplo.com](https://zuplo.com/blog/openapi-arazzo-overlay-specifications-guide), [exemplos em apievangelist.com](https://apievangelist.com/2026/07/01/arazzo-workflows-are-your-new-integration/).
- Arazzo já é citada como formato para descrever workflows executados por agentes de IA sobre APIs. [zuplo.com — "Using Arazzo to Document Agent Workflows"](https://zuplo.com/blog/openapi-arazzo-overlay-specifications-guide).
- Encaixe com o N2 (já decidido em ADR 0004): Arazzo é **formato de export**, não de execução — ela não modela HITL, retry nem compensação; isso mora no runtime. `[inferência do pesquisador]`

### 1.6 RESTler / AutoRestTest — **validado (Microsoft Research + ICSE 2025/2026); uso aqui é como evidência de viabilidade, não como ferramenta do N2**

- **RESTler** (Microsoft Research): primeiro fuzzer stateful de APIs REST. Infere dependências **produtor-consumidor** da spec OpenAPI (se `POST /recursos` retorna `id` e `GET /recursos/{id}` o consome, sequencia as chamadas) e só exercita um request quando seus recursos dependentes foram criados. Descobriu bugs reais no Azure. [Microsoft Research — RESTler](https://www.microsoft.com/en-us/research/publication/rest-ler-automatic-intelligent-rest-api-fuzzing/?lang=zh-cn), [resumo](https://starlog.is/articles/cybersecurity/microsoft-restler-fuzzer), [tessl.io registry](https://tessl.io/registry/testland/restler-fuzzing/1.5.2/files).
- **AutoRestTest** (ICSE 2025, AWS AI Labs + IBM Research + UGA): grafo de dependência semântica entre operações (SPDG) + MARL + LLM; venceu a SBFT 2026 REST League nas três categorias (11 APIs, média de 67 erros de servidor únicos por API). [arXiv 2607.01063](https://arxiv.org/abs/2607.01063), [ICSE 2025 paper (ACM DL)](https://dl.acm.org/doi/pdf/10.1109/ICSE55347.2025.00179).
- Relevância para o N2: ambos **provam que o grafo de dependências produzido pelo Núcleo 1 (arestas consumes/produces) é suficiente para gerar sequências de chamadas válidas automaticamente** — é a mesma estrutura de dados. E o pipeline do RESTler (compile → test → fuzz-lean → fuzz) é modelo direto para o Núcleo 3 (validação dos workflows). `[inferência do pesquisador]`

### Síntese da seção 1

| Metodologia | Status | Versão mínima viável | Quando vale a pena |
|---|---|---|---|
| Saga/compensação | Validado (1987+) | `compensations[]` em ordem reversa | Múltiplas escritas; classificar pivot sempre |
| FSM persistida | Validado | enum ~5 estados + persistir a cada transição | Sempre (é o esqueleto) |
| Process Manager | Validado (EIP) | função `avancar(estado)` por tarefa | Sempre (é o módulo da tarefa) |
| Durable execution | Validado na indústria | persistir estado por transição (sem engine) | Engine só se o CLI virar processo longo |
| Arazzo | Validado (spec), adoção emergente | export 1:1 dos steps do workflow | Já decidido (ADR 0004) como saída |
| RESTler/AutoRestTest | Validado (pesquisa) | n/a — insumo do N3 | Validação e prova de viabilidade do grafo |

---

## 2. Entity resolution / record linkage

### 2.1 Fellegi-Sunter — **validado (JASA 1969, ainda a espinha dorsal dos engines)**

- Modelo: para cada campo comparado entre dois registros, duas probabilidades — **m** (P(campo concorda | são a mesma entidade)) e **u** (P(campo concorda por acaso | não são)). O peso do campo é `log2(m/u)`; soma-se sobre os campos. Campos raros (documento, SKU) pesam muito; campos comuns (primeiro nome) pesam pouco. [Fellegi & Sunter, 1969 — explicado em AI Heroes](https://www.ai-heroes.co/blog/what-is-entity-resolution-how-it-works-2026), [MatchLogic](https://matchlogic.io/resources/entity-resolution-data-linkage), [visão geral em getgalaxy.io](https://www.getgalaxy.io/articles/what-is-entity-resolution-techniques-tools-use-cases).
- Matematicamente equivalente a Naive Bayes sob independência de campos. [getgalaxy.io](https://www.getgalaxy.io/articles/what-is-entity-resolution-techniques-tools-use-cases).
- Classificação clássica em **três bandas** (implementação de referência, pacote R RecordLinkage): score ≥ `threshold.upper` → **link** (auto-aceita); entre `threshold.lower` e `threshold.upper` → **possible link** (revisão clerical/humana); < `threshold.lower` → **non-link** (rejeita). [CRAN RecordLinkage refman](https://cran.r-project.org/web/packages/RecordLinkage/refman/RecordLinkage.html).
- Parâmetros m/u estimáveis por EM sem dados rotulados (Winkler 2000, implementado em Splink/reclin2). [R Journal — reclin2](https://journal.r-project.org/articles/RJ-2022-038/).

### 2.2 Thresholds na prática — **validado como prática de indústria MDM; números específicos variam por domínio**

- MDM comercial formaliza exatamente as três bandas: **Auto Threshold** (igualdade % para vincular automaticamente) e **Clerical Review Threshold** (faixa que manda para revisão humana, com workflow de confirm/reject). [Stibo Systems — Matching, Linking and Merging User Guide](https://doc.stibosystems.com/doc/version/2025.1/pdf/MatchingLinkingAndMergingUserGuide.pdf).
- Seleção de threshold é um trade-off precision/recall quantificável: Splink (UK Ministry of Justice) fornece ferramenta de seleção de threshold sobre dados rotulados, mostrando a matriz de confusão por threshold. [Splink — threshold selection tool](https://moj-analytical-services.github.io/splink/charts/threshold_selection_tool_from_labels_table.html).
- Advertência empírica importante: na prática, os thresholds teóricos do modelo (por taxas de erro fixadas) **não são atingidos**; ajuste por inspeção humana de pares candidatos ("eyeballing") é o que se usa — documentado desde o Census 1990 (Belin & Rubin 1995). [(Almost) All of Entity Resolution — ar5iv](https://ar5iv.labs.arxiv.org/html/2008.04443). Ou seja: **calibrar por amostra real, não por teoria**.
- Revisão clerical incide sobre os pares **próximos ao threshold** — é onde o erro se concentra. [HRB — Proof of Concept DASSL](https://www.hrb.ie/wp-content/uploads/2024/05/Proof-of-Concept_Technical_Prototype_for_Data_Access_Storage_Sharing_and_Linkage_DASSL_to_support_research_and_innovation_in_Ireland.pdf).
- Regra prática para o caso do cliente "Fabiana": score não basta sozinho — a banda de revisão deve enriquecer a decisão humana com evidência contextual (histórico de compra, lista de preço), como o esboço `pedido.criar.md` já prevê. Isso é a implementação do "clerical review" em modo agente. `[inferência do pesquisador]`
- Números concretos de threshold (ex.: "0.9 auto / 0.6 revisão") **não têm respaldo universal** — cada fonte calibra por domínio. O que é validado é a estrutura de 3 bandas + calibração empírica por amostra rotulada. Os números do parecer interno (0.9/0.6) devem ser tratados como placeholders a calibrar. `[inferência do pesquisador — ausência de fonte para números fixos]`

---

## 3. HITL — quando parar e perguntar

### 3.1 Classificação por risco — **validado (prática industrial documentada + regulação)**

- Regra prática dominante: exigir aprovação humana quando a ação é **irreversível, cara, regulada ou de grande blast radius**. [StackAI — HITL AI Agents: Approval Workflows](https://www.stackai.com/insights/human-in-the-loop-ai-agents-how-to-design-approval-workflows-for-safe-and-scalable-automation), [Databricks — What is HITL](https://www.databricks.com/blog/human-in-the-loop).
- Modelo de **3 faixas** (auto-executa / aprovação humana / bloqueia): auto quando dentro do escopo, inputs presentes, baixo impacto e reversível; aprovação quando impacto alto, ambíguo, exceção de política ou difícil de desfazer; bloqueio quando fora do escopo. [I Am Stackwell — AI Agent Approval Thresholds](https://iamstackwell.com/posts/ai-agent-approval-thresholds/). Converge com a classificação `risk` do Núcleo 1.
- Os dois eixos da decisão de gate: **reversibilidade** × **dano se errado antes de alguém notar**. Cinco padrões HITL (approval gates, confidence thresholds, escalation routing, review queues, shadow mode) são escolhas permanentes por classe de decisão, não estágios de maturidade. [Traversaal — HITL AI Design Patterns](https://blog.traversaal.ai/human-in-the-loop-ai-design-patterns-approval-gates-confidence-thresholds-escalation-routing/).
- EU AI Act Art. 14 torna supervisão humana significativa requisito legal para decisões automatizadas de alto risco (em vigor pleno em 2026). [Traversaal](https://blog.traversaal.ai/human-in-the-loop-ai-design-patterns-approval-gates-confidence-thresholds-escalation-routing/), [Arthur — HITL Governance for AI Agents](https://www.arthur.ai/column/human-in-the-loop-governance-for-ai-agents).

### 3.2 Confidence thresholds como regra de negócio — **validado como prática**

- Threshold só é útil ancorado a uma taxa de erro que os stakeholders aceitaram explicitamente: "acima de 0.91 auto-aprova; ~4 em 100 errarão; aceitamos isso para esta classe de decisão". Recalibrar periodicamente (drift de distribuição); thresholds separados para FP/FN quando o dano é assimétrico. [Traversaal](https://blog.traversaal.ai/human-in-the-loop-ai-design-patterns-approval-gates-confidence-thresholds-escalation-routing/).
- Autonomia se afrouxa por fatia de decisão com evidência, nunca por acurácia agregada — erros de cauda concentram-se nos casos mais difíceis. [Traversaal](https://blog.traversaal.ai/human-in-the-loop-ai-design-patterns-approval-gates-confidence-thresholds-escalation-routing/).

### 3.3 "Confirmação única" (batch confirmation) — **parcialmente respaldado; o desenho específico é inferência**

- Respaldado: o padrão **approval gate** é o mais comum em agentes — o agente completa os passos, pausa e espera aprovação humana antes da ação consequente. [MindStudio — HITL Checkpoints](https://www.mindstudio.ai/blog/human-in-the-loop-checkpoints-ai-agents), [AI UX Patterns — Approval Workflows](https://aiuxplayground.com/pattern/approval-workflows), [Data AI Hub — HITL for AI Agents](https://www.dataaihub.co/learn/human-in-the-loop). Em voz: confirmar sempre antes de operações irreversíveis ("I'll process a $50 refund... Is that correct?"). [Voice AI Implementation Guide](https://www.ai-agentsplus.com/blog/voice-ai-implementation-guide).
- Respaldado: reduzir latência do gate corrigindo a **interface do revisor** — mostrar raciocínio, sinal de confiança e casos comparáveis para decisão em <90s. [Traversaal](https://blog.traversaal.ai/human-in-the-loop-ai-design-patterns-approval-gates-confidence-thresholds-escalation-routing/).
- `[inferência do pesquisador]`: o desenho específico do N2 — **um único gate consolidado** antes da escrita (em vez de uma pergunta por slot) — não tem fonte normativa direta, mas é a composição de duas práticas validadas: (a) gates só em ações irreversíveis e (b) revisão com evidência agregada. A leitura/busca (match, histórico, preço) é reversível → roda autônoma; a escrita do pedido é o pivot → um gate só. Isso também serve a LLM pequena: menos rodadas de diálogo = menos chances de descarrilhar.

---

## 4. Idempotência

### 4.1 Padrão de chave — **validado (Stripe, AWS, RFCs HTTP; draft IETF)**

- **Stripe** (referência canônica): header `Idempotency-Key` em todo POST; servidor grava status+body da primeira execução e replay retorna o mesmo resultado, **inclusive erros 500**; chaves removidas após **≥24h**; reuso da chave com parâmetros diferentes → erro (comparação de fingerprint). Validação de parâmetros que falha antes da execução não grava nada — pode retentar. GET/DELETE não aceitam chave (idempotentes por definição). [Stripe Docs — Idempotent requests](https://docs.stripe.com/api/idempotent_requests), [Stripe — Handling errors](https://stripe.com/docs/api/errors/handling).
- **AWS EC2**: parâmetro `ClientToken` em operações mutadoras (RunInstances etc.); retry com o mesmo token retorna o mesmo resultado. [AWS Docs — Ensuring idempotency in Amazon EC2 API requests](https://docs.amazonaws.cn/en_us/ec2/latest/devguide/ec2-api-idempotency.html).
- **Base normativa HTTP**: RFC 9110 §9.2.2 define quais métodos são idempotentes (GET/PUT/DELETE etc.; POST não). Draft IETF `draft-ietf-httpapi-idempotency-key-header` (v07, out/2025 — **expirado sem virar RFC**) padroniza o header: cliente não deve reusar chave com payload diferente; servidor usa `409 Conflict` para request em voo e `422` para chave reusada com corpo diferente; corpo de erro em RFC 9457 Problem Details. [IETF Datatracker — httpapi WG](https://datatracker.ietf.org/wg/httpapi/), [draft v04](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header-04), [análise em api-contract.com](https://www.api-contract.com/api-design-fundamentals-architecture/idempotency-key-implementation/idempotency-key-storage-ttl-and-eviction/).
- Janelas de retenção na indústria: 24h é a canônica (Stripe); Stripe v2 → 30 dias; SQS deduplication → 5 min. Razão para não ser "para sempre": custo de storage e fingerprints obsoletos. [LobeHub — idempotency-key-patterns](https://lobehub.com/zh/skills/curiositech-windags-skills-idempotency-key-patterns), [sujeet.pro — exactly-once](https://sujeet.pro/articles/system-design/core-distributed-patterns/exactly-once-delivery), [Algoroq](https://www.algoroq.io/concepts/idempotency/).
- **Implicação assimétrica para o CLI**: o padrão pressupõe suporte do servidor. Quando a API alvo (Tiny) **não** suporta chave de idempotência, o CLI precisa emular: chave própria persistida localmente + recuperação por busca (§4.2). `[inferência do pesquisador]`

### 4.2 Recuperação de operação incerta (timeout após envio) — **validado como problema; solução depende do suporte da API**

- O problema: POST enviado, timeout antes da resposta — o cliente não sabe se o efeito aconteceu. Retry cego duplica. É exatamente a lacuna que chaves de idempotência fecham. [alivedise — Idempotency Key Implementation Patterns](https://alivedise.github.io/backend-engineering-essentials/distributed-systems/idempotency-key-implementation-patterns).
- Hierarquia de recuperação: (1) API com chave → retry seguro com a mesma chave; (2) API sem chave mas com busca → **consultar pelo conteúdo** (buscar pedido com mesmos itens/cliente/janela temporal) antes de reenviar; (3) sem os dois → marcar a operação como **incerta** e escalar para humano/reconciliação, nunca retry cego. `[inferência do pesquisador — composição das fontes de §4.1 com a prática de reconciliação manual do parecer interno]`
- O estado "incerto" precisa ser representável na FSM — candidato a estado explícito (`aguardando_reconciliacao`). `[inferência do pesquisador]`

---

## 5. Verificação transacional (read-after-write, reconciliação)

- **Read-your-writes / read-after-write** é modelo de consistência clássico de sistemas distribuídos: garantir que a leitura subsequente veja a escrita feita. [Cambridge — Distributed Systems slides](https://www.cl.cam.ac.uk/teaching/2021/ConcDisSys/dist-sys-slides.pdf). Aplicado como verificação pós-escrita: reler e comparar.
- **Reconciliação como loop contínuo** é o padrão central do Kubernetes: controllers observam o estado real, comparam com o desejado e agem para fechar a lacuna; level-triggered e idempotente, pode rodar quantas vezes for; não importa como o sistema chegou ao estado atual. [GoLinuxCloud — Desired vs Actual State in Kubernetes](https://www.golinuxcloud.com/desired-state-vs-actual-state-kubernetes/), [OneUptime — Reconciliation Loop Pattern](https://oneuptime.com/blog/post/2026-02-09-operator-reconciliation-loop/view), [The Reconciler Pattern](https://farishuskovic.dev/blog/k8s-reconciler-pattern/).
- Prática análoga fora de infra: Terraform drift detection (comparar estado declarado com o real). [citado em Zylos — Desired-State Reconciliation](https://zylos.ai/research/2026-06-28-desired-state-reconciliation-agent-config-upgrades/).
- Para o N2: a versão transacional (síncrona) é o read-after-write do passo 6 de `pedido.criar.md` — reler o pedido criado e comparar campo a campo com o pretendido, reportando divergências no JSON final. A versão assíncrona (reconciliação periódica) só faz sentido com volume — alinhado com o parecer interno. A novidade que a pesquisa adiciona: **a verificação deve comparar estado desejado vs. observado campo a campo** (modelo spec/status do Kubernetes), não apenas checar "existe um pedido novo". `[inferência do pesquisador]`

---

## 6. Gates de erro — retry / compensar / abortar / escalar

### 6.1 Taxonomia pronta — **validado (múltiplas fontes convergentes)**

- **Binário transient vs terminal** (Restate, e mesma distinção no Temporal): erros transientes (timeout de rede, serviço indisponível) → retry automático com backoff exponencial; erros terminais (input inválido, violação de regra de negócio) → para a execução e trata (compensação/escalação). [Restate — Tour: Error Handling](https://docs.restate.dev/get_started/tour/), [Restate docs](https://docs.restate.dev/tour/microservice-orchestration).
- **Por classe HTTP**: 5xx e timeouts → transientes, retry com backoff exponencial + jitter; 4xx → não retry (não se resolve repetindo), exceto 408/429 (respeitar `Retry-After`). [Postman — HTTP Status Codes](https://blog.postman.com/what-are-http-status-codes/), [Baeldung — Which HTTP Error Status Codes Should Not Be Retried](https://www.baeldung.com/cs/http-error-status-codes-retry), [commercetools — Error handling through timeout and retries](https://docs.commercetools.com/api/error-handling).
- **Backoff exponencial com jitter**: recomendação canônica da Amazon (Builders' Library, Marc Brooker — "Timeouts, retries, and backoff with jitter"). Página oficial requer JS; referência indireta: [citado como prática padrão em Figment — 5XX Retry Logic Best Practices](https://figment-docs.gitbook.io/learn-docs/network-documentation/extra-guides/5xx-retry-logic-best-practices/5xx-retry-logic-best-practices-go) e [Alibaba Cloud Best Practices](https://static-aliyun-doc.oss-cn-hangzhou.aliyuncs.com/download/pdf/129974/Best_Practices_intl_en-US.pdf).
- **Retry budget**: retry infinito dentro do turno é anti-padrão; plataformas usam orçamento total (ex.: ~30s) e depois falham o passo de forma controlada. [openclaw issue #93258 — retry-with-backoff](https://github.com/openclaw/openclaw/issues/93258). Restate: retries esgotados → `TerminalError` tratável. [Restate — Tour](https://docs.restate.dev/get_started/tour/).
- **Resposta ambígua** (timeout após envio, conexão cortada sem resposta): não é nem 4xx nem 5xx — tratar como operação incerta (§4.2): retry só se idempotente, senão reconciliar/escalar. `[inferência do pesquisador — síntese de §4.2 com a taxonomia acima]`

### 6.2 Tabela de decisão de erro proposta para o N2

| Classe | Detecção | Ação padrão |
|---|---|---|
| Terminal de negócio | 4xx (exceto 408/429), erro de validação, constraint violada | Abortar passo → compensar o que já escreveu → escalar com contexto |
| Transiente | 5xx, timeout pré-envio, conexão recusada | Retry com backoff+jitter, orçamento limitado; esgotado → escalar |
| Throttling | 429 (+ `Retry-After`) | Esperar o tempo indicado; retry limitado |
| Incerta | timeout pós-envio, resposta cortada em escrita | Se idempotente: retry; senão: consultar/buscar evidência; sem evidência: estado `incerto` + humano |

`[inferência do pesquisador — tabela sintetizada das fontes de §6.1; as fontes validam cada linha separadamente, não a tabela como produto pronto]`

---

## 7. DMN / tabelas de decisão

- **DMN (Decision Model and Notation)** é padrão OMG vendor-neutral (mesmo consórcio do BPMN) para modelar decisões: Decision Requirements Diagrams + boxed expressions (tabelas de decisão) + linguagem de expressões FEEL. Projetado para ser legível por negócio e executável por máquina. [Tier2 — Introduction to DMN](https://tier2consulting.com/news-events/introduction-to-decision-model-and-notation-dmn/), [Transdigital — DMN in Drools](https://www.transdigitaltech.com/post/decision-model-and-notation-dmn-in-drools), [viadee](https://www.viadee.de/blog/decision-model-and-notation-dmn-business-rules-erobern-den-markt/).
- Tabelas de decisão DMN têm colunas de condição (inputs), colunas de saída e **hit policies** (FIRST, COLLECT, UNIQUE...) que definem como regras sobrepostas resolvem — semântica formal, ausente de if/else ad hoc. [Camunda — All about DMN (Class Central)](https://www.classcentral.com/course/youtube-all-about-dmn-part-1-the-basics-364813).
- DMN modela **uma decisão bem delimitada**, não um fluxo; complementa BPMN (processo) em vez de substituí-lo. Quando a lógica vira árvore de decisões encadeadas com dados complexos, engines de regra de negócio superam DMN. [Code Effects — When You Outgrow DMN](https://codeeffects.com/content/business-rules-omg-dmn-feel-vs-code-effects).
- Vale para agentes? Os pontos de decisão do workflow N2 (bandas de match, rota por classe de erro, auto-executa vs HITL por risco) são exatamente "decisões bem delimitadas se/então" — o sweet spot de DMN. **Validado como padrão; aplicação a agentes é emergente.** Para uma LLM de 0.8B, a forma importa: uma tabela YAML/Markdown legível é mais fácil de consultar deterministicamente que XML DMN + engine FEEL; recomenda-se adotar a **semântica** DMN (tabela + hit policy + regras completas e disjuntas) sem necessariamente adotar o formato XML. `[inferência do pesquisador]`

---

## Implicações para o N2 (candidatas a instrução normativa)

Síntese do que a spec do Núcleo 2 deveria incorporar, cada item com lastro na pesquisa acima.

1. **Esqueleto de todo workflow = FSM persistida + Process Manager mínimo.** Enum de estados (`coletando`, `resolvendo`, `aguardando_hitl`, `executando`, `incerto`, `compensando`, `verificado`) persistido a cada transição + função `avancar(estado) -> proximo`. Sem engine de durable execution nesta fase — o invariante a respeitar é o mesmo do journal: todo efeito observável registrado antes de prosseguir. (§1.2, §1.3, §1.4)

2. **Classificar cada passo do workflow como retriable / compensatable / pivot** (taxonomia de Helland). O pivot do `pedido.criar` é a escrita do pedido; tudo antes é leitura (retriable à vontade). Manter `compensations[]` populada a cada escrita bem-sucedida, executada em ordem reversa em falha terminal — mesmo que no piloto ela fique vazia. (§1.1)

3. **Entity resolution em 3 bandas com score por evidências** (Fellegi-Sunter simplificado): peso maior para identificadores raros (documento, SKU, e-mail), menor para campos comuns (primeiro nome). Bandas: auto-aceita / HITL / rejeita. **Números de threshold são placeholders a calibrar por amostra real** — a literatura é unânime que thresholds teóricos não se sustentam; calibrar inspecionando pares próximos ao threshold. A banda HITL devolve candidatos **com evidência contextual** (histórico, lista de preço) para decisão em uma olhada. (§2)

4. **HITL por classe de risco, não por passo.** Regra: gate humano obrigatório antes de ação irreversível/cara/externamente visível (usa o `risk` do N1); leituras e matches dentro da banda alta rodam autônomos. Eixo de decisão do gate: reversibilidade × dano. (§3.1, §3.2)

5. **Confirmação única consolidada antes do pivot.** Um só gate agregando prévia completa (cliente resolvido + evidência do match, itens, preços, pagamento/frete inferidos) em vez de perguntas por slot. `[inferência do pesquisador — composição de práticas validadas, sem fonte normativa direta]` (§3.3)

6. **Idempotência em duas camadas.** (a) Se a API suporta chave (`Idempotency-Key`/`ClientToken`): gerar UUIDv4 por operação de escrita, persistir localmente junto ao estado, retry sempre com a mesma chave. (b) Se não suporta: o CLI emula — chave própria persistida + regra de recuperação por busca de conteúdo antes de qualquer reenvio. (§4)

7. **Estado explícito para operação incerta.** Timeout pós-envio em escrita não-idempotente → estado `incerto` na FSM + tentativa de resolução por busca + escalação humana se sem evidência. Nunca retry cego de escrita. (§4.2)

8. **Read-after-write comparando campo a campo.** Após o pivot, reler o recurso criado e comparar desejado vs observado (modelo spec/status do Kubernetes); divergências vão no JSON final. Não basta confirmar existência. (§5)

9. **Tabela de decisão de erro normativa** (§6.2): 4xx → terminal (compensar+escalar); 5xx/timeout pré-envio → retry com backoff exponencial+jitter e orçamento limitado; 429 → respeitar `Retry-After`; ambígua → regra do item 7. Transient esgotado vira terminal. (§6)

10. **Regras se/então do workflow em tabelas de decisão com semântica DMN** (sem engine XML): cada decisão (match, erro, risco) é uma tabela com regras completas e disjuntas, colunas de condição e saída, hit policy declarada. Formato YAML/Markdown legível por LLM pequena. (§7)

11. **Export Arazzo mantém-se como saída declarativa** (ADR 0004), sabendo seus limites: Arazzo descreve sequência + data flow entre `operationId`s, mas não HITL, retry, idempotência nem compensação — esses comportamentos ficam no contrato do workflow e no runtime do CLI. `[inferência do pesquisador]` (§1.5)

12. **O grafo do N1 é suficiente para sequenciar chamadas** — evidência independente: RESTler e AutoRestTest geram sequências válidas de chamadas a partir do mesmo tipo de dependência produtor-consumidor que o N1 modela. O pipeline compile→test→fuzz do RESTler é modelo para o Núcleo 3. (§1.6)

---

## Apêndice — fontes por tema

- Saga/compensação: [Garcia-Molina & Salem via System Design Tutorial](https://systemdesigntutorial.com/m30-sagas.html) · [Conduktor](https://www.conduktor.io/glossary/saga-pattern-for-distributed-transactions) · [DocTree](https://www.doctree-ai.com/documents/ddd0dc48-a420-49c1-b23a-e5240cab626c) · [Helland CIDR 2007 (PDF)](https://www.ics.uci.edu/~cs223/papers/cidr07p15.pdf) · [Helland ACM Queue 2016](https://queue.acm.org/detail.cfm?id=3025012) · [Restate Sagas](https://docs.restate.dev/guides/sagas)
- FSM/durable execution: [Temporal state machines](https://temporal.io/blog/temporal-replaces-state-machines-for-distributed-applications) · [Understanding Temporal](https://docs.temporal.io/evaluate/understanding-temporal) · [Restate What is Durable Execution](https://restate.dev/what-is-durable-execution) · [Durable Execution Architecture 2026](https://iotdigitaltwinplm.com/durable-execution-architecture-temporal-restate-dbos-2026/) · [Temporal vs Inngest vs Restate for agents](https://particula.tech/blog/durable-execution-ai-agents-temporal-inngest-restate)
- Process Manager: [EIP summary](https://www.bookey.app/book/enterprise-integration-patterns) · [Advent of EIP Day 10](https://james-carr.org/posts/2026-01-05-advent-of-eip-day-10-process-manager/)
- Arazzo: [spec v1.1.0](https://spec.openapis.org/arazzo/latest.html) · [anúncio 1.1](https://www.openapis.org/blog/2026/05/19/announcing-arazzo-specification-1-1) · [Zuplo guide](https://zuplo.com/blog/openapi-arazzo-overlay-specifications-guide)
- RESTler/AutoRestTest: [Microsoft Research](https://www.microsoft.com/en-us/research/publication/rest-ler-automatic-intelligent-rest-api-fuzzing/?lang=zh-cn) · [arXiv 2607.01063](https://arxiv.org/abs/2607.01063) · [ICSE 2025 (ACM DL)](https://dl.acm.org/doi/pdf/10.1109/ICSE55347.2025.00179)
- Entity resolution: [CRAN RecordLinkage](https://cran.r-project.org/web/packages/RecordLinkage/refman/RecordLinkage.html) · [AI Heroes ER 2026](https://www.ai-heroes.co/blog/what-is-entity-resolution-how-it-works-2026) · [(Almost) All of Entity Resolution](https://ar5iv.labs.arxiv.org/html/2008.04443) · [Splink threshold tool](https://moj-analytical-services.github.io/splink/charts/threshold_selection_tool_from_labels_table.html) · [Stibo MDM guide (PDF)](https://doc.stibosystems.com/doc/version/2025.1/pdf/MatchingLinkingAndMergingUserGuide.pdf)
- HITL: [StackAI](https://www.stackai.com/insights/human-in-the-loop-ai-agents-how-to-design-approval-workflows-for-safe-and-scalable-automation) · [Traversaal](https://blog.traversaal.ai/human-in-the-loop-ai-design-patterns-approval-gates-confidence-thresholds-escalation-routing/) · [I Am Stackwell 3-lane](https://iamstackwell.com/posts/ai-agent-approval-thresholds/) · [Databricks](https://www.databricks.com/blog/human-in-the-loop) · [MindStudio](https://www.mindstudio.ai/blog/human-in-the-loop-checkpoints-ai-agents)
- Idempotência: [Stripe Idempotent Requests](https://docs.stripe.com/api/idempotent_requests) · [AWS EC2 idempotency](https://docs.amazonaws.cn/en_us/ec2/latest/devguide/ec2-api-idempotency.html) · [IETF httpapi WG](https://datatracker.ietf.org/wg/httpapi/) · [draft idempotency-key-header](https://datatracker.ietf.org/doc/html/draft-ietf-httpapi-idempotency-key-header-04) · [alivedise patterns](https://alivedise.github.io/backend-engineering-essentials/distributed-systems/idempotency-key-implementation-patterns)
- Verificação/reconciliação: [Cambridge slides](https://www.cl.cam.ac.uk/teaching/2021/ConcDisSys/dist-sys-slides.pdf) · [GoLinuxCloud K8s](https://www.golinuxcloud.com/desired-state-vs-actual-state-kubernetes/) · [OneUptime reconciler](https://oneuptime.com/blog/post/2026-02-09-operator-reconciliation-loop/view)
- Erro/retry: [Restate Error Handling](https://docs.restate.dev/get_started/tour/) · [Postman status codes](https://blog.postman.com/what-are-http-status-codes/) · [Baeldung retry](https://www.baeldung.com/cs/http-error-status-codes-retry) · [commercetools](https://docs.commercetools.com/api/error-handling)
- DMN: [Tier2 intro](https://tier2consulting.com/news-events/introduction-to-decision-model-and-notation-dmn/) · [DMN in Drools](https://www.transdigitaltech.com/post/decision-model-and-notation-dmn-in-drools) · [Code Effects vs DMN](https://codeeffects.com/content/business-rules-omg-dmn-feel-vs-code-effects) · [Camunda DMN course](https://www.classcentral.com/course/youtube-all-about-dmn-part-1-the-basics-364813)
