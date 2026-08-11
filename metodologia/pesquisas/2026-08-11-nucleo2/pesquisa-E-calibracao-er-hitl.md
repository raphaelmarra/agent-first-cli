# Pesquisa E — Calibração de Entity Resolution e HITL (o COMO operacional)

> Frente E da Onda 2 de pesquisas do Núcleo 2 (2026-08-11). Missão: validar ou derrubar as peças que a frente B (Onda 1) deixou marcadas como inferência carregada — ER em 3 bandas com thresholds placeholders, HITL por classe de risco e a "confirmação única consolidada antes do pivot" — e definir o COMO operacional: como estimar parâmetros com amostra pequena, como calibrar scores, como desenhar a banda de revisão e o que mostrar ao revisor, o que acontece quando o humano rejeita, e o que medir em bancada.
>
> Convenção: cada achado com fonte + URL. `[inferência do pesquisador]` marcada explicitamente. Status: **validado** (paper/spec/prática documentada) ou **emergente**.

---

## 1. Fellegi-Sunter na prática: estimar m/u com amostra pequena

### 1.1 As três rotas documentadas de estimação — **validado**

Existem três rotas consolidadas para obter os parâmetros m (P(concorda | match)) e u (P(concorda | não-match)):

- **EM não-supervisionado** (Winkler 1988, Jaro 1989): trata o status de match como variável latente e itera até convergir nos padrões de concordância observados. Não requer rótulo nenhum. Limitações documentadas: converge para **máximo local**, e a premissa de independência condicional entre campos é rotineiramente violada (CEP e logradouro concordam juntos), gerando estimativas enviesadas — quantificado em Xu, Li & Grannis (JRSS-C 2022). [Zingg — 5 Fellegi-Sunter Limitations](https://www.zingg.ai/post/fellegi-sunter-model-limitations-modern-entity-resolution), [Harron et al. IJE 2015 citado ali](https://www.zingg.ai/post/fellegi-sunter-model-limitations-modern-entity-resolution).
- **Estimação híbrida do Splink (UK MoJ)** — a receita operacional mais documentada que existe: **u é estimado por amostragem aleatória** de pares (a esmagadora maioria de pares aleatórios é não-match, então a frequência de concordância nessa amostra aproxima u diretamente, sem EM); **m é estimado por EM em blocos enriquecidos** — aplica-se um blocking rule de treino que restringe as comparações a um subconjunto com proporção muito maior de matches. O docstring de `estimate_u_using_random_sampling` recomenda blocking onde matches sejam entre ~1% e 99% das comparações geradas. [Splink Discussion #2548 — rationale do treino não-supervisionado](https://github.com/moj-analytical-services/splink/discussions/2548), [Splink — homepage](https://moj-analytical-services.github.io/splink/index.html).
- **Supervisionado mínimo com active learning (Zingg)**: com **30–40 pares rotulados** o modelo supervisionado aprende pesos de campo e thresholds; o active learning seleciona para rotulação justamente os pares onde o modelo está mais incerto — rotula-se inteligentemente, não exaustivamente. [Zingg](https://www.zingg.ai/post/fellegi-sunter-model-limitations-modern-entity-resolution). ⚠️ Número "30–40" é claim de vendor, mas o mecanismo (active learning sobre pares incertos) é padrão estabelecido em ER.

### 1.2 Tamanho mínimo de amostra — **parcialmente validado; não existe número universal**

- **Não encontrei nenhuma fonte normativa fixando tamanho mínimo de amostra para EM em Fellegi-Sunter.** O que a literatura fixa é o oposto: EM dispensa rótulos, e sua qualidade degrada com violação de independência condicional e com dados de má qualidade (campos com muitos erros tipográficos), não apenas com volume. [tese Sciensano — revisão de EM em linkage](https://www.sciensano.be/sites/default/files/thesis_manuscript_finababerete_full_final_v28122023.pdf).
- Para a rota supervisionada, o número documentado é pequeno: **30–40 exemplos** (Zingg, acima). Em calibração de score genérica, a fronteira empírica clássica é ~1000 amostras (§2.1).
- Evidência comparativa de que vale rotular um mínimo: o U.S. Bureau of Labor Statistics comparou FS/EM contra classificadores supervisionados no mesmo dataset e concluiu que "the probabilistic method of Fellegi-Sunter performs the worst amongst all other classification techniques for all measures" — supervisionado ganha porque pode usar features específicas de cada fonte. Estudo ONS/BMC 2024 (linkage de censo Inglaterra/País de Gales) replicou: ML supervisionado com F1 maior que o baseline EM em toda avaliação. [Mason BLS 2018 e Sutton et al. BMC 2024, citados em Zingg](https://www.zingg.ai/post/fellegi-sunter-model-limitations-modern-entity-resolution).
- `[inferência do pesquisador]`: para o N2 (cadastro de clientes de um ERP, centenas a milhares de registros), a receita operacional defensável é: (1) u por amostragem aleatória trivial de implementar; (2) m por EM com blocking enriquecido como bootstrap; (3) **30–80 rotulações clericais colhidas na banda cinzenta** (active learning manual) para calibrar thresholds — não para treinar modelo. O número 30–40 do Zingg é a única âncora publicada de "amostra pequena suficiente" e deve ser tratado como piso a validar em bancada, não como verdade.

---

## 2. Calibração de score e prática MDM de bandas

### 2.1 Platt vs. isotonic — **validado (ICML 2005, replicado)**

- O paper canônico é Niculescu-Mizil & Caruana, "Predicting Good Probabilities with Supervised Learning" (ICML 2005, 3119+ citações): **isotonic regression só supera Platt scaling consistentemente quando há dados de calibração suficientes — abaixo de ~1000 amostras, Platt (sigmoide paramétrica de 2 parâmetros) é mais seguro**; isotonic superajusta em amostras pequenas. [paper (Cornell PDF)](https://www.cs.cornell.edu/~alexn/papers/calibration.icml05.crc.rev3.pdf), [notas Louis Aslett resumindo o achado](https://www.louisaslett.com/StatML/notes/model-assessment-and-combination.html), [replicação clínica: "IsoReg may not be suitable for calibration with a small sample size, especially when the sample size is less than 1000"](https://link.springer.com/article/10.1186/s12911-020-01354-0).
- **Aplicabilidade a score de match**: sim, com uma ressalva importante — o match weight do Fellegi-Sunter convertido em probabilidade (via prior odds) **não é garantidamente calibrado**. O paper do NHS/UCL sobre clerical review (§3) declara explicitamente: usamos a probabilidade do modelo para ranquear e estratificar, "we do not assume that they are perfectly calibrated to the true match". [arXiv 2608.01401](https://arxiv.org/pdf/2608.01401).
- `[inferência do pesquisador]`: para o N2, **não calibrar o score como probabilidade no piloto**. O que as bandas precisam é de *ordenação* correta (score alto = mais provável), não de probabilidade calibrada. Thresholds são escolhidos sobre a distribuição empírica de scores rotulados (matriz de confusão por threshold — §2.2), o que dispensa calibração. Se um dia quisermos emitir `match_probability` semântica no JSON, aí sim: Platt scaling sobre os rotulados clericais (n pequeno → Platt, nunca isotonic).

### 2.2 Como MDM comercial define bandas — **validado como prática; números são por domínio**

- **Estrutura de múltiplos thresholds é o padrão de fábrica**. Oracle TCA (Trading Community Architecture) sai com thresholds "seeded" separados: Match Threshold, Override Threshold e **Automatic Merge Threshold** (ex.: Match 175 / Auto-Merge 250 numa versão; Match 27 noutra) — a separação auto vs. revisão é conceito de produto, não nosso. [Oracle TCA Reference Guide (PDF)](https://docs.oracle.com/cd/B40089_10/current/acrobat/120hzrg.pdf). Stibo Systems MDM: Auto Threshold + Clerical Review Threshold com workflow de confirm/reject (já citado na frente B). Informatica MDM: regras de match com auto-merge batch vs. fila de revisão no Data Director; a prática recomendada documentada é **"começar conservador e afrouxar gradualmente"** ("Start with conservative rules, expand gradually to avoid false merges") — medo dominante é o falso merge (over-merging), não o under-merging. [TheBasicTechInfo — Match and Merge Rules in Informatica MDM](https://www.thebasictechinfo.com/informatica-mdm/match-and-merge-rules-in-informatica-mdm-a-complete-hands-on-guide/).
- **Senzing**: audita resolução contra um *truth set* computando precision, recall e F1 (`sz_audit`) — ou seja, o loop de calibração comercial é "mede contra verdade rotulada, ajusta, re-mede". [Senzing Docs — Auditing](https://www.senzing.com/docs/tutorials/eda/eda_audit/).
- **Tamr**: modelo pré-treinado + feedback humano via UI simples ("review data, provide feedback, and override matches") que re-treina o matching — a banda de revisão é também o mecanismo de melhoria contínua. [Tamr — AI & ML Data Mastering](https://www.tamr.com/ai-ml-mastering), [Data Ladder comparando](https://dataladder.com/whitepapers/data-ladder-best-tamr-alternative/).
- **Método de escolha de threshold (o "como")**: quantificar o trade-off sobre amostra rotulada. O Splink fornece ferramenta que mostra a matriz de confusão por threshold sobre labels clericais — escolhe-se o threshold pelo FP/FN que o negócio aceita, não por teoria. [Splink — threshold selection tool](https://moj-analytical-services.github.io/splink/charts/threshold_selection_tool_from_labels_table.html). Isso reforça e operacionaliza o achado da frente B (Belin & Rubin: thresholds teóricos não se sustentam, calibra-se por inspeção).
- Exemplo da sensibilidade real de threshold: no linkage dengue-natimorto (BMC), threshold conservador → sensibilidade 64,4% / PPV 92,5%; relaxado → sensibilidade 69,1% / **PPV despenca para 68,4%**. Mesmos dados, mesmo modelo, escolha de threshold destruindo a confiabilidade. [citado em Zingg](https://www.zingg.ai/post/fellegi-sunter-model-limitations-modern-entity-resolution).

---

## 3. Banda de revisão: largura e apresentação de evidência

### 3.1 Largura da banda — **validado (paper NHS/UCL 2026, o melhor achado desta frente)**

O paper "Designing Ambiguity-Aware Clerical Review" (NHS England + UCL + ANU, arXiv ago/2026) é a referência operacional direta para o N2:

- **O erro se concentra nas bandas médias, não nas extremas.** Particionando pares candidatos em 10 bandas por decis do score: bandas 1–2 quase só não-matches (0,17–0,96%), banda 10 quase só matches (99,99%), e as bandas 3–7 são a zona de mistura (4,5% → 89,2% de match rate). Ao reduzir o orçamento clerical de 22,9% para 7,2% dos pares, o erro de estimação **mais que dobra nas bandas 3–5** (13,5%→23,3%) enquanto as bandas extremas permanecem controladas. [arXiv 2608.01401, §3.4](https://arxiv.org/pdf/2608.01401).
- **Implicação direta sobre largura**: a banda de revisão deve cobrir exatamente a zona de mistura; alargá-la para dentro das bandas extremas gasta esforço humano sem ganho (ali a taxa de acerto do auto já é ~99%+), e estreitá-la além da zona de mistura joga erro para dentro do auto-aceita. `[inferência do pesquisador — leitura dos números do paper aplicada ao desenho de 3 bandas]`
- **Ambiguidade é um eixo separado do score**: o paper define *matchability* (P(o registro tem match no candidato)) e *perplexidade condicional* (número efetivo de candidatos plausíveis). Registros com score alto mas perplexidade alta (vários candidatos plausíveis — o caso "duas Fabianas") são exatamente os que o desenho prioriza para revisão. Para o N2: **"top1_score alto" não basta — "distância top1−top2" é evidência de ambiguidade independente**. [arXiv 2608.01401, §2.3.4](https://arxiv.org/pdf/2608.01401). `[a aplicação ao gap de candidatos é inferência do pesquisador; o conceito de perplexidade condicional é validado]`
- Carga humana vs. erro é explicitamente "negociável por desenho": o paper formaliza orçamento clerical como fração dos pares (ex.: 5–7%) com alocação conscientemente concentrada onde o erro mora. [arXiv 2608.01401, §2.4.2](https://arxiv.org/pdf/2608.01401).
- Corroboração clássica: a revisão clerical tradicional incide sobre pares **próximos ao threshold** — é lá que o erro se concentra (HRB, já citado na frente B; reconfirmado). [HRB DASSL PoC (PDF)](https://www.hrb.ie/wp-content/uploads/2024/05/Proof-of-Concept_Technical_Prototype_for_Data_Access_Storage_Sharing_and_Linkage_DASSL_to_support_research_and_innovation_in_Ireland.pdf).

### 3.2 O que mostrar ao revisor — **validado (implementações de referência)**

- **Splink waterfall chart**: cada predição vem com um gráfico de cascata mostrando **quanto cada campo empurrou o score para cima ou para baixo** (partindo do prior, cada comparação adiciona/subtrai peso até o score final). É o formato canônico de "decomposição da evidência" — e o motivo citado por usuários para escolher Splink ("answers the question: why did these two records match?"). [Splink — waterfall_chart](https://moj-analytical-services.github.io/splink/charts/waterfall_chart.html), [Tilores — "What We Love About Splink"](https://tilores.io/content/what-love-about-splink/), [Splink — comparison viewer dashboard](https://moj-analytical-services.github.io/splink/charts/comparison_viewer_dashboard.html).
- **CROW (Clerical Resolution Online Widget)**: software open-source do ONS especificamente para revisão clerical, deployado em **40 projetos de linkage**. Mostra os dois registros lado a lado, campo a campo, para decisão rápida; o tempo de revisão depende criticamente da informação disponível ao revisor (conteúdo dos campos, proveniência, metadados) e da ambiguidade do caso ("winner claro" resolve rápido; múltiplos candidatos plausíveis é caro). [CROW — IJPDS/PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13177585/), [CROW original](https://pmc.ncbi.nlm.nih.gov/articles/PMC9644659/).
- Caso-limite documentado: gêmeos — sobrenome, sexo, data de nascimento e endereço todos concordando e ainda assim não-match. Lição: concordância de muitos campos comuns não dispensa evidência discriminante (documento, e-mail, telefone). [HRB DASSL](https://www.hrb.ie/wp-content/uploads/2024/05/Proof-of-Concept_Technical_Prototype_for_Data_Access_Storage_Sharing_and_Linkage_DASSL_to_support_research_and_innovation_in_Ireland.pdf).
- `[inferência do pesquisador]`: síntese operacional para o payload de revisão do N2 — (a) os dois registros completos lado a lado (CROW); (b) a decomposição do score por campo: concordantes, discordantes e peso de cada (waterfall); (c) a lista de candidatos alternativos com scores (perplexidade/ambiguidade); (d) contexto de negócio que o modelo não vê (histórico, lista de preço — já previsto na frente B). Tudo isso cabe num JSON compacto de ~200–400 tokens, dentro do orçamento da LLM 0.8B (frente C).

---

## 4. HITL por risco: taxonomia reversibilidade × dano

### 4.1 Fontes normativas e semi-normativas — **validado**

- **OWASP AISVS (AI Security Verification Standard), cap. C9.2 "High-Impact Action Approval and Irreversibility Controls"**: roteamento de aprovação por tabela de 4 tiers (Low/Medium/High/Critical) ancorada em **4 dimensões: irreversibilidade, blast radius, exposição regulatória, confiança**. A proposta de refinamento aceita em discussão torna a reversibilidade **eixo primário verificável, classificado pelo mecanismo de reversão** (não pelo impacto):
  - `read-only` — sem mudança de estado;
  - `reversible` — o sistema desfaz diretamente (toggle, auto-expiração);
  - `external-reversible` — recuperável só por processo separado (restore de backup, ação de vendor, rollback manual);
  - `irreversible` — impossível desfazer (transferência de fundos, publicação externa, delete irrecuperável).

  Blast radius é eixo ortogonal que **só pode elevar, nunca rebaixar** a autoridade exigida ("worst-case governs"). Âncoras citadas: NIST SP 800-53 AC-6 (least privilege no nível da ação) e EU AI Act Art. 14. Frase-chave: "authz decides permission, reversibility decides the autonomy gate". [OWASP/AISVS issue #820](https://github.com/OWASP/AISVS/issues/820).
- **NIST AI RMF — Agentic Profile (Cloud Security Alliance)**: sistemas agênticos "can initiate irreversible real-world actions, amplify errors across delegation chains before any human can intervene" — o perfil existe justamente para pôr supervisão humana nesses pontos. [CSA Labs — Agentic NIST AI RMF Profile](https://labs.cloudsecurityalliance.org/agentic/agentic-nist-ai-rmf-profile-v1/).
- **Mapeamento ISA/IEC 62443 → GenAI (GenAI Security Crosswalk)**, mitigação direta: "Classify all OT agent tools by reversibility — **irreversible tool invocations require human confirmation, no exceptions**". [GenAI-Security-Crosswalk — Agentic_ISA62443.md](https://github.com/emmanuelgjr/GenAI-Security-Crosswalk/blob/main/agentic-top10/Agentic_ISA62443.md).
- SAFE-AI (framework acadêmico para LLMs em engenharia de software, arXiv 2025): taxonomia de comportamentos de IA por risco inerente, **reversibilidade e supervisão humana requerida** — sugestivo (baixo risco, reversível, supervisão mínima) → generativo → executivo. [arXiv 2508.11824](https://arxiv.org/pdf/2508.11824).

### 4.2 "Gates só em ações irreversíveis" — quem mais defende — **validado como convergência**

- Além das fontes de §3.1 da frente B (StackAI, Databricks, Traversaal, I Am Stackwell), a Onda 2 adiciona: OWASP AISVS C9.2 (acima), ISA 62443 crosswalk ("no exceptions"), PBHP — PauseBeforeHarmProtocol (protocolo open-source de "pausa auditável entre decisão consequente e dano": classificador de triagem por irreversibilidade, impacto em população vulnerável, assimetria de poder, potencial de amplificação; tiers HUMAN/MIN/CORE/ULTRA). [GitHub — pbhp](https://github.com/PauseBeforeHarmProtocol/pbhp).
- Articulação prática da regra ("Delegate the Undoable, Guard the Irreversible — tiering agent autonomy by reversibility"): autonomia se concede por classe de ação conforme a reversibilidade; o gatilho de gate não é inteligência nem confiança, é "whether the action could be undone at all". Caso real relatado: push de Remote Config em produção — revertível no git, mas os dispositivos que já receberam o valor não voltam; irreversibilidade *na prática* ≠ revertibilidade do código. [Antigravity Lab](https://antigravitylab.net/en/articles/agents/antigravity-agent-reversibility-tiered-autonomy-architecture).
- `[inferência do pesquisador]`: a classificação de 4 níveis de reversibilidade do OWASP (read-only / reversible / external-reversible / irreversible) é estritamente mais operacional que o binário "reversível/irreversível" e mapeia 1:1 para os passos do `pedido.criar`: buscas e matches = read-only; escrita com compensação documentada (estorno/cancelamento pela própria API) = reversible; escrita sem compensação = external-reversible ou irreversible. **A taxonomia de Helland (frente B) e a do OWASP são a mesma taxonomia vista por dois lados** — compensatable ≈ reversible, pivot ≈ ação sem compensação. A spec pode fundir as duas sem perda.

---

## 5. Confirmação única / batch confirmation: precedentes diretos

**A inferência mais carregada da Onda 1 sai desta pesquisa VALIDADA como padrão, com três precedentes documentados independentes.**

### 5.1 Terraform plan → apply — **validado (documentação oficial HashiCorp)**

- `terraform plan` "lets you preview the changes that Terraform plans to make"; **o plan sozinho não executa nada**. [HashiCorp — plan](https://developer.hashicorp.com/terraform/cli/commands/plan).
- `terraform apply` sem plano salvo: gera o plano e **pede confirmação antes de tocar em qualquer coisa**. Com plano salvo (`plan -out=tfplan`), "Terraform interprets the act of passing the plan file as the approval" — a separação revisão/execução é explícita. [HashiCorp — apply](https://developer.hashicorp.com/terraform/cli/commands/apply).
- Salvaguarda de plano stale: se o estado mudou entre plan e apply, Terraform **recusa aplicar o plano salvo e exige re-plan** — o exato análogo do nosso "a prévia expira se o contexto mudou". [Stategraph — Terraform Dry Run](https://stategraph.com/blog/terraform-dry-run).
- `-auto-approve` existe mas a prática recomendada é reservá-lo a pipelines que já gateiam num plano revisado separadamente; em pipelines corporativas o plano vira **artefato revisável** com approval gate humano (Azure DevOps Environments: aprovador revisa o plan artifact e aprova ou rejeita). [Stategraph](https://stategraph.com/blog/terraform-dry-run), [OneUptime — Azure DevOps pipelines com approval gates](https://oneuptime.com/blog/post/2026-02-16-how-to-build-azure-devops-pipelines-for-terraform-plan-and-apply-with-approval-gates/view).
- **O paralelo com o N2 é estrutural, não superficial**: plan = agregação de todas as decisões reversíveis (match, preço, frete) num documento único legível; apply = o pivot; o apply executa **exatamente o que foi revisado** (não re-deriva nada na hora da escrita); contexto mudou → revisão expira → re-deriva. `[inferência do pesquisador — o paralelo; os fatos sobre terraform são validados]`

### 5.2 AWS CloudFormation Change Sets — **validado (documentação AWS e best practice)**

- Change sets permitem "preview changes before executing them" — criar, inspecionar (o que será criado/modificado/deletado), e só então `execute-change-set`. É best practice documentada para produção: "Always use CloudFormation change sets to preview changes before executing updates on production stacks". [OneUptime — CloudFormation Change Sets](https://oneuptime.com/blog/post/2026-02-12-cloudformation-change-sets-safe-updates/view), [SystemsArchitect.io — CFN Security Best Practices](https://www.systemsarchitect.io/services/aws-cloudformation/security-best-practices), [comparação CFN vs Terraform previews](https://www.ituonline.com/blogs/aws-cloudformation-vs-terraform-the-best-choice-for-infrastructure-automation/).
- CDK (`cdk diff` antes de `cdk deploy`, que pede confirmação) e Pulumi (`pulumi preview`) seguem o mesmo padrão — é o padrão **da categoria inteira de CLIs de infra**, não de um vendor. [awesome-copilot aws-cdk SKILL.md](https://github.com/github/awesome-copilot/blob/main/skills/aws-cdk-python-setup/SKILL.md).
- CLIs de pacotes: `apt-get` mostra a transação completa (o que instala/remove/atualiza, espaço em disco) e pede confirmação antes de executar; `-y` assume sim. [Debian man — apt-get(8)](https://manpages.debian.org/bookworm/apt/apt-get.8.en.html). **Emergente como citação** (não detalha o formato do resumo), incluído como corroboração de categoria.

### 5.3 GOV.UK "Check your answers" — **validado (design system governamental com pesquisa de usuário)**

O precedente de UX mais próximo do nosso desenho, com decisões de detalhe já pesquisadas:

- **Uma única página de revisão imediatamente antes do submit**, para transações pequenas e médias; para transações grandes, uma página de revisão por seção. Justificativa documentada: aumenta confiança e **reduz taxa de erro (segunda chance de notar e corrigir antes de submeter)**. [GOV.UK Design System — Check answers](https://design-system.service.gov.uk/patterns/check-answers/).
- Detalhes operacionais que o N2 pode copiar: deixar claro que **a transação não está completa até o usuário confirmar**; quebrar o conteúdo em seções; mostrar só seções relevantes; o botão de submit nomeia a ação ("Send your claim form"); **link "Change" por seção** que volta ao passo específico com respostas pré-populadas e **retorna à página de revisão sem refazer o resto**; se a mudança implica novas perguntas, elas são feitas antes de retornar. [GOV.UK Design System — Check answers](https://design-system.service.gov.uk/patterns/check-answers/).
- O padrão é replicado nos design systems da Escócia, País de Gales e Chipre — padrão pan-governamental validado. [Digital Scotland](https://designsystem.gov.scot/patterns/check-answers), [gov.cy](https://gov-cy.github.io/govcy-design-system-docs/patterns/check_answers/).

### 5.4 Agentes: LangGraph interrupt — **validado (framework dominante)**

- O mecanismo HITL first-class do LangGraph é exatamente "pausar antes da ação consequente, apresentar payload, resumir com a decisão humana": `interrupt()` pausa o grafo com um payload (`question`, `content`, `options: ["approve","reject","edit"]`), o humano responde, e o grafo **resumo do checkpoint persistido com a resposta como input** — sem perder estado, sem refazer passos. [LangGraph — Human-in-the-Loop (Mintlify docs)](https://mintlify.com/langchain-ai/langgraph/concepts/human-in-the-loop), [padrão checkpoint→interrupt→resume para aprovação assíncrona](https://www.augmentcode.com/guides/async-ai-agent-workflows).

### Veredito da seção 5

A "confirmação única consolidada antes do pivot" deixa de ser inferência: é o padrão dominante em (a) CLIs de infra (terraform, CFN, pulumi, apt), (b) design de serviços digitais governamentais (GOV.UK), e (c) frameworks de agentes (LangGraph). O que continua sendo **inferência a validar em bancada** é apenas a forma específica do payload para LLM 0.8B (tamanho, estrutura JSON vs. prosa, posição no turno). `[inferência do pesquisador — a validação do padrão é das fontes; a forma do payload é nossa]`

---

## 6. Quando o humano rejeita: disposição do workflow

Prática documentada converge em **quatro disposições**, todas com precedente direto:

- **Descarta tudo, nada foi executado (terraform-style)**: rejeitar o prompt do `apply` = nenhuma ação executada; o operador volta a **editar a configuração e re-rodar plan**. O plano rejeitado é descartado; plano salvo que ficou stale é recusado. [Stategraph](https://stategraph.com/blog/terraform-dry-run). Análogo N2: rejeição global → workflow termina sem escrita, estado `rejeitado`, e qualquer retomada exige re-derivar a prévia.
- **Volta para a coleta do slot específico (GOV.UK-style)**: o link "Change" por seção leva ao passo exato com dados pré-populados e retorna à revisão sem refazer o resto; mudanças que implicam novas perguntas as disparam antes do retorno. [GOV.UK — Check answers](https://design-system.service.gov.uk/patterns/check-answers/). Análogo N2: rejeição parcial (cliente errado) → volta ao passo de match com os demais slots preservados.
- **Edita e aprova a versão editada (LangGraph-style)**: `options: ["approve","reject","edit"]` — o humano pode corrigir o payload e o grafo segue com a versão corrigida. [LangGraph HITL](https://mintlify.com/langchain-ai/langgraph/concepts/human-in-the-loop). Análogo N2: trocar o candidato do match (escolher a outra Fabiana) mantendo o resto da prévia.
- **Rejeição vira dado de treino (MDM-style)**: em Tamr/Zingg, o override humano alimenta o re-treino; rejeitar um par é rotulá-lo como não-match (o rótulo negativo mais valioso que existe — veio de revisão humana da zona cinzenta). [Tamr](https://www.tamr.com/ai-ml-mastering), [Zingg active learning](https://www.zingg.ai/post/fellegi-sunter-model-limitations-modern-entity-resolution). Análogo N2: persistir toda decisão HITL (aprova/rejeita/edita + payload) no log — é o rótulo de calibração futuro e o dado de fine-tuning (frente G).
- `[inferência do pesquisador]`: as quatro disposições não são excludentes — o desenho mínimo do N2 deveria suportar: `rejeitar` (descarta tudo, estado terminal, nada escrito), `corrigir <slot>` (volta à coleta daquele slot preservando o resto) e `trocar candidato` no match. E toda decisão vai para o log como rótulo. O estado intermediário é o `aguardando_hitl` já previsto na FSM da frente B.

---

## 7. Métricas de ER para bancada

### 7.1 Métricas consagradas — **validado**

- **Pairwise precision / recall / F1** é o padrão da literatura de ER (problema de classificação binária extremamente desbalanceado — pouquíssimos matches entre muitos pares). [Neural Networks for Entity Matching: A Survey — §7 Evaluation](https://arxiv.org/pdf/2010.11075), [FlexER — §5.2.3](https://arxiv.org/pdf/2209.07569.pdf), [Tilores — Precision and Recall in ER](https://tilores.io/content/precision-and-recall-in-entity-identity-resolution/).
- **Senzing `sz_audit`**: compara resultado contra truth set e calcula precision, recall, F1 — é a forma comercial empacotada da mesma métrica. [Senzing Docs — Auditing](https://www.senzing.com/docs/tutorials/eda/eda_audit/).
- **Ressalva metodológica importante (Binette, "How to Evaluate Entity Resolution Systems", 2024)**: estimativas de precision podem ser enviesadas e, combinadas com recall em F1, **inverter o ranking entre algoritmos** — métricas em nível de cluster e cuidado com o desenho amostral da avaliação importam. [arXiv 2404.05622](https://arxiv.org/pdf/2404.05622).

### 7.2 Métricas por banda e de carga (o desenho específico do N2) — **validado com adaptação**

Do paper NHS/UCL (§3.1): medir **match rate verdadeiro por banda de score** e o erro da estimativa por banda — é assim que se sabe se os thresholds estão no lugar certo (banda auto deve ter match rate ≈99%+, zona cinzenta é onde a taxa é intermediária). [arXiv 2608.01401](https://arxiv.org/pdf/2608.01401). Do Splink: matriz de confusão por threshold sobre labels. [Splink threshold tool](https://moj-analytical-services.github.io/splink/charts/threshold_selection_tool_from_labels_table.html).

Tabela proposta para a bancada do N2 (`[inferência do pesquisador — composição das fontes acima; cada linha tem lastro, a tabela como produto é nossa]`):

| Métrica | Definição | Alvo/por quê |
|---|---|---|
| **Taxa de falso-auto-aceita** | FP na banda auto / total auto-aceitos | A métrica crítica do desenho — é o erro que vira pedido errado; MDM comercial otimiza contra over-merging (Informatica, §2.2). Alvo inicial: <1% |
| **Match rate por banda** | % de matches verdadeiros em cada banda (auto/revisão/rejeita) | Auto ≳99%; zona cinzenta intermediária; se a banda de revisão está cheia de matches óbvios, threshold auto está alto demais |
| **Precision/recall pairwise global** | contra truth set rotulado | Métrica consagrada; recall baixo = matches perdidos na banda rejeita |
| **Taxa de revisão (carga)** | % de casos que caem na banda HITL | Orçamento clerical — paper NHS operou com 5–7%; cada ponto aqui é fricção para o operador |
| **Gap top1−top2 (ambiguidade)** | distribuição da distância de score entre 1º e 2º candidato | Proxy da perplexidade condicional; gap pequeno na banda auto = risco de auto-aceitar a Fabiana errada |
| **Taxa de correção HITL** | % de revisões onde o humano discorda do top1 | Mede se a banda está bem posicionada: ~0% = banda inútil (auto-aceitaria tudo certo); muito alta = banda necessária mas threshold auto talvez agressivo |
| **Tempo/tokens por revisão** | latência da decisão humana e tamanho do payload | Restrição da frente C (saída ≤200–500 tokens) e da frente B (decisão <90s) |

---

## Implicações para o N2 (candidatas a instrução normativa)

1. **Estimação de parâmetros em duas fases** `[E]` — fase bootstrap: u por amostragem aleatória de pares + m por EM com blocking enriquecido (receita Splink, §1.1); fase calibração: 30–80 rotulações clericais colhidas na banda cinzenta (âncora: 30–40 do Zingg, §1.2) usadas para posicionar thresholds, não para treinar modelo. Validar em bancada se o piso de ~30 rótulos basta para thresholds estáveis no cadastro do caso.

2. **Thresholds se escolhem por matriz de confusão sobre rotulados, nunca por teoria** `[N]` — ferramenta de seleção de threshold (score × FP/FN) é artefato obrigatório da calibração; regra de afrouxamento: começar conservador e relaxar gradualmente, porque o erro temido é o falso-auto-aceita (over-merge), não o falso-negativo (§2.2, Informatica + Splink + exemplo dengue).

3. **Não calibrar score como probabilidade no piloto** `[N]` — bandas precisam só de ordenação; emitir `match_weight`/score ranqueável, não `probability` semântica. Se probabilidade for emitida um dia: Platt scaling (amostra pequena), nunca isotonic <1000 amostras (§2.1, Niculescu-Mizil & Caruana).

4. **Largura da banda de revisão = a zona de mistura, medida empiricamente** `[E]` — posicionar os dois thresholds de modo que a banda cubra os scores com match rate intermediário (o erro mora nas bandas médias, não nas extremas, §3.1); orçamento clerical de referência: 5–7% dos casos. Validar em bancada com o cadastro real.

5. **Ambiguidade (gap top1−top2) como critério independente de revisão** `[E]` — mesmo com top1 acima do threshold auto, gap pequeno para o 2º candidato força banda de revisão (o caso "duas Fabianas"). Baseado na perplexidade condicional do paper NHS/UCL (§3.1); a regra específica por gap é nossa, a testar.

6. **Payload de revisão padronizado** `[E]` — dois registros lado a lado + decomposição do score por campo (concorda/discorda + peso, modelo waterfall Splink) + candidatos alternativos com scores + contexto de negócio (histórico, lista de preço). Caber em ~200–400 tokens (restrição frente C). Formato exato validar em bancada com a 0.8B (§3.2).

7. **Classificação de risco dos passos em 4 níveis de reversibilidade (OWASP AISVS C9.2)** `[N]` — `read-only` / `reversible` (sistema desfaz) / `external-reversible` (desfaz por processo separado) / `irreversible`; blast radius só eleva o gate; "authz decides permission, reversibility decides the autonomy gate". Funde com Helland: compensatable ≈ reversible, pivot ≈ sem compensação. O metadado `risk` do N1 passa a carregar essa classe (§4).

8. **Confirmação única consolidada antes do pivot — PROMOVIDA de inferência a padrão validado** `[N]` — precedentes: terraform plan→apply (incluindo recusa de plano stale e plano como artefato de aprovação), CloudFormation change sets, GOV.UK Check-answers, LangGraph interrupt (§5). A spec incorpora como norma: um só gate agregando prévia completa; a prévia executada é exatamente a revisada; **contexto mudou → prévia expira → re-derivar** (salvaguarda stale-plan do terraform).

9. **Forma do payload de confirmação para LLM 0.8B continua em bancada** `[E]` — tamanho, JSON vs. prosa, posição no turno. O padrão é normativo; a apresentação concreta não tem fonte e é restrição do consumidor (frente C).

10. **Disposições da rejeição humana: `rejeitar` / `corrigir <slot>` / `trocar candidato`** `[N]` — rejeitar = estado terminal sem escrita (terraform-style); corrigir = volta à coleta do slot preservando os demais (GOV.UK-style); trocar candidato = edit no match (LangGraph-style). Toda decisão HITL persistida no log como rótulo de calibração e dado de fine-tuning (MDM-style + frente G) (§6).

11. **Métricas de ER da bancada fixadas** `[N]` — taxa de falso-auto-aceita (métrica crítica, alvo inicial <1%), match rate por banda, precision/recall pairwise vs. truth set, taxa de revisão (carga), gap top1−top2, taxa de correção HITL, tokens/latência por revisão (tabela §7.2). Ressalva Binette: cuidado com precision enviesada em amostras pequenas — reportar contagens brutas junto das taxas.

---

## Apêndice — fontes por tema

- **Estimação FS/EM**: [Zingg — 5 FS Limitations](https://www.zingg.ai/post/fellegi-sunter-model-limitations-modern-entity-resolution) · [Splink Discussion #2548](https://github.com/moj-analytical-services/splink/discussions/2548) · [Splink](https://moj-analytical-services.github.io/splink/index.html) · [tese Sciensano (PDF)](https://www.sciensano.be/sites/default/files/thesis_manuscript_finababerete_full_final_v28122023.pdf) · [Robin Linacre — EM intuition](https://www.robinlinacre.com/em_intuition/)
- **Calibração**: [Niculescu-Mizil & Caruana ICML 2005 (PDF)](https://www.cs.cornell.edu/~alexn/papers/calibration.icml05.crc.rev3.pdf) · [Louis Aslett — model assessment](https://www.louisaslett.com/StatML/notes/model-assessment-and-combination.html) · [Springer DLBCL calibration](https://link.springer.com/article/10.1186/s12911-020-01354-0) · [arXiv 2608.01401](https://arxiv.org/pdf/2608.01401)
- **MDM comercial**: [Oracle TCA (PDF)](https://docs.oracle.com/cd/B40089_10/current/acrobat/120hzrg.pdf) · [Informatica match&merge](https://www.thebasictechinfo.com/informatica-mdm/match-and-merge-rules-in-informatica-mdm-a-complete-hands-on-guide/) · [Senzing Auditing](https://www.senzing.com/docs/tutorials/eda/eda_audit/) · [Tamr AI/ML](https://www.tamr.com/ai-ml-mastering) · [Splink threshold tool](https://moj-analytical-services.github.io/splink/charts/threshold_selection_tool_from_labels_table.html)
- **Banda de revisão / evidência**: [arXiv 2608.01401 — Ambiguity-Aware Clerical Review](https://arxiv.org/pdf/2608.01401) · [Splink waterfall chart](https://moj-analytical-services.github.io/splink/charts/waterfall_chart.html) · [Splink comparison viewer](https://moj-analytical-services.github.io/splink/charts/comparison_viewer_dashboard.html) · [CROW (PMC)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13177585/) · [CROW original](https://pmc.ncbi.nlm.nih.gov/articles/PMC9644659/) · [HRB DASSL (PDF)](https://www.hrb.ie/wp-content/uploads/2024/05/Proof-of-Concept_Technical_Prototype_for_Data_Access_Storage_Sharing_and_Linkage_DASSL_to_support_research_and_innovation_in_Ireland.pdf) · [Tilores on Splink](https://tilores.io/content/what-we-love-about-splink/)
- **HITL por risco**: [OWASP AISVS #820](https://github.com/OWASP/AISVS/issues/820) · [CSA — NIST AI RMF Agentic Profile](https://labs.cloudsecurityalliance.org/agentic/agentic-nist-ai-rmf-profile-v1/) · [GenAI-Security-Crosswalk ISA62443](https://github.com/emmanuelgjr/GenAI-Security-Crosswalk/blob/main/agentic-top10/Agentic_ISA62443.md) · [SAFE-AI arXiv 2508.11824](https://arxiv.org/pdf/2508.11824) · [PBHP](https://github.com/PauseBeforeHarmProtocol/pbhp) · [Antigravity Lab — reversibility tiering](https://antigravitylab.net/en/articles/agents/antigravity-agent-reversibility-tiered-autonomy-architecture)
- **Confirmação única**: [HashiCorp plan](https://developer.hashicorp.com/terraform/cli/commands/plan) · [HashiCorp apply](https://developer.hashicorp.com/terraform/cli/commands/apply) · [Stategraph dry-run](https://stategraph.com/blog/terraform-dry-run) · [OneUptime Azure DevOps gates](https://oneuptime.com/blog/post/2026-02-16-how-to-build-azure-devops-pipelines-for-terraform-plan-and-apply-with-approval-gates/view) · [OneUptime CFN change sets](https://oneuptime.com/blog/post/2026-02-12-cloudformation-change-sets-safe-updates/view) · [SystemsArchitect CFN best practices](https://www.systemsarchitect.io/services/aws-cloudformation/security-best-practices) · [GOV.UK Check answers](https://design-system.service.gov.uk/patterns/check-answers/) · [Digital Scotland](https://designsystem.gov.scot/patterns/check-answers) · [gov.cy](https://gov-cy.github.io/govcy-design-system-docs/patterns/check_answers/) · [LangGraph HITL](https://mintlify.com/langchain-ai/langgraph/concepts/human-in-the-loop) · [augmentcode async HITL](https://www.augmentcode.com/guides/async-ai-agent-workflows) · [apt-get(8)](https://manpages.debian.org/bookworm/apt/apt-get.8.en.html)
- **Rejeição**: mesmas fontes de confirmação + [Tamr](https://www.tamr.com/ai-ml-mastering) · [Zingg](https://www.zingg.ai/post/fellegi-sunter-model-limitations-modern-entity-resolution)
- **Métricas**: [NN for Entity Matching survey (PDF)](https://arxiv.org/pdf/2010.11075) · [Binette — How to Evaluate ER (PDF)](https://arxiv.org/pdf/2404.05622) · [FlexER (PDF)](https://arxiv.org/pdf/2209.07569.pdf) · [Tilores precision/recall](https://tilores.io/content/precision-and-recall-in-entity-identity-resolution/) · [Senzing Auditing](https://www.senzing.com/docs/tutorials/eda/eda_audit/) · [er-evaluation package](https://er-evaluation.readthedocs.io/en/latest/er_evaluation.metrics.html)
