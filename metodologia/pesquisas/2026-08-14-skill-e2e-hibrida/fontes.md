# Pesquisa — composição da skill E2E híbrida

**Data de verificação:** 2026-08-14  
**Status:** base de pesquisa da candidata; não altera a arquitetura oficial

## Decisão enquadrada

Compor uma skill única que transforme intenção de negócio e documentação oficial de API
em um CLI agent-first específico, sem perder a semântica entre N1, N2 e N3. A unidade de
análise é o meta-framework; o CLI de uma API é evidência. O contexto é tier 3: escritas
externas, estado distribuído e possibilidade de efeito irreversível exigem rastreabilidade,
teste independente, recuperação e autoridade explícita.

## Evidência local determinante

- O N1 preserva proveniência e lacunas, mas suas candidatas recentes não fecharam o
  contrato do consumidor de forma repetível.
- O N2 v0.3.3 formaliza objetivo, resolução, guardas, HITL, idempotência e outcomes, porém
  seu contrato integral é pesado como dependência de runtime.
- O N3 especifica journal, resume, transporte, testes de estado e IV&V, mas a engine
  universal ainda não demonstrou ser a menor arquitetura suficiente.
- A skill E2E v0.3 reduziu artefatos e tamanho, mas apagou a fonte semântica de N2. A
  bancada `2026-08-13-n2-interno-vs-contrato-smoke-02` terminou em `REFUTA_CANDIDATA`.
- O postmortem 0012 mostrou uma falha adicional: a intenção de negócio foi reduzida no
  cenário e no briefing antes do executor. Os autotestes passaram contra o contrato
  errado porque não existia um gate executável de `intenção -> cenário -> teste`.

## Stack mínimo selecionado

| Papel | Fragmento | Tipo | Saída exclusiva | Motivo de inclusão |
| --- | --- | --- | --- | --- |
| Espinha dorsal | Situational Method Engineering | meta-método | método ajustado ao risco | evita uma checklist única para leitura e escrita crítica |
| Intenção | Goal Contract + Quality Attribute Scenarios | artefato + técnica | baseline testável de resultado, proibições e qualidades | impede que endpoint substitua objetivo de negócio |
| Interfaces | Contract-Based Design + consumer contracts | método | obrigações de cada handoff | fecha N1 -> decisão -> teste -> CLI |
| Representação | ODG factual + IR mínima de decisão + Source Map | IRs | duas fontes semânticas separadas e rastreáveis | preserva fatos neutros e torna o lowering verificável |
| Arquitetura | ATAM leve | avaliação por cenários | riscos, sensibilidades e trade-offs | compara runtime genérico, lowering efêmero e compilação híbrida |
| Compilação | Translation Validation por entrega | garantia | prova por artefato de que a tradução preserva cláusulas | é proporcional enquanto provar o compilador inteiro não é |
| Qualidade | Eval-Driven + Risk-Based Testing | prática + estratégia | cenários, slices e gates | mede comportamento observável e concentra profundidade no risco |
| Independência | IV&V + behavioral/trajectory evals | governança + teste | veredito externo | impede que o produtor aprove seus próprios oráculos |
| Segurança | Threat Modeling + Authority Boundary | técnica + controle | ameaças, limites de ação e testes | cobre conteúdo hostil e uso indevido de ferramentas |
| Argumento | CAE leve | artefato | claim, evidência, defeater e estado | torna a prontidão auditável sem adotar GSN/SACM completos |

ReAct é usado apenas no processo de construção: raciocinar internamente, agir, observar e
replanejar a partir de evidência. Não entra no runtime do CLI, não autoriza ampliar escopo
e não substitui gates determinísticos antes de efeitos externos.

## Alternativas excluídas

| Alternativa | Razão decisiva |
| --- | --- |
| N2 integral interpretado em runtime | preserva semântica, mas mantém engine universal e custo de formato ainda não justificados pelos casos |
| N2 inteiramente efêmero | menor, porém não oferece fonte independente para validar a tradução e já permitiu erosão de intenção |
| Concatenar as três skills | mantém handoffs e soma cerimônia sem redefinir suas interfaces |
| KAOS completo | rigor maior que o necessário para a baseline curta de intenção |
| PDDL/HTN | o workflow é conhecido; modelo de ação e planner acrescentariam custo e novas hipóteses |
| SACM/GSN completo | interoperabilidade formal de assurance case não é requisito atual; CAE leve basta |
| STPA em todo caso | desproporcional para leitura ou escrita reversível; permanece condicional a alto impacto |
| Arazzo como fonte canônica | representa sequências de API, mas não cobre sozinho autoridade, HITL, incerteza transacional e garantia |

## Fontes primárias e status

- OpenAPI Initiative, **Arazzo Specification 1.1.0**, publicada em 2026-05-17:
  <https://spec.openapis.org/arazzo/latest.html>. Usar como export de interoperabilidade,
  não como substituto do contrato de decisão.
- Carnegie Mellon Software Engineering Institute, **Architecture Tradeoff Analysis Method**:
  <https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/>.
- Pnueli, Siegel e Singerman, **Translation Validation**, TACAS 1998:
  <https://dblp.org/rec/conf/tacas/PnueliSS98>.
- Yao et al., **ReAct: Synergizing Reasoning and Acting in Language Models**, ICLR 2023:
  <https://arxiv.org/abs/2210.03629>.
- Pact, **Consumer-Driven Contract Testing**:
  <https://docs.pact.io/>.
- OWASP Agentic Security Initiative, **Agentic AI — Threats and Mitigations**:
  <https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/>.
- Anthropic, **Demystifying evals for AI agents**, 2026-01-09:
  <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>.

As fontes definem métodos e mecanismos; não provam eficácia universal desta composição.
A eficácia da composição permanece hipótese da bancada.

## Saturação

Duas expansões dirigidas — primeiro por opções arquiteturais e segurança, depois por
garantia de tradução e avaliação de agentes — não mudaram o stack. A segunda expansão
reforçou a separação entre outcome e trajetória, mas não adicionou outro fragmento. A
pesquisa para esta candidata está saturada; novos métodos só entram diante de um gap
material não coberto.

