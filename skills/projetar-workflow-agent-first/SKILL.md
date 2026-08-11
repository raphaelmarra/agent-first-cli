---
name: projetar-workflow-agent-first
description: Use quando precisar transformar o modelo de uma API (grafo + metadados do Núcleo 1) em um workflow de tarefa de negócio executável por agente — ou quando o usuário disser "desenha o workflow", "projeta a tarefa", "executa o Núcleo 2"
---

# Projetar workflow agent-first (Núcleo 2)

## Overview

Transformar o **modelo da API** (saída do Núcleo 1: endpoints com slots, match_role, default_source, risk, constraints, errors + grafo) em um **workflow de tarefa de negócio** ("cria um pedido pra Fabiana"): contrato da tarefa, máquina de estados, payload de confirmação e JSON de saída.

**Princípio-mãe:** o consumidor final é uma LLM pequena (~0.8B). O workflow carrega o estado para o modelo não precisar lembrar; o erro carrega a correção para o modelo não precisar raciocinar.

**Base normativa:** o núcleo operacional está inline nesta skill — ela é auto-contida para execução. Aprofundamento opcional: `metodologia/pesquisas/2026-08-11-nucleo2/` (10 frentes de pesquisa). Cada regra abaixo cita sua fonte; regra marcada `[bancada]` ainda não é norma — aplicar como está, sem variar.

**v0.2 (2026-08-11):** entra a **passada de autonomia** (§1, item 4) — causa-raiz do gap da v0.1: regra existia como vocabulário sem procedimento operacional.

**v0.3 (2026-08-11):** entra o **gate de conclusão** (seção própria) + passada estendida a slots de match — causa-raiz: executor declarava "pronto" sem artefato de prova completo (postmortem 0002).

## Regras inegociáveis

- **Estado no workflow, não no contexto do modelo.** Sem isso, modelos ≤1B fazem ~1,4% em tarefas multi-turn (BFCL V4, Qwen3-0.6B). O modelo recebe por turno: estado resumido + o que falta + comandos possíveis. Nunca o histórico inteiro.
- **Modelo pequeno não se autocorrige** (arXiv 2606.08471): todo erro carrega a correção embutida. Prosa para o modelo interpretar é falha de desenho.
- **Gate humano só antes do pivot** (taxonomia de Helland: retriable | compensatable | **pivot** = escrita sem compensação). Gate em passo reversível é ruído que ensina o humano a clicar sem ler.
- **Lacuna se registra, nunca se inventa** — mesma regra-mãe do Núcleo 1. O modelo da API não diz → vira checkbox de lacuna no contrato.

## Roteiro

### 1. Contrato da tarefa (a fonte da verdade)

Um documento por tarefa. Derivar dos modelos do N1, nunca da intuição:

1. **Slots:** o que a tarefa precisa (cliente, itens, pagamento...). Cada slot: resolve por busca (informable), pergunta (requestable) ou infere de `default_source` (histórico/cadastro). **Nunca perguntar em aberto o que é inferível.**
2. **Passos classificados (Helland × OWASP AISVS):** cada chamada como read-only | reversible | external-reversible | irreversible, e retriable | compensatable | pivot. Risco é por **chamada-com-payload**, não por endpoint: o pivot do Tiny (`incluir-pedido`) atualiza o cadastro do cliente por padrão — side effects se neutralizam por padrão (`atualizar_cliente="N"`) e se declaram na prévia.
3. **Schema enxuto:** ≤10–30 campos, ≤2 níveis de aninhamento, enums curtos (JSONSchemaBench: 100+ campos degrada; 369 → 0% de validade).

4. **Passada de autonomia (obrigatória antes de aceitar qualquer pergunta ao humano):** para cada slot requestable e cada HITL proposto, enumerar MECE **todas** as classes de fonte candidata:
   - (a) **busca direta** — endpoint de pesquisa do recurso;
   - (b) **cadastro e relacionados** — campos do registro já resolvido e seus vinculados;
   - (c) **histórico de operações anteriores** — registros passados do mesmo recurso/cliente;
   - (d) **tabelas de domínio** — endpoints de vocab/referência;
   - (e) **derivação** — valor calculável de outros campos já coletados.

   Para cada classe, três perguntas: existe endpoint no modelo? é alcançável com as chaves já resolvidas? retorna o valor? **Pergunta ao humano só é aceita com prova de esgotamento** — cada fonte reprovada com motivo ancorado no modelo. Valor inferido de fonte vai à prévia como sugestão com proveniência, nunca como pergunta. Guidewords de checagem (HAZOP, IEC 61882): *PART OF* — enumerei só parte das fontes? *OTHER THAN* — usei o humano como fonte onde dado existia?

   **A passada cobre também slots de match** (escolha entre candidatos — variação de produto, cliente homônimo): o histórico e o cadastro podem **sugerir o candidato** antes de perguntar. Pergunta de match sem esgotamento provado é falha idêntica à de valor.

### 2. Máquina de estados

Cinco estados + um: `coletando → resolvendo → aguardando_hitl → executando → verificado`, mais **`incerto`** (timeout/falha de rede após envio de escrita). Persistido a cada transição (FSM mínima: enum + `avancar` — o journal do durable execution sem engine).

**Idempotência emulada no CLI** (a API raramente ajuda): chave gerada pelo CLI por operação de escrita — ou campo de unicidade da própria API (Tiny: `numero_pedido_ecommerce` rejeita duplicata documentado). Saída de `incerto`: **busca de conteúdo antes de reenviar** (`pesquisar-pedidos?numeroEcommerce=`), nunca retry cego de escrita.

### 3. Entity resolution (match)

Três bandas (Fellegi-Sunter → MDM): auto-aceita | revisão humana | rejeita. Calibração de thresholds por amostra com Platt scaling (amostra <1000 — Niculescu-Mizil & Caruana, ICML 2005), nunca número mágico `[bancada: piso ~30 rótulos]`.

- **Ambiguidade é eixo independente do score:** gap top1−top2 pequeno força revisão mesmo com top1 alto ("duas Fabianas").
- **Payload de revisão:** candidato + evidências concordantes/discordantes + alternativos, em 200–400 tokens.
- Humanos rejeitam de 3 jeitos: rejeitar tudo | corrigir slot | trocar candidato — prever as 3 disposições.

### 4. JSON de saída (a interface com o agente)

**Sucesso:** dados + `warnings[]` (caveats da doc, estruturados, referência à constraint do N1) + `next_steps[]` (comandos invocáveis, derivados do grafo). Ambos são gaps de mercado — ninguém emite.

**Erro em 2 canais (modelo MCP):**
- **Protocolo** (nada aconteceu): retry cego seguro, exit code.
- **Negócio** (estruturado no payload): `codigo` estável namespaced `dominio.MOTIVO` (só-aditivo, mensagem opaca — Stripe/AIP-193), `campo`, `esperado`, `recebido`, `sugestao` — e `retentar_com` com `aplicabilidade: machine_applicable | needs_confirmation` (precedente: rustc `MachineApplicable`) `[bancada: formato exato]`.

**Retries:** o modelo retenta 2–3× com correção; esgotou → HITL (doc oficial Anthropic). Quem decide retry é o CLI por tabela, nunca o modelo.

**Outcomes de busca são 3, não 2** (caso Tiny): `ok` | `vazio-significativo` (zero resultados documentado como erro — cod 20) | `erro`. Envelope com erro por registro sob status global OK exige parser de 2 camadas; código polissêmico (cod 30 = 3 condições) mapeia por (endpoint, código, padrão de mensagem).

### 5. Confirmação única antes do pivot

Validado (terraform plan→apply; CloudFormation change sets; GOV.UK check-answers; LangGraph interrupt): consolidar **tudo** numa prévia única de ~200–400 tokens — o que será escrito, evidências dos matches, side effects neutralizados, o que ficou em lacuna. Plano aprovado = aprovação; contexto mudou → prévia expira (terraform recusa plan stale).

### 6. Saídas do N2

- **Contrato da tarefa** (interno, fonte da verdade).
- **Export Arazzo 1.1** (retry e branch nativos) + extensões `x-n2-*` para pivot/HITL/compensação/bandas-ER.
- **Log de trajetória JSONL** ("logar rico, render tarde" — Salesforce APIGen): turnos user/assistant/tool separados, flag `train`, campo `outcome` verificável via read-after-write. É o dataset de fine-tuning futuro; loga-se tudo, filtra-se na montagem. PII fica local; dataset é artefato derivado anonimizado (LGPD art. 5º).
- **Introspecção gerada:** comando `schema` (funciona sem auth/rede — clispec v0.2, `additionalProperties` aberto p/ metadados N1/N2) + SKILL.md da tarefa (precedente: gws `generate-skills`). llms.txt não gerar (97% zero requests — Ahrefs).

## Gate de conclusão (obrigatório)

"Pronto" não se declara — se prova (postmortem 0002). Antes de entregar:

- **Tabela de autonomia completa:** todos os slots da tarefa × as 5 classes de fonte (§1, item 4), cada célula com veredito ancorado ou "n/a" justificado. **Célula vazia ou sem motivo = trabalho não concluído** — inclusive slots de match.
- **Toda afirmação de esgotamento cita a tabela.** "Não achei" sem a enumeração é falha de método.
- **Pré-mortem do artefato:** imagine o workflow falhando em produção — liste os 3 motivos mais prováveis e o que os cobre (Klein, HBR 2007: prospective hindsight gera ~30% mais modos de falha).
- **Verificação adversarial: quem dispara é o orquestrador, nunca você.** Registre no artefato "verificação adversarial: pendente externa". Um segundo agente vai conferir a tabela célula a célula e atacar cada "esgotado".

## Erros comuns

- **Perguntar o inferível** — `default_source` existe para o agente chegar com confirmação, não com pergunta aberta.
- **Pergunta sem prova de esgotamento** — toda pergunta ao humano exige a enumeração MECE de fontes reprovadas (§1, item 4); "não achei" sem listar o que tentou é falha de método.
- **Declarar pronto sem a tabela de autonomia completa** — "terminei" sem evidência é falha de método (postmortem 0002); célula vazia = não concluído.
- **Retry cego de escrita após timeout** — passa por `incerto` + busca de conteúdo; reenvio direto duplica (ou degrada a erro, quando há unicidade).
- **Erro em prosa** — o modelo pequeno não extrai correção de texto; estrutura ou HITL.
- **Gate humano em passo reversível** — banaliza a confirmação; gate é só no pivot.
- **Side effect silencioso no pivot** — neutralizar por padrão e declarar na prévia; o humano aprova o que entende.
- **Schema profundo/verboso** — >2 níveis, >30 campos, enum longo: o 0.8B quebra na gramática.
- **Estado no contexto** — histórico inteiro por turno derruba 7–91% (LongFuncEval); estado no CLI, resumo no turno.

## Saída

Contrato da tarefa (slots, passos classificados, FSM, ER, JSON de saída, payload de confirmação) + lacunas registradas + export Arazzo + log de trajetória ligado desde o primeiro run.
