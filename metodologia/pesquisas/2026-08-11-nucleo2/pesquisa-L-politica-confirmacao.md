# Pesquisa L — Política de Confirmação ("inferir e fechar"; perguntar só o incomprovável)

> Frente L da pesquisa do Núcleo 2 (2026-08-11). Missão: dar lastro teórico/metodológico à política definida pelo usuário do projeto — **o agente deve inferir e "fechar" dados sempre que possível, apresentando-os apenas para CONFIRMAÇÃO, em vez de fazer perguntas abertas** — e propor a melhor forma de expô-la formalmente na skill `projetar-workflow-agent-first` (que já tem ER em 3 bandas, "confirmação única" antes da escrita irreversível e a "passada de autonomia" com prova de esgotamento de fontes).
>
> Convenção: cada achado com fonte + URL. `[inferência do pesquisador]` marcada explicitamente. Status: **validado** (paper/spec/prática documentada) ou **emergente**.

---

## 1. Dialogue management — confirmação por bandas de confiança

### 1.1 Existe modelo formal: o esquema de 4 bandas por thresholds (Jurafsky & Martin) — **validado**

O capítulo canônico de sistemas de diálogo (Jurafsky & Martin, *Speech and Language Processing*, 3ª ed., cap. 15 "Chatbots & Dialogue Systems") formaliza a decisão de confirmação como **função de bandas do score de confiança, com três thresholds** — é exatamente a forma da nossa política, só que com 4 bandas em vez de 3:

- `confiança < α` → **rejeita** (pergunta de novo / pergunta aberta);
- `≥ α` → **confirma explicitamente** ("Você disse as luzes?");
- `≥ β` → **confirma implicitamente** (usa o valor na resposta seguinte, deixando o usuário corrigir se errado);
- `≥ γ` → **não confirma** (aceita em silêncio).

[SJP3 cap. 15, draft fev/2023 (Stanford PDF)](https://web.stanford.edu/~jurafsky/slp3/old_feb24/15.pdf). Distinção validada também na literatura de recuperação de erro: confirmação explícita = pedido aberto de validação de uma peça específica; confirmação implícita = o valor confirmado é usado na resposta para que o interlocutor o corrija se necessário. [Díaz Pardo de Vera, tese UPM, citando San-Segundo et al. 2001 e Bohus 2007](https://oa.upm.es/28992/1/DAVID_DIAZ_PARDO_DE_VERA.pdf).

### 1.2 O modulador formal é o **custo do erro**, não só a confiança — **validado**

A mesma fonte (draft 2007 do capítulo) estabelece o segundo eixo: "**Error cost: Confirmation is more important if an error would be costly. Thus explicit confirmation is common before actually booking a flight or moving money**". Ou seja, o modelo formal não é 1D (confiança): é confiança × custo do erro — confirmação explícita se desloca para bandas de confiança mais altas quando a ação downstream é custosa/irreversível. [Jurafsky & Martin, draft 2007 cap. 24](https://www.justinecassell.com/discourse07/Week%207/Jurafsky_DialogandConvAgents.pdf), [draft 2004 cap. 19, mesmo conteúdo](http://www.cs.columbia.edu/~julia/papers/J&M19.pdf).

### 1.3 RavenClaw (Bohus & Rudnicky): política de confirmação como engenharia, com atualização de crença — **validado**

- O RavenClaw é o framework de gestão de diálogo de referência (CMU): plano baseado em árvore de tarefas, com arquitetura dedicada de tratamento de erro. [Bohus & Rudnicky 2009 (Brandeis PDF)](https://www.cs.brandeis.edu/~cs115/CS115_docs/Ravenclaw.pdf), [Bohus & Rudnicky, "Error Handling in the RavenClaw Dialog Management Framework", HLT-EMNLP 2005](https://aclanthology.org/H05-1029.pdf).
- No sistema RoomLine (449 diálogos reais), **confirmações explícitas e implícitas eram disparadas por thresholds de confiança**, e a crença no valor só era atualizada após a confirmação e a resposta do usuário: confirmação explícita aceita → boost de confiança (para ~0.95 com marcador positivo); rejeitada → hipótese deletada; confirmação implícita rejeitada → hipótese deletada; novo valor proposto → sobrescreve. [Bohus & Rudnicky, "Constructing Accurate Beliefs in Spoken Dialog Systems"](https://www.cs.cmu.edu/~dbohus/docs/bu.pdf), [resumo na tese de Filisko (MIT)](https://sls.csail.mit.edu/publications/2006/filisko_phd_thesis.pdf).
- A tese de Bohus (CMU 2007, *Error Awareness and Recovery*) vai além e **aprende modelos preditivos do resultado de cada estratégia de confirmação** (a resposta do usuário a uma confirmação explícita/implícita é prevista por features como confiança inicial, tipo de resposta, confusabilidade da hipótese) — ou seja, a escolha entre estratégias pode ser *aprendida* a partir de logs, não só fixada por thresholds manuais. [Tese Bohus 2007 (Microsoft Research PDF)](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/Thesis_dbohus.pdf).
- `[inferência do pesquisador]`: o log de decisões HITL que o N2 já persiste (pesquisa E, §6) é exatamente o dado de treino que Bohus usa — cada "humano corrigiu o valor X" é um rótulo sobre a eficácia da banda em que X foi colocado.

### 1.4 Litman & Walker: a política de confirmação deve ser **adaptativa por contexto** — **validado**

Litman & Pan / Litman & Walker mostraram que desempenho de sistema de diálogo varia por usuário e por diálogo, e construíram **estratégias adaptativas de confirmação** (quando confirmar, de que forma) selecionadas dinamicamente; confirmação explícita de enunciados de baixa confiança é prática consolidada desde Litman et al. 1999. [Litman, "Designing and Evaluating an Adaptive Spoken Dialogue System", UMUAI 2002 (Pitt PDF)](https://people.cs.pitt.edu/~litman/umuai02.pdf), [Jurafsky & Martin 2ª ed. resumindo Bouwman 1999, San-Segundo 2001, Litman et al. 1999, Litman & Pan 2002](https://icog-labs.com/wp-content/uploads/2014/07/Daniel_Jurafsky_James_H._Martin_Speech_and_Language_Processing-An_introduction_to_computational_linguistics_and_speech_recognition.pdf).

### 1.5 Leitura direta para a política do N2 — `[inferência do pesquisador]`

A política "inferir e fechar; perguntar só o incomprovável" é o esquema de Jurafsky & Martin **operado com thresholds agressivamente favoráveis ao fechamento**: `α` e `β` baixos (confirmação implícita vira o modo default — é a "confirmação única" consolidada), e a pergunta aberta (`< α`) reservada ao caso sem candidato nenhum — que é exatamente o que a "passada de autonomia" já exige provar. O esquema validado tem **4 bandas**; o N2 tem 3 em ER (auto-aceita/revisão/rejeita). O mapeamento natural: auto-aceita = `≥ γ`; revisão = banda de confirmação (explícita quando o campo alimenta escrita irreversível, implícita quando reversível); rejeita/pergunta = `< α`.

---

## 2. Mixed-initiative — quando o sistema propõe vs. pergunta (Horvitz 1999, Lumière)

### 2.1 Os 12 princípios — **validado (CHI '99)**

Horvitz, "Principles of Mixed-Initiative User Interfaces" (CHI 1999, ACM, doi:10.1145/302979.303030) é a referência fundacional. Princípios diretamente aplicáveis (listados verbatim em [Wallfacer — "Mixed-Initiative: Four of Horvitz 1999"](https://www.wallfacer.ai/guide/workflow/mixed-initiative/); publicação original catalogada em [Microsoft Research — publicações de Horvitz](https://www.microsoft.com/en-us/research/people/horvitz/publications/)):

1. **Automação com valor agregado significativo** — automatizar só o que dá valor real sobre manipulação direta.
2. **Considerar incerteza sobre os objetivos do usuário** — usar maquinaria para inferir e explorar a incerteza sobre intenções.
3. **Considerar o estado de atenção do usuário** ao temporizar serviços (custos de interrupção).
4. **Inferir a ação ideal à luz de custos, benefícios e incertezas** — guiar a invocação pela **expectativa de valor da ação** (decisão teórica formal: agir quando o valor esperado de agir supera o de perguntar/esperar).
5. **Empregar diálogo para resolver incertezas-chave** — perguntar *é uma ferramenta*, usada quando resolve incerteza decisiva.
6. **Permitir invocação e término eficientes** dos serviços pelo usuário.
7. **Minimizar o custo de palpites ruins** sobre ação e timing.
8. **Escopo de precisão proporcional à incerteza** ("scoped precision to match uncertainty") — a granularidade da intervenção acompanha a confiança.
9. **Fornecer mecanismos de agente para controle refinado** do comportamento.
10. **Manter o usuário no controle via "sensible defaults" e diálogo** — *defaults sensatos e apropriados ao domínio* são princípio explícito.
11. **Continuar aprendendo observando** o usuário.
12. (Derivações práticas dos anteriores — ver fonte.)

### 2.2 Lumière: a aplicação concreta — **validado (UAI 1998)**

O projeto Lumière (Horvitz et al., UAI 1998) implementou inferência Bayesiana de objetivos do usuário no Office para **oferecer assistência proativa quando a probabilidade estimada de necessidade superava o custo de incomodar** — o sistema *propõe* (não pergunta) quando a evidência é forte, e silencia quando a proposta tem baixo valor esperado. [Referência catalogada: Hearst et al., IDEA 2014, refs. [15][16]](https://people.ischool.berkeley.edu/~hearst/papers/idea2014.pdf).

### 2.3 Leitura direta — `[inferência do pesquisador]`

Horvitz fornece a *justificativa normativa* da política: perguntar ao usuário tem custo (atenção, interrupção, fricção), e a decisão correta é **por valor esperado**, não por medo de errar. Os princípios 4, 5, 7, 8 e 10 juntos dizem: proponha com precisão escopada à sua confiança, mantenha defaults sensatos, use diálogo só para incerteza *decisiva*. A "passada de autonomia" do N2 é a operacionalização do princípio 5 ("dialog to resolve key uncertainties"): só se pergunta o que nenhuma fonte resolve.

---

## 3. Active learning — query de verificação vs. query de rotulação

### 3.1 Custo de anotação varia por tipo de query — modelo de "esforço × informatividade" — **validado (CVPR 2009)**

Vijayanarasimhan & Grauman, "What's It Going to Cost You?: Predicting Effort vs. Informativeness for Multi-Label Image Annotations" (CVPR 2009): um annotator pode dar **múltiplos tipos de anotação com esforço manual muito diferente** (rótulo de classe < bounding box < segmentação); o framework **prediz o custo de cada query candidata** e ranqueia pelo "net worth" (ganho de informação − esforço). Resultado central: a escolha do *tipo* de pergunta ao humano é uma decisão otimizável, e queries mais baratas por unidade de informação ganham. [CVPR 2009 (UT Austin PDF)](https://vision.cs.utexas.edu/projects/active-prediction/vijayanarasimhan_grauman_cvpr2009.pdf), [página do projeto](https://vision.cs.utexas.edu/projects/active-prediction/), [versão IJCV](https://vision.cs.utexas.edu/projects/others/ijcv-preprint.pdf). A linha de custo-sensível em active learning é consolidada (Settles et al. 2008 mostram que custo de anotação é estimável; Greiner et al. 2002 query de atributos com custo). [UK Essays survey resumindo a linha cost-sensitive](https://www.ukessays.com/essays/computer-science/analysis-of-convolution-neural-network-based-algorithm-for-annotation-cost-estimation.php).

### 3.2 "Máquina gera candidato, humano só verifica" é o padrão de referência em entity resolution — **validado (VLDB 2012)**

CrowdER (Wang, Kraska, Franklin, Feng, VLDB 2012): abordagem híbrida humano-máquina em que "**machines are used to do an initial, coarse pass over all the data, and people are used to verify only the most likely matching pairs**" — a abordagem humana-only é inviável pelo custo; a tarefa humana econômica é **verificar candidatos gerados pela máquina**, não rotular do zero. [arXiv 1208.1927](https://arxiv.org/pdf/1208.1927), [versão VLDB (AMPLab PDF)](https://amplab.cs.berkeley.edu/wp-content/uploads/2012/06/crowder-vldb12.pdf). Formalização de custo: Li 2017 (*Human-in-the-loop Data Integration*, PVLDB) computa explicitamente **custo de verificação e poder de poda por atributo** para escolher o que vai a humanos. [PVLDB vol. 10, p. 2006](http://www.vldb.org/pvldb/vol10/p2006-li.pdf). Survey de crowdsourcing em dados confirma a arquitetura em duas fases (geração de candidatos → verificação do conjunto candidato). [Li et al., "Crowdsourced Data Management: A Survey", TKDE 2016](https://dbgroup.cs.tsinghua.edu.cn/jnwang/papers/tkde16-crowdsurvey.pdf).

### 3.3 Por que verificação é preferível quando há candidato — `[inferência do pesquisador — síntese das fontes; a assimetria de custo em si é validada, a frase "preferível quando há candidato" é síntese nossa]`

- Verificação é **reconhecimento**; rotulação aberta é **recordação/geração** — e reconhecimento é cognitivamente mais barato que recordação (Nielsen heurística #6, §5.1). Em crowdsourcing, a query binária "este par é match?" sobre um candidato de alta probabilidade tem resposta barata e quase sempre confirmatória (as máquinas já filtraram); a query aberta "qual é o valor correto?" exige do humano produzir o candidato que a máquina deveria ter produzido.
- Condição de contorno documentada: a verificação só paga quando o candidato é bom. Se o candidato é fraco, verificar não resolve — CrowdER só manda a humanos "the most likely matching pairs", e o resto é podado ou reformulado. Isso valida a regra do N2: **pergunta aberta só quando nenhuma fonte produz candidato** (prova de esgotamento), porque fora disso a query cara não agrega.

---

## 4. Vocabulário/schema a partir dos dados (profiling, open-world, schema induction)

### 4.1 Data profiling: metadados se descobrem das instâncias — **validado (survey VLDBJ 2015)**

Data profiling é a disciplina de extrair metadados de um dataset observando seus dados: estatísticas básicas, distribuições de valores, **domínios/cardinalidades de colunas, padrões, dependências (UCCs, FDs), inclusões**. O survey canônico é Abedjan, Golab & Naumann, "Profiling Relational Data: A Survey" (VLDB Journal 24(4):557–581, 2015). [Citado e arquivado na tese Koutras (TU Delft PDF)](https://pure.tudelft.nl/ws/portalfiles/portal/221944179/christos_koutras_phd_dissertation.pdf), [Papenbrock diss., "Data profiling — efficient discovery of dependencies"](https://publishup.uni-potsdam.de/files/40670/papenbrock_diss.pdf). Achado operacional para o N2: o "vocabulário real de um campo" (ex.: valores de origem fiscal) é um artefato *descobrível por profiling* das instâncias existentes — frequência por valor distinto, não um dado que precise constar na doc.

### 4.2 Detecção de tipo semântico a partir dos valores: Sherlock e SATO — **validado (KDD 2019 / VLDB 2020)**

- **Sherlock** (Hulsebos et al., KDD 2019): deep learning que detecta o **tipo semântico** de uma coluna (78 tipos: "nome de cidade", "código postal", "indústria", etc.) **olhando os valores das instâncias** — distribuição de caracteres, embeddings, estatísticas — com acurácia reportada superior a baselines; ou seja, "o que este campo é" se infere dos dados, não da doc. [KDD 2019, doi:10.1145/3292500.3330993 — citação completa em LakeBench arXiv 2307.04217](https://arxiv.org/pdf/2307.04217), [também em DBAutoDoc arXiv 2603.23050](https://arxiv.org/html/2603.23050v1).
- **SATO** (Zhang et al., VLDB 2020): adiciona contexto da tabela (nome da coluna, colunas vizinhas) à detecção — tipo semântico se resolve melhor com valores + contexto estrutural. [Citação em Koutras/TU Delft](https://pure.tudelft.nl/ws/portalfiles/portal/221944179/christos_koutras_phd_dissertation.pdf) e [Taste/Temple (PDF)](https://cis.temple.edu/~jiewu/research/publications/Publication_files/paper-93.pdf).
- Linha adjacente de data lakes: sistemas de data discovery (Aurum, ICDE 2018; "Seeping semantics" com embeddings, ICDE 2018) ligam datasets e extraem semântica dos próprios dados. [OmniMatch arXiv 2403.07653, refs. 17–18](https://arxiv.org/html/2403.07653v1).

### 4.3 Open-world assumption: a doc não ser exaustiva é o *default epistêmico* — **validado (conceito consolidado)**

A distinção CWA/OWA é fundacional em representação de conhecimento: sob **closed-world**, o que não está declarado é falso/inexistente; sob **open-world**, o não-declarado é simplesmente desconhecido. [OWA vs. CWA (Buffalo, notas Abiteboul & Duschka)](https://cse.buffalo.edu/~chomicki/636/a3.pdf). Em bases probabilísticas, distingue-se ainda **open-domain assumption**: não assumir que os valores de um atributo vêm de um domínio finito conhecido — exatamente a situação "o enum da doc é um subconjunto do vocabulário real". [Grohe & Lindner, "Infinite Probabilistic Databases", LMCS](https://lmcs.episciences.org/9137/pdf), [versão arXiv 1904.06766](https://arxiv.org/pdf/1904.06766). A escolha OWA/CWA é uma decisão de escopo formal em engenharia de ontologias (IEEE 2807-2022). [Reasoning Systems Authority — KR checklist](https://reasoningsystemsauthority.com/knowledge-representation-in-reasoning-systems/).
- `[inferência do pesquisador]`: para campos de API, a regra correta é **OWA por default**: enumeração da doc é *evidência de vocabulário conhecido*, não *restrição fechada*; instâncias existentes (produtos cadastrados) são evidência de vocabulário real e **prevalecem sobre a doc quando divergem** (a doc descreve intenção; os dados descrevem uso). Isso precisa estar explícito na skill porque a LLM default tende a tratar doc como CWA.

### 4.4 Documentação automática de schemas não-documentados — **emergente (arXiv 2026)**

DBAutoDoc: descoberta e documentação automatizada de schemas de banco não-documentados via **análise estatística + refinamento iterativo por LLM** — reconstrói descrições, tipos e relações a partir dos dados quando a documentação é ausente/incompleta. [arXiv 2603.23050](https://arxiv.org/html/2603.23050v1). Emergente, mas é o análogo direto do caso "vocab de origem fiscal não está na doc".

---

## 5. HCI — "suggest, don't ask": smart defaults, pre-fill e seus limites

### 5.1 Base teórica: "reconhecimento em vez de recordação" (Nielsen #6) — **validado (heurística consolidada desde 1994)**

A 6ª heurística de usabilidade de Nielsen: minimizar carga de memória do usuário tornando objetos, ações e opções **visíveis** — reconhecer uma opção correta é cognitivamente mais barato que recordá-la. É a base HCI canônica do "mostre a proposta, não peça a produção". [IxDF — "Recognition vs Recall", heurística #6 de Nielsen](https://ixdf.org/literature/topics/recognition-vs-recall), [resumo aplicado (Heurio)](https://www.heurio.co/blog/vibe-coding-workflow-nielsen-10-usability-heuristics/). Implementações canônicas da heurística incluem **autocomplete, sugestões e defaults inteligentes**. [Damian Wajer — UX best practices](https://www.damianwajer.com/blog/ux-best-practices/).

### 5.2 Smart defaults / pre-filling como prática consolidada — **validado como prática; números de vendor**

- Guia de smart defaults da Shopify: pre-popular campos reduz carga cognitiva e é recomendado para reduzir fricção — **com duas ressalvas normativas importantes** (§5.3). [Shopify Partners — "How to Use Smart Defaults to Reduce Cognitive Load"](https://www.shopify.com/partners/blog/cognitive-load).
- Prática de mercado: smart defaults e auto-detecção elevam completion de formulários (claims de 25–50%, fontes de vendor/marketing — tratar como emergente quantitativo, validado como direção). [Devebyte — Form Optimization](https://devebyte.com/ux-quick-wins-page-speed-navigation-forms/), [Boundev — Smart Defaults and Pre-filling](https://www.boundev.ai/blog/cognitive-overload-burnout-ux-design-guide), [DesIsle — AI-First SaaS: smart defaults no onboarding](https://www.desisle.com/blog/ai-first-saas-design-what-matters).

### 5.3 O limite documentado: campos pré-preenchidos são **pulados por usuários que escaneiam** — **validado (regra de design com mecanismo explicado)**

Shopify documenta o modo de falha central do "suggest, don't ask": "people scan forms quickly... when you prefill a field with data, users will often skip it, assuming that the question already has an answer... **if it's an important question, this may not be ideal** — the question itself may not register mentally, which can be bad if the wrong information preloaded in the field". Regras derivadas: **não pré-preencher campos que exigem atenção do usuário**; não pré-preencher em benefício próprio (dark pattern). [Shopify Partners — Smart Defaults](https://www.shopify.com/partners/blog/cognitive-load).
- `[inferência do pesquisador]`: isso fecha o loop com §1.2 (custo do erro de Jurafsky) e com a pesquisa E (reversibilidade OWASP): a banda "confirmação implícita" (default visível dentro do plano consolidado) é segura para campos reversíveis, mas **campos que alimentam escrita irreversível não podem depender do humano notar o pré-preenchido** — a confirmação única do N2 precisa tornar esses campos *salientes* (destacados no payload), não apenas presentes. É o mesmo achado, descoberto independentemente em três literaturas.

---

## Implicações para o N2 (candidatas a instrução normativa)

### A. Nomenclatura da política (proposta consolidada)

- Nome da política: **"fechamento proativo com confirmação"** — em inglês nas referências internas: **"confirm, don't ask"** (o padrão HCI "suggest, don't ask" aplicado a slot-filling; verificação > rotulação, §3).
- As **4 ações por slot**, mapeadas 1:1 ao esquema validado de Jurafsky & Martin (§1.1):
  1. **aceitação silenciosa** (`≥ γ`) — valor entra sem menção especial (só listado no plano);
  2. **confirmação implícita** (`β ≤ c < γ`) — valor apresentado **como proposta** na confirmação única; humano corrige se errado;
  3. **confirmação explícita** (`α ≤ c < β`) — pergunta de verificação com candidato ("é X? confirma?") — query de verificação;
  4. **pergunta aberta** (`< α`) — rotulação do zero — **somente** com prova de esgotamento de fontes (passada de autonomia).
- O slot sobe uma banda (na direção da pergunta) quando alimenta **escrita irreversível** (modulador de custo de erro, §1.2 + pesquisa E §4).
- Fonte de evidência nova a nomear: **vocabulário observado** (valores distintos nas instâncias existentes) como evidência de domínio, sob **open-world assumption** (§4).

### B. Candidatas normativas

1. **Adotar o esquema formal de 4 bandas de confirmação (Jurafsky & Martin) como modelo de referência da política** `[N]` — a skill cita o esquema (rejeita/aberta → explícita → implícita → silêncio) e posiciona a política do projeto como "thresholds α e β agressivamente baixos": default é confirmação implícita; pergunta aberta é exceção provada. É o modelo formal pedido pela missão — existe, é canônico, e já tem a forma bandas→ações (§1.1).
2. **Modulador formal: banda = f(confiança, custo do erro); custo do erro = classe de reversibilidade da pesquisa E** `[N]` — confirmação explícita é obrigatória para valor que alimenta escrita irreversível mesmo com confiança alta ("moving money" de Jurafsky, §1.2; "irreversible tool invocations require human confirmation, no exceptions" da frente E). A regra de saliência de §5.3 acompanha: campos irreversíveis aparecem **destacados** no payload da confirmação única, nunca só pré-preenchidos na lista.
3. **Query aberta é a query mais cara e exige justificativa** `[N]` — active learning cost-sensitive (esforço × informatividade, §3.1) + padrão CrowdER (máquina gera candidato, humano verifica, §3.2): a skill normatiza que pergunta aberta só ocorre após prova de esgotamento **e** que, havendo qualquer candidato, a forma da pergunta é sempre de verificação (com candidato), nunca de rotulação. Isso formaliza a passada de autonomia sem alterá-la — só nomeia e fundamenta.
4. **Vocabulário observado como fonte de evidência com precedência sobre doc não-exaustiva** `[N]` — regra OWA por default: enum da doc = evidência parcial; valores distintos das instâncias existentes = evidência do vocabulário real; divergência doc×dados se resolve a favor dos dados e se registra como lacuna (AGENTS.md: lacuna se registra, não se inventa) (§4.1–4.3). A skill ganha a instrução de fazer **mini-profiling** (valores distintos + frequência) antes de aceitar "valor desconhecido" como motivo de pergunta.
5. **Log de decisões HITL rotulado por banda, como dado de calibração da própria política** `[N]` — cada correção humana registra em que banda o valor estava; taxa de correção por banda mede se os thresholds estão certos (modelo Bohus 2007 de aprendizado do resultado de confirmações, §1.3; métricas da frente E §7.2 já incluem "taxa de correção HITL" — agora com fundamentação).
6. **Aprendizado contínuo da política a partir das correções** `[E]` — Bohus aprendeu modelos preditivos do resultado de confirmações a partir de logs (§1.3); Horvitz princípio 11 ("continuing to learn"). Para o N2: ajuste periódico dos thresholds por slot/campo conforme taxas de correção observadas em bancada — validar se o volume de decisões do caso piloto é suficiente.
7. **Thresholds da política (α, β, γ) por tipo de campo, calibrados em bancada** `[E]` — o esquema é normativo, os números não existem na literatura para este consumidor (LLM 0.8B + operador de ERP); medir taxa de correção por banda e falso-fechamento em bancada antes de fixar valores (mesma disciplina da frente E: thresholds por matriz de confusão, nunca por teoria).
8. **Confirmação implícita vs. explícita: a forma textual para LLM 0.8B validar em bancada** `[E]` — a distinção conceitual é validada; como a 0.8B expressa "confirmação implícita" (valor embutido no plano) vs. "explícita" (pergunta direta) dentro do orçamento de tokens é questão da frente C/J, sem fonte.
9. **Escopo de precisão proporcional à incerteza (Horvitz princípio 8) como regra de apresentação** `[E]` — proposta com confiança alta se apresenta como valor fechado; confiança média, como valor + alternativa(s) ("X, ou seria Y?"); baixa, como lista curta de candidatos. A forma exata (quantas alternativas, formato) validar em bancada.
10. **Mini-profiling de vocabulário na passada de autonomia** `[E]` — transformar §4 em passo concreto: para campos enumeráveis, consultar instâncias existentes (endpoint de listagem) e extrair valores distintos antes de declarar esgotamento. Viabilidade depende dos endpoints disponíveis no caso piloto — validar.

### C. O que vira regra vs. experimento — síntese

- **Regra (`[N]`)**: o modelo de 4 bandas; o modulador custo-do-erro/reversibilidade; a precedência verificação > rotulação; OWA por default com vocabulário observado; o log por banda. Todas têm lastro direto e não dependem de parâmetros.
- **Experimento (`[E]`)**: os valores dos thresholds; a forma textual das confirmações para a 0.8B; o aprendizado contínuo da política; o passo de mini-profiling na passada de autonomia.

---

## Apêndice — fontes por tema

- **Bandas de confirmação / dialogue management**: [Jurafsky & Martin SLP3 cap. 15 (Stanford)](https://web.stanford.edu/~jurafsky/slp3/old_feb24/15.pdf) · [J&M draft 2007 cap. 24](https://www.justinecassell.com/discourse07/Week%207/Jurafsky_DialogandConvAgents.pdf) · [J&M draft 2004 cap. 19](http://www.cs.columbia.edu/~julia/papers/J&M19.pdf) · [Bohus & Rudnicky — RavenClaw framework](https://www.cs.brandeis.edu/~cs115/CS115_docs/Ravenclaw.pdf) · [Bohus & Rudnicky — Error Handling in RavenClaw (HLT-EMNLP 2005)](https://aclanthology.org/H05-1029.pdf) · [Bohus & Rudnicky — Constructing Accurate Beliefs](https://www.cs.cmu.edu/~dbohus/docs/bu.pdf) · [Tese Bohus 2007 (MSR)](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/Thesis_dbohus.pdf) · [Litman — UMUAI 2002](https://people.cs.pitt.edu/~litman/umuai02.pdf) · [J&M 2ª ed. completo](https://icog-labs.com/wp-content/uploads/2014/07/Daniel_Jurafsky_James_H._Martin_Speech_and_Language_Processing-An_introduction_to_computational_linguistics_and_speech_recognition.pdf) · [Tese UPM — estratégias de confirmação](https://oa.upm.es/28992/1/DAVID_DIAZ_PARDO_DE_VERA.pdf) · [Filisko PhD (MIT)](https://sls.csail.mit.edu/publications/2006/filisko_phd_thesis.pdf)
- **Mixed-initiative**: [Wallfacer — 12 princípios verbatim](https://www.wallfacer.ai/guide/workflow/mixed-initiative/) · [Microsoft Research — publicações Horvitz (CHI'99, Lumière UAI'98)](https://www.microsoft.com/en-us/research/people/horvitz/publications/) · [Hearst et al. IDEA 2014 (refs. Lumière/CHI'99)](https://people.ischool.berkeley.edu/~hearst/papers/idea2014.pdf) · [Leitura/reflexão HCI sobre os princípios](https://dheshan.mohandass.com/posts/hci-reading-reflections-ai-mixed-initiative/)
- **Active learning / custo de query**: [Vijayanarasimhan & Grauman CVPR 2009 (PDF)](https://vision.cs.utexas.edu/projects/active-prediction/vijayanarasimhan_grauman_cvpr2009.pdf) · [página do projeto](https://vision.cs.utexas.edu/projects/active-prediction/) · [versão IJCV](https://vision.cs.utexas.edu/projects/others/ijcv-preprint.pdf) · [Multi-Level Active Prediction NeurIPS 2008](https://proceedings.neurips.cc/paper/2008/file/4e0928de075538c593fbdabb0c5ef2c3-Paper.pdf) · [CrowdER arXiv 1208.1927](https://arxiv.org/pdf/1208.1927) · [CrowdER VLDB (AMPLab)](https://amplab.cs.berkeley.edu/wp-content/uploads/2012/06/crowder-vldb12.pdf) · [Li 2017 — HITL Data Integration (PVLDB)](http://www.vldb.org/pvldb/vol10/p2006-li.pdf) · [Crowdsourced Data Management survey TKDE 2016](https://dbgroup.cs.tsinghua.edu.cn/jnwang/papers/tkde16-crowdsurvey.pdf) · [resumo cost-sensitive AL (UK Essays)](https://www.ukessays.com/essays/computer-science/analysis-of-convolution-neural-network-based-algorithm-for-annotation-cost-estimation.php)
- **Vocabulário/schema dos dados**: [Abedjan/Golab/Naumann 2015 — citado em Koutras (TU Delft)](https://pure.tudelft.nl/ws/portalfiles/portal/221944179/christos_koutras_phd_dissertation.pdf) · [Papenbrock — Data profiling diss.](https://publishup.uni-potsdam.de/files/40670/papenbrock_diss.pdf) · [Sherlock — citação completa em LakeBench](https://arxiv.org/pdf/2307.04217) · [SATO/Taste (Temple PDF)](https://cis.temple.edu/~jiewu/research/publications/Publication_files/paper-93.pdf) · [OmniMatch — refs. Aurum/Seeping semantics](https://arxiv.org/html/2403.07653v1) · [OWA vs CWA (Buffalo)](https://cse.buffalo.edu/~chomicki/636/a3.pdf) · [Infinite Probabilistic Databases (LMCS)](https://lmcs.episciences.org/9137/pdf) · [arXiv 1904.06766](https://arxiv.org/pdf/1904.06766) · [IEEE 2807 KR checklist](https://reasoningsystemsauthority.com/knowledge-representation-in-reasoning-systems/) · [DBAutoDoc arXiv 2603.23050](https://arxiv.org/html/2603.23050v1)
- **HCI / smart defaults**: [IxDF — Recognition vs Recall](https://ixdf.org/literature/topics/recognition-vs-recall) · [Shopify — Smart Defaults & Cognitive Load](https://www.shopify.com/partners/blog/cognitive-load) · [Devebyte — form optimization](https://devebyte.com/ux-quick-wins-page-speed-navigation-forms/) · [Boundev — smart defaults & pre-filling](https://www.boundev.ai/blog/cognitive-overload-burnout-ux-design-guide) · [DesIsle — AI-first SaaS defaults](https://www.desisle.com/blog/ai-first-saas-design-what-matters) · [Heurio — Nielsen heurísticas aplicadas](https://www.heurio.co/blog/vibe-coding-workflow-nielsen-10-usability-heuristics/) · [Damian Wajer — UX best practices](https://www.damianwajer.com/blog/ux-best-practices/)
