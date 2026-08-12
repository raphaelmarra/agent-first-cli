# Pesquisa K — Inventário de tarefas de negócio (o Passo 0 do N2)

> Frente K da rodada de pesquisas do Núcleo 2 (2026-08-11). Escopo: como DERIVAR a lista de tarefas de negócio de uma API grande (100+ endpoints), em vez de escolhê-las a dedo. Hoje só existe "criar pedido", escolhido manualmente. Perguntas: (1) derivar por escrita/pivot, por agregado ou por caso de uso documentado — o que diz a literatura; (2) RESTler/AutoRestTest agrupam operações de forma reutilizável?; (3) tags OpenAPI bastam como partição? MECE como régua?; (4) teste da hipótese "tarefa = 1 pivot + dependências transitivas de leitura" contra `tests/tiny/GRAFO.md`.
>
> Convenção (mesma da pesquisa B): cada achado carrega fonte com URL ou âncora localizável `arquivo:seção`. Inferências do pesquisador marcadas como `[inferência do pesquisador]`. Status: **validado** (paper/spec/prática documentada) ou **emergente/proposta**.

---

## 1. Como derivar tarefas de negócio de uma API grande

### 1.1 Por operação de escrita (semente = pivot) — **validado como critério estrutural; ninguém o propõe sozinho**

- O único critério que se extrai **puramente da estrutura da API** (sem logs, sem humano) é a distinção leitura/escrita. Na taxonomia de Helland, o **pivot** é a operação sem compensação — o ponto sem volta da saga; todo workflow com efeito no mundo tem exatamente um momento-pivot ou uma cadeia deles. [Helland, CIDR 2007 (PDF)](https://www.ics.uci.edu/~cs223/papers/cidr07p15.pdf), já incorporada à pesquisa B §1.1 (`pesquisa-B-metodologias-workflow.md:1.1`).
- Corolário estrutural: **toda tarefa de negócio com efeito contém ≥1 escrita; leituras nunca produzem efeito sozinhas**. Logo o conjunto das escritas da API é um **superconjunto garantido das sementes de tarefa** — enumerar escritas é exaustivo por construção (nenhuma tarefa com efeito fica de fora). `[inferência do pesquisador — composição direta de Helland com o `risk` do N1]`
- Na fuzzing stateful, esse mesmo papel aparece invertido: RESTler busca exercitar "**deep states** do serviço, alcançáveis só por sequências de requests" — os estados profundos são exatamente os criados pelas escritas; as leituras são o caminho. [arXiv 2204.08348 — "No Time to Rest Yet"](https://arxiv.org/pdf/2204.08348), [RESTler — Microsoft Research](https://www.microsoft.com/en-us/research/publication/rest-ler-automatic-intelligent-rest-api-fuzzing/?lang=zh-cn).

### 1.2 Por agregado / recurso raiz (business capability) — **validado em arquitetura; granularidade mais grossa que a de tarefa**

- O padrão **Decompose by Business Capability** (Chris Richardson, microservices.io): definir serviços por capacidade de negócio, que "frequentemente corresponde a um objeto de negócio" — Order Management→pedidos, Customer Management→clientes. Capacidades organizam-se em hierarquia multi-nível. Identificação exige entender o negócio; bons pontos de partida: estrutura da organização e **modelo de domínio de alto nível**. [microservices.io — Decompose by business capability](https://microservices.io/patterns/decomposition/decompose-by-business-capability.html).
- Tyk descreve o mesmo recorte do lado da API: "**Business capability APIs** são compostas de um ou mais endpoints, frequentemente combinados numa sequência de interações request/response". [Tyk — The Evolving API Program](https://tyk.io/blog/the-evolving-api-program-part-1/).
- Leitura para o N2: agregado/domínio dá a **prateleira** onde a tarefa mora (pedidos, contatos, produtos — que o N1 já produz como `domain`), mas não dá a tarefa: "Order Management" contém criar, alterar, lançar estoque, lançar contas, estornar... A granularidade de tarefa é a **transição de estado do agregado**, não o agregado. `[inferência do pesquisador]`
- Na prática REST, o ciclo de vida do recurso (create → update → transições de estado → delete/estorno) é a lista de transições possíveis do agregado — e cada transição é uma escrita. Ou seja: **por agregado e por escrita convergem**; a escrita é a transição de ciclo de vida tornado visível na API. `[inferência do pesquisador]`

### 1.3 Por caso de uso documentado — **validado como prática industrial emergente (Arazzo/Jentic/WSO2); depende de a fonte documentar workflows**

- A indústria está materializando "caso de uso" como artefato: **Arazzo** descreve sequências de chamadas referenciando `operationId`s [spec v1.1](https://spec.openapis.org/arazzo/latest.html); **WSO2 Bijira** define "API workflow" como "sequência multi-passo de chamadas que resolve **um caso de uso ponta a ponta**", publicada para humanos e agentes. [WSO2 — API workflows](https://wso2.com/bijira/docs/api-portal/1.0.0/api-workflows/).
- **Jentic** mantém 1.500+ specs OpenAPI e gera workflows Arazzo automaticamente com LLM — "faz 80%, precisamos revisar manualmente". É a evidência mais direta de que **derivar tarefas de specs em escala é problema em aberto, resolvido hoje com LLM + revisão humana**, não com algoritmo. [Jentic — Building Reliable API Workflows with Arazzo](https://jentic.com/blog/building-reliable-api-workflows-with-arazzo).
- Limitação para o nosso caso: o Tiny v2 **não publica casos de uso** — a fonte é doc por endpoint + nav (129 links, `tests/tiny/GRAFO.md:5`). Onde a doc não documenta workflow, "caso de uso documentado" não deriva nada. `[inferência do pesquisador]`

### 1.4 Process/task mining — **validado como disciplina; inaplicável ao Passo 0 por falta de dados de execução**

- **Process mining** descobre processos de negócio a partir de **event logs** de sistemas (ERP/CRM); **task mining** captura interações no desktop/UI para reconstruir como o trabalho é feito. [UiPath — What is Process Mining](https://www.uipath.com/rpa/what-is-process-mining), [ABBYY — Task Mining vs Process Mining](https://www.abbyy.com/blog/task-mining-vs-process-mining/), [Salesforce — What is Task Mining](https://www.salesforce.com/agentforce/operations/task-mining/). Em PT-BR: [ServiceNow — Mineração de processos](https://www.servicenow.com/br/products/process-mining.html), [Automation Anywhere — Mineração de processo/tarefas](https://www.automationanywhere.com/br/rpa/process-mining).
- Há pesquisa específica em minerar processos de **logs de aplicações cloud/SaaS** (CPA-PM: pré-processamento de clickstream/event logs para descobrir ações e processos de usuário). [MDPI Algorithms 15(6):180](https://www.mdpi.com/1999-4893/15/6/180).
- Ponto decisivo: toda essa literatura parte de **dados de execução** (logs, clickstream). No Passo 0 do N2 temos apenas **doc estática** — não há o que minerar. Process mining vira relevante **depois**: na fase 2 (validação dinâmica por tráfego, `tests/tiny/GRAFO.md:4`) e no N3, tráfego real pode confirmar/refutar a lista derivada estaticamente — é o análogo do "conformance checking" de process mining. `[inferência do pesquisador]`

### Síntese da seção 1

| Semente candidata | O que deriva | Limite |
|---|---|---|
| Escrita (pivot) | Exaustiva para tarefas com efeito; derivável só da estrutura | Não vê tarefas puras de leitura; granularidade fina demais às vezes |
| Agregado/capacidade | Prateleira de agrupamento (=`domain` do N1) | Grossa demais: uma capacidade = N tarefas |
| Caso de uso documentado | Tarefas "reais" com nome de negócio | Só existe se a fonte documentar (Tiny: não) |
| Process/task mining | Tarefas como realmente executadas | Precisa de logs — inaplicável na modelagem; útil na validação |

Nenhuma fonte deriva a lista sozinha. A composição que a literatura sustenta: **escritas como sementes exaustivas + agregado como prateleira + casos de uso documentados como enriquecimento/renomeação + tráfego como validação posterior**. `[inferência do pesquisador — síntese das quatro frentes]`

---

## 2. RESTler / AutoRestTest / RestTestGen — agrupam operações de forma reutilizável?

- **Nenhum deles agrupa operações em "tarefas de negócio".** O que todos constroem é um **grafo de dependência produtor-consumidor entre operações** — exatamente a estrutura que o N1 já produz (arestas `consumes`/`produces`):
  - **RESTler**: infere dependências produtor-consumidor da spec e usa busca (BFS) para gerar sequências válidas, podando por feedback dinâmico. [arXiv 2204.08348](https://arxiv.org/pdf/2204.08348), [github.com/microsoft/restler-fuzzer](https://github.com/microsoft/restler-fuzzer/blob/main/README.md).
  - **RestTestGen**: **Operation Dependency Graph (ODG)** — dependências inferidas por match de nome+schema de parâmetros; usado para **ordenar as operações de teste** (primeiro as de dependências satisfeitas), com módulos Nominal Tester e Error Tester. [STVR 2022 (PDF)](https://michelepasqua.github.io/publications/pdfs/STVR22.pdf), [wiki RestTestGen](https://seunivr.github.io/RestTestGen-Wiki/docs/rtg-tool/strategy/introduction). O nome "ODG" é o mesmo que o N1 adota (`AGENTS.md` — "grafo ODG").
  - **AutoRestTest**: **SPDG** (Semantic Property Dependency Graph) alimenta um "dependency agent" que reduz o espaço de busca do MARL. [NSF/ICSE 2025](https://par.nsf.gov/servlets/purl/10639044), [conf.researchr.org](https://conf.researchr.org/details/icse-2025/icse-2025-demonstrations/3/AutoRestTest-A-Tool-for-Automated-REST-API-Testing-Using-LLMs-and-MARL).
  - Variantes: MoRest (Property Graph) e DeepREST (ordenação por RL sobre dependências) — mesma estrutura, mesmo uso: **ordenação/sequenciamento, não agrupamento em tarefas**. [DeepREST, arXiv 2408.08594](https://arxiv.org/pdf/2408.08594v1).
- **O que é reutilizável para o Passo 0**: (a) mais uma confirmação independente de que o grafo produtor-consumidor é o substrato certo para sequenciar chamadas; (b) a divisão Nominal/Error do RestTestGen espelha o desenho do workflow N2 (caminho feliz + gates de erro, pesquisa B §6); (c) nada na linha RESTler resolve o **particionamento em tarefas** — para essas ferramentas, a "tarefa" é sempre "exercitar o endpoint X", ou seja, o alvo é sempre uma operação individual alcançada por uma sequência. Isso é evidência fraca a favor da hipótese do pivot: o objetivo da sequência é sempre a operação-alvo (tipicamente a escrita), e as demais são meio. `[inferência do pesquisador]`

---

## 3. Tags OpenAPI como partição; MECE como régua

### 3.1 Tags — **partição de apresentação, não de geração; MECE não garantido**

- Tags OpenAPI são **rótulos arbitrários** e uma operação pode ter **várias tags** — ou seja, nem a spec nem as boas práticas exigem partição disjunta. [Redocly — Add OpenAPI tags](https://redocly.com/blog/add-openapi-tags-for-next-level-api-descriptions), [Speakeasy — Tags best practices](https://www.speakeasy.com/openapi/tags/). OpenAPI 3.2 adiciona tags **hierárquicas** (parent), reforçando o uso como navegação/documentação. [learn.openapis.org — Enhanced Tags](https://learn.openapis.org/specification/tags.html).
- No nosso caso a "tag" é o `domain` do N1 (`tests/tiny/GRAFO.md:9-26`): pedidos, contatos, produtos, listas-precos, vendedores, tabelas. Funciona como prateleira, mas **tarefas cruzam domínios**: criar-pedido toca 5 dos 6 domínios (ver §4.2). Partição por domínio e partição por tarefa são **cortes ortogonais** — um domínio contém várias tarefas e uma tarefa consome vários domínios. `[inferência do pesquisador, verificado no grafo]`

### 3.2 MECE como régua — **aplicável às escritas-como-pivot; falso para endpoints e para leituras**

- Proposta de régua (a testar): **mutuamente exclusivo e coletivamente exaustivo sobre as escritas** — toda operação `risk: write|destructive` é pivot de **exatamente uma** tarefa do inventário (nenhuma escrita órfã, nenhuma escrita pivot de duas tarefas). Leituras **não** participam da régua: são infraestrutura compartilhada (uma leitura serve a N tarefas — `tabelas.*` e `pedidos.obter` no grafo servem a quase todas). `[inferência do pesquisador — proposta; sem fonte normativa, é adaptação do princípio MECE de decomposição]`
- Justificativa: a exclusividade sobre pivots é o que torna a lista auditável em escala (100+ endpoints → ~N escritas → N tarefas candidatas, cobertura verificável mecanicamente). Exigir MECE sobre endpoints falharia sempre, porque tarefas compartilham leituras por construção. `[inferência do pesquisador]`

---

## 4. Teste da hipótese: **tarefa = 1 pivot + dependências transitivas de leitura**

### 4.1 Método do teste

Sobre `tests/tiny/GRAFO.md` (16 nós, 61 arestas, 13 stubs): (1) enumerar os nós `risk: write` como pivots; (2) para cada pivot, computar o **fecho transitivo reverso** sobre arestas `produces`/`consumes`/`sequence`/`writes` (quem alimenta o pivot, recursivamente); (3) comparar com a lista esperada (criar pedido, cadastrar contato, lançar estoque, lançar contas, alterar pedido); (4) procurar o que sobra e o que falta.

### 4.2 Tarefas que emergem dos 16 nós

Pivots `write` nos 16 nós (`GRAFO.md:9-26`): 5. Stubs `write` (`GRAFO.md:28-46`): 6.

| # | Tarefa emergente | Pivot | Fecho de leitura (arestas em `GRAFO.md:48-127`) |
|---|---|---|---|
| T1 | **criar pedido** | pedidos.incluir | contatos.pesquisar/obter, produtos.pesquisar/obter, listas-precos.pesquisar, vendedores.pesquisar, tabelas.pedido, tabelas.formas-pagamento, produtos.obter-estoque (erro "sem estoque") — **+ escrita aninhada: contatos.incluir** (sequence, erro 30) — cobre 11 dos 16 nós, 5 domínios |
| T2 | **alterar pedido** | pedidos.alterar | pedidos.pesquisar/obter (id + "payload completo") → transitivo: contatos.obter, produtos.obter, vendedores.pesquisar, listas-precos.pesquisar |
| T3 | **lançar estoque do pedido** | pedidos.lancar-estoque | pedidos.pesquisar/obter (pedido.id); verificação via produtos.obter-estoque (aresta `writes`) |
| T4 | **lançar contas do pedido** | pedidos.lancar-contas | pedidos.pesquisar/obter (pedido.id, `consumes` parcelas) |
| T5 | **cadastrar contato** | contatos.incluir | contatos.pesquisar (dedup), vendedores.pesquisar (nota 7), stubs tabelas.lista-municipios/lista-paises/codigos-erros (vocab) |

Dos stubs de escrita emergem mais 6 tarefas candidatas (T6–T11): atualizar situação do pedido, estornar estoque, estornar contas, incluir marcadores, alterar contato, atualizar estoque de produto (`GRAFO.md:34-41`).

**Checagem de cobertura (sanity check):** os 5 pivots cobrem os 16 nós — toda leitura aparece no fecho de ≥1 tarefa; toda escrita é pivot de exatamente uma tarefa. **Régua MECE-sobre-escritas passa** neste subgrafo. A lista esperada pela missão (criar pedido, cadastrar contato, lançar estoque, lançar contas, alterar pedido) emerge **integralmente e sem tarefas espúrias**.

### 4.3 O que a hipótese pega

1. **As 5 tarefas esperadas, com o kit de leitura certo cada uma** — incluindo dependências não óbvias (vendedores.pesquisar alimentando contatos.incluir via nota 7; `GRAFO.md:89`).
2. **Cobertura mecanicamente verificável** — a régua MECE-sobre-escritas é checável por script sobre o ODG, sem julgamento humano.
3. **Granularidade operacional correta**: "lançar estoque" e "lançar contas" emergem como tarefas separadas de "criar pedido" (são escritas independentes, com reversões próprias — `GRAFO.md:122-123`), o que casa com o desenho de saga/compensação da pesquisa B.
4. **Herança de confiança**: o fecho carrega as confidences das arestas — dá para marcar tarefas cuja estrutura depende de arestas 0.5 (doc-note) como hipóteses a validar na fase 2. T1 depende de 8+ arestas 0.5 (`GRAFO.md:99-127`).

### 4.4 O que a hipótese perde (5 falhas concretas no grafo)

1. **Tarefas puras de leitura não existem para ela.** "Consultar estoque do produto", "consultar situação de pedidos", "relatório de contas a receber" são tarefas de negócio reais sem pivot — a hipótese só enxerga leituras como servo de escrita. No grafo, `produtos.obter-estoque` e `contas-receber.pesquisar` (stub) só entram como coadjuvantes. **Falha estrutural, não de calibração.**
2. **Escritas aninhadas (sub-pivots) furam a definição.** O fecho de T1 inclui `contatos.incluir` (sequence, erro 30 — `GRAFO.md:117`). A hipótese "1 pivot + leituras" é literalmente falsa: o fecho transitivo puxa outra escrita. Isso importa porque sub-pivot = efeito colateral que exige compensação própria na falha (pesquisa B §1.1).
3. **Side effects `writes` não entram no fecho de leitura.** pedidos.incluir **atualiza o contato** e **cria marcador** (`GRAFO.md:109-110`) — efeitos que a tarefa T1 tem mas que não aparecem como "dependência transitiva de leitura". A hipótese descreve o *insumo* da tarefa, não seus *efeitos*.
4. **Estornos emergem como tarefas órfãs em vez de compensações.** estornar-estoque/estornar-contas são reversões de T3/T4 (`GRAFO.md:122-123`). Pela regra "1 escrita = 1 tarefa" viram T7/T8 independentes; pela literatura de saga, pertencem à tarefa-mãe como `compensations[]`. A hipótese gera a lista certa mas **perde o vínculo** par pivot↔estorno (que no grafo só existe como aresta nav 0.5).
5. **Confiança contamina o inventário.** T6–T11 nascem de stubs com existência evidenciada mas "comportamento nunca evidenciado" (`GRAFO.md:30`); parte do fecho de T1/T5 depende de arestas 0.5 de prosa. A hipótese produz tarefas cuja existência é sólida mas cuja **estrutura é hipótese** — precisa carregar esse selo, senão o inventário parece mais firme do que é.

### 4.5 Veredito

**Hipótese VALIDADA COM TRÊS EMENDAS, como gerador do Passo 0 — não como definição completa de tarefa.**

- Emenda 1 — **fecho inclui escritas**: tarefa = 1 pivot + fecho transitivo reverso (leituras **e escritas aninhadas**); toda escrita aninhada vira sub-pivot registrado, com lacuna de compensação.
- Emenda 2 — **canal separado para tarefas de leitura**: tarefas sem pivot não são deriváveis da estrutura; entram por fonte complementar (nav, seções de "como fazer" da doc, demanda do usuário) e são marcadas como `[origem: leitura-pura]`, fora da régua MECE.
- Emenda 3 — **régua MECE sobre escritas-como-pivot apenas**: toda escrita (modelada ou stub) é pivot de exatamente uma tarefa; leituras são compartilhadas; estornos mantêm aresta explícita `compensa → tarefa-mãe` no inventário.

Com as emendas, o inventário dos 16 nós é: 5 tarefas-pivot modeladas + 6 tarefas-pivot stub + N tarefas de leitura-pura (a levantar por fonte complementar) + vínculos de compensação T7→T3, T8→T4.

---

## Implicações para o N2 (candidatas)

**[N] normativa-já** (lastro na pesquisa + verificadas no grafo):

1. **[N] Passo 0 = enumeração mecânica de pivots.** Toda operação `risk: write|destructive` do ODG (modelada ou stub) gera exatamente uma tarefa candidata, nomeada pelo verbo da operação + agregado (`domínio`). Exaustividade por construção (§1.1); cobertura checável por script (§4.2).
2. **[N] Kit da tarefa = fecho transitivo reverso sobre consumes/produces/sequence/writes**, incluindo escritas aninhadas como sub-pivots registrados (emenda 1; falha §4.4.2). Efeitos `writes` do pivot listados separadamente como "efeitos colaterais da tarefa" (falha §4.4.3).
3. **[N] Régua MECE-sobre-escritas como gate de qualidade do inventário**: zero escritas órfãs, zero escritas com dois pivots; leituras fora da régua (§3.2). Violação = lacuna registrada, nunca corrigida por invenção.
4. **[N] Toda tarefa carrega selo de confiança** = origem das arestas do seu fecho (schema-match/naming/doc-note/stub); tarefa com fecho 0.5 ou pivot stub é marcada "estrutura hipotética — validar na fase 2" (falha §4.4.5; regra do projeto "lacuna se registra").
5. **[N] Vínculo explícito pivot↔estorno**: operações de reversão (`estornar-*`, `cancelar-*`, DELETE) registram `compensa: <tarefa-mãe>` no inventário, alimentando o `compensations[]` do workflow (pesquisa B §1.1; falha §4.4.4).

**[E] bancada** (promissoras, sem lastro suficiente para norma):

6. **[E] Critério de inclusão de tarefas de leitura-pura** (falha §4.4.1): candidatas — toda leitura fora de todo fecho? toda leitura com seção "como consultar" na doc? sob demanda? Bancada deve medir quantas tarefas espúrias cada critério gera numa API real.
7. **[E] Granularidade pivot vs agregado**: "alterar pedido" como tarefa própria (regra atual) vs. fundida em "gerenciar pedido" com "criar" (regra por agregado, §1.2). Hipótese: separadas (compensações e riscos distintos), mas vale bancada com uma API onde update é o caso comum (ex.: CRM).
8. **[E] LLM como nomeador/enriquecedor** (Jentic: LLM faz 80% + revisão, §1.3): depois do Passo 0 mecânico, LLM propõe nomes de negócio e descrições das tarefas a partir da prosa dos endpoints — humano revisa. Medir taxa de aceite.
9. **[E] Validação do inventário por tráfego** (process mining aplicado à fase 2, §1.4): sequências reais de chamadas observadas vs. tarefas derivadas — conformance checking como critério de poda/adição de tarefas. Só faz sentido com tráfego; desenhar junto com o N3.
10. **[E] Tags/domínio como render do inventário** (não como gerador): tarefas apresentadas agrupadas por domínio da prateleira do pivot, com as dependências cross-domínio explícitas — testar se essa visualização ajuda o agente consumidor (LLM pequena) a escolher tarefa (§3.1).

---

## Apêndice — fontes por tema

- Pivot/Helland: [CIDR 2007 (PDF)](https://www.ics.uci.edu/~cs223/papers/cidr07p15.pdf) · [ACM Queue 2016](https://queue.acm.org/detail.cfm?id=3025012)
- Capacidade/agregado: [microservices.io — Decompose by business capability](https://microservices.io/patterns/decomposition/decompose-by-business-capability.html) · [Tyk — Evolving API Program](https://tyk.io/blog/the-evolving-api-program-part-1/)
- Casos de uso/Arazzo: [spec v1.1](https://spec.openapis.org/arazzo/latest.html) · [Jentic — workflows com Arazzo](https://jentic.com/blog/building-reliable-api-workflows-with-arazzo) · [WSO2 — API workflows](https://wso2.com/bijira/docs/api-portal/1.0.0/api-workflows/) · [WSO2 — consumo de workflows](https://wso2.com/bijira/docs/cloud/devportal/api-workflows/consuming-api-workflows/)
- Process/task mining: [UiPath](https://www.uipath.com/rpa/what-is-process-mining) · [ABBYY](https://www.abbyy.com/blog/task-mining-vs-process-mining/) · [Salesforce](https://www.salesforce.com/agentforce/operations/task-mining/) · [MDPI CPA-PM](https://www.mdpi.com/1999-4893/15/6/180) · PT-BR: [ServiceNow](https://www.servicenow.com/br/products/process-mining.html) · [Automation Anywhere](https://www.automationanywhere.com/br/rpa/process-mining)
- Fuzzing/grafos de dependência: [arXiv 2204.08348 — No Time to Rest Yet](https://arxiv.org/pdf/2204.08348) · [RESTler repo](https://github.com/microsoft/restler-fuzzer/blob/main/README.md) · [RestTestGen STVR22 (PDF)](https://michelepasqua.github.io/publications/pdfs/STVR22.pdf) · [RestTestGen wiki](https://seunivr.github.io/RestTestGen-Wiki/docs/rtg-tool/strategy/introduction) · [AutoRestTest NSF](https://par.nsf.gov/servlets/purl/10639044) · [DeepREST arXiv 2408.08594](https://arxiv.org/pdf/2408.08594v1)
- Tags OpenAPI: [Redocly](https://redocly.com/blog/add-openapi-tags-for-next-level-api-descriptions) · [Speakeasy](https://www.speakeasy.com/openapi/tags/) · [learn.openapis.org — Enhanced Tags](https://learn.openapis.org/specification/tags.html)
- Âncoras locais: `tests/tiny/GRAFO.md` (nós L9-26, stubs L28-46, arestas L48-127, stats L129-138) · `metodologia/pesquisas/2026-08-11-nucleo2/pesquisa-B-metodologias-workflow.md` (§1.1 pivot, §6 gates de erro)
