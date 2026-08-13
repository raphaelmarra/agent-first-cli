---
name: projetar-workflow-agent-first
description: Use quando precisar transformar o modelo de uma API (grafo + metadados do Núcleo 1) em um workflow de tarefa de negócio executável por agente — ou quando o usuário disser "desenha o workflow", "projeta a tarefa", "executa o Núcleo 2"
---

# Projetar workflow agent-first (Núcleo 2)

## Overview

Transformar o **modelo da API** (saída do Núcleo 1: endpoints com slots, match_role, default_source, risk, constraints, errors + grafo) em um **workflow de tarefa de negócio** ("cria um pedido pra Fabiana"), persistido como **contrato da tarefa em YAML** — a fonte única (ADR 0004). Markdown é render; editar render à mão é proibido.

**Princípio-mãe:** o consumidor final é uma LLM pequena (~0.8B). O workflow carrega o estado para o modelo não precisar lembrar; o erro carrega a correção para o modelo não precisar raciocinar.

**Método:** 4 passadas em óticas diferentes + gate externo (padrão N1: cada passada vê o que a anterior não vê). Nenhuma passada se declara concluída sem seu artefato de prova.

**Base normativa:** auto-contida para execução. Aprofundamento opcional: `metodologia/pesquisas/2026-08-11-nucleo2/`. Regra marcada `[bancada]` ainda não é norma — aplicar como está, sem variar.

**v0.3 (2026-08-11):** reescrita em óticas — passada 0 (escopo), auditoria mecânica de completude, estresse adversarial, coerência, gate externo; regra de completude de warnings (auditoria: 52% sem ela); passada de autonomia cobre slots de match; saída em YAML (fonte única).

**v0.3.1 (2026-08-11):** passada 2 ganha gate de parse e varredura de warnings pela lista-mestra. Série de validação: baseline 6,0 → v0.1 9,0 → v0.2 10,0 → v0.3 11,5/12 blind → estresse v0.3.1 PASSOU (superseded por v0.3.2).

**v0.3.2 (2026-08-12) — superseded por v0.3.3.** Entrou a **política de interação "fechamento proativo com confirmação"** (confirm, don't ask — modelo canônico de 4 bandas, Jurafsky & Martin SLP3 cap.15; pesquisa-L) e a fonte **vocabulário observado** (data profiling, OWA). Validada no caso cadastro de produto (`tests/bench/2026-08-12-n2-v032-confirmacao/`).

**v0.3.3 (2026-08-12) — VERSÃO OFICIAL (produção).** Fechamento dos gaps verificados no estudo N3 (`matriz-insumos.md` §3.3): gate de conformidade com `envelope.schema.json` v0.2 (causa-raiz D6 morta), scorer de ER com default conservador (G-E-3), guardas de transição tipadas (L-D-1; emenda de bancada: `busca_inconclusiva` + regra anti-colisão), fingerprint de prévia `plano_hash` + regra da chave de idempotência (G-E-5/G-E-10), outcome `dry_run` (L-D-2) e `next_steps` com `papel` (G-E-12). Validada em `tests/bench/2026-08-12-n2-v033-envelope-er/`: gates parse+envelope PASS (0 violações), blind 5+5 mediana 14,5/16 vs baseline 12,0 — sem regressão nos 12 itens originais, salto nos 4 novos.

## Regras inegociáveis

- **Estado no workflow, não no contexto do modelo.** Sem isso, modelos ≤1B fazem ~1,4% em tarefas multi-turn (BFCL V4, Qwen3-0.6B). O modelo recebe por turno: estado resumido + o que falta + comandos possíveis. Nunca o histórico inteiro.
- **Modelo pequeno não se autocorrige** (arXiv 2606.08471): todo erro carrega a correção embutida. Prosa para o modelo interpretar é falha de desenho.
- **Gate humano só antes do pivot** (Helland: retriable | compensatable | **pivot** = escrita sem compensação). Gate em passo reversível é ruído que ensina o humano a clicar sem ler.
- **Lacuna se registra, nunca se inventa** — regra-mãe do Núcleo 1. O modelo da API não diz → vira `lacuna` no contrato, nunca suposição.
- **"Pronto" não se declara — se prova** (postmortem 0002): cada passada entrega artefato verificável; declaração sem artefato é falha de método.
- **Fechamento proativo com confirmação (confirm, don't ask).** O default é **inferir e pedir só confirmação** — pergunta aberta é a exceção. Por slot, a evidência decide a ação (modelo de 4 bandas, Jurafsky & Martin SLP3 cap. 15): evidência forte → **aceitação silenciosa**; boa → **confirmação implícita** (sugestão na prévia consolidada); parcial → **confirmação explícita** (pergunta de verificação com candidato, nunca aberta); nenhuma → **pergunta aberta**, só com prova de esgotamento. O modulador é o **custo do erro** = classe de reversibilidade: slot que alimenta escrita irreversível sobe uma banda e aparece **destacado** na prévia (campos pré-preenchidos são pulados pelo humano — Shopify; irreversível precisa de saliência, não só de default).

## Roteiro

### Passada 0 — Escopo da tarefa (inventário)

Antes de desenhar, derive o kit da tarefa do grafo (pesquisa-K): **1 pivot + fecho transitivo de leituras**. Escritas aninhadas no fecho → **sub-pivots registrados** (entram na mesma prévia — ex.: cadastrar cliente dentro de criar pedido). Estornos/reversões → vínculo `compensa → tarefa-mãe`. Régua MECE: toda escrita é pivot de exatamente uma tarefa. **Artefato:** lista de passos candidatos, cada um tipado (read / write / pivot / sub-pivot).

### Passada 1 — Criação (o contrato)

Construa o YAML do contrato (estrutura de referência: `metodologia/nucleo-2/formato/`):

1. **Slots + passada de autonomia** — tabela obrigatória: **todos os slots × 5 classes de fonte** — (a) busca direta, (b) cadastro e relacionados, (c) histórico de operações **e vocabulário observado** (instâncias existentes do dataset mostram o vocab real e defaults — data profiling; open-world assumption por default: o enum da doc não é exaustivo, as instâncias têm precedência sobre ele; campo legível em endpoint de leitura = vocab descobrível dinamicamente, com parser tolerante; se não é documentado que é legível → lacuna de descobribilidade, não "n/a"), (d) tabelas de domínio, (e) derivação. Cada célula: veredito ancorado ou "n/a" justificado. **Cobre slots de valor E de match** (variação de produto, cliente homônimo): histórico e cadastro podem sugerir o candidato. Histórico se puxa pela **blocking-key** do registro resolvido (documento/código), nunca por filtro parcial — filtro parcial busca na pessoa errada. A ação por slot segue a política de 4 bandas (Regras inegociáveis): aceitação silenciosa | confirmação implícita | confirmação explícita | pergunta aberta — esta última só com **prova de esgotamento**. Guidewords (HAZOP): *PART OF* — enumerei só parte das fontes? *OTHER THAN* — usei o humano onde dado existia?
2. **Passos classificados (Helland × OWASP AISVS):** cada chamada read-only | reversible | external-reversible | irreversible + retriable | compensatable | pivot. Risco é por **chamada-com-payload**, não por endpoint. Side effects se neutralizam por padrão (Tiny: `atualizar_cliente="N"`, sem marcadores) e se declaram na prévia.
3. **Schema enxuto:** ≤10–30 campos, ≤2 níveis, enums curtos (JSONSchemaBench: 369 campos → 0% de validade).
4. **FSM:** `coletando → resolvendo → aguardando_hitl → executando → verificado` + **`incerto`** (timeout após envio de escrita). Persistida a cada transição. Saída de `incerto`: **busca de conteúdo antes de reenviar** — nunca retry cego de escrita. **Guardas tipadas (v0.3.3):** condições de transição usam vocabulário nomeado — `humano_confirmou | humano_rejeitou | slots_completos | escrita_confirmada | timeout_sem_resposta | busca_encontrou | busca_vazia | busca_inconclusiva` — nunca prosa livre em `quando:` (o controlador do N3 faz branch pelo nome da guarda). `busca_inconclusiva` (emenda de bancada 2026-08-12): saída de `incerto` quando NÃO há busca de conteúdo modelada para o pivot — distinta de `busca_vazia` (houve busca, zero resultados); sem ela, duas transições com a mesma guarda saem de `incerto` e a FSM fica não-determinística. **Mesma guarda nunca sai duas vezes do mesmo estado** — se dois destinos se distinguem por contexto, o vocabulário precisa de uma guarda nova (registre a emenda), não de uma `nota` em prosa. **Idempotência emulada:** chave gerada pelo CLI em toda escrita, ou unicidade da própria API (Tiny: `numero_pedido_ecommerce` rejeita duplicata documentado). **Regra da chave (v0.3.3):** formato `WF-<16 hex>` (UUIDv4 truncado), gerada UMA vez por run, persistida, reutilizada em toda retentativa do mesmo run, nunca reutilizada entre runs (envelope.schema.json v0.2).
5. **ER:** 3 bandas (Fellegi-Sunter → MDM); ambiguidade (gap top1−top2) é eixo independente do score ("duas Fabianas"); payload de revisão 200–400 tokens com evidências e alternativos; 3 disposições de rejeição (rejeitar_todos | corrigir_slot | trocar_candidato); thresholds por Platt scaling `[bancada: piso ~30 rótulos]`. **Scorer default conservador (v0.3.3 — vigente enquanto a calibração não existe):** auto SÓ com match exato de blocking-key única (1 candidato, sem alternativo); todo o resto → revisão humana. Regra determinística, sem número mágico.
6. **JSON de saída** conforme `metodologia/nucleo-2/formato/envelope.schema.json` (**leitura obrigatória do schema, v0.3.3** — a v031 divergiu porque a bancada não o leu, D6):
   - **Sucesso:** dados + `warnings[]` (caveats estruturados com ref ao N1 — `codigo` no pattern `dominio.MOTIVO` + `detalhe`, nunca `msg` solta) + `next_steps[]` (do grafo; `caveat` obrigatório se exige HITL; **`papel: invocavel` só quando o alvo tem contrato próprio — sem contrato, declarar `papel: descritivo`**, v0.3.3).
   - **Erro em 2 canais (MCP):** protocolo (nada aconteceu; retry cego seguro) | negócio (payload: `codigo` namespaced `dominio.MOTIVO` estável e só-aditivo — Stripe/AIP-193 — + `kind` da x-kind-table + `retryable` + `campo` + `esperado` + `recebido` + `sugestao` + `retentar_com.aplicabilidade: machine_applicable | needs_confirmation` — rustc).
   - **`dry_run` (v0.3.3):** outcome próprio no schema v0.2 — execução até a fronteira exata do pivot, nenhuma escrita, mesmo `plano` da prévia.
   - **Retries:** o modelo retenta 2–3× com correção → HITL (Anthropic). Quem decide retry é o CLI por tabela (x-kind-table do schema), nunca o modelo.
   - **Outcomes de busca são 3, não 2:** `ok | vazio-significativo | erro` (Tiny: zero resultados = cod 20). Envelope com erro por registro sob status global OK exige parser de 2 camadas; código polissêmico (cod 30) mapeia por (endpoint, código, padrão de mensagem).
7. **Confirmação única antes do pivot** (terraform plan→apply; CloudFormation change sets): prévia de ~200–400 tokens consolidando tudo — o que será escrito, evidências dos matches, side effects neutralizados, lacunas assumidas, sub-pivots. **Fingerprint (v0.3.3):** a prévia carrega `plano_hash` (SHA-256 do plano serializado canonicamente) — a aprovação só vale para o hash emitido; contexto mudou → prévia expira (plan stale é recusado).

### Passada 2 — Auditoria mecânica de completude (sem criatividade)

Checklist mecânico, célula por célula — **artefato:** checklist preenchido.

- **Gate de parse:** o contrato parseia sem erro — rode o parser (`python -c "import yaml; yaml.safe_load(open(...))"` ou equivalente) e cole a saída no checklist. Arquivo que não abre = não concluído (a v0.3 saiu com scalar não citado e ninguém pegou).
- **Gate de envelope (v0.3.3):** todo envelope de exemplo do contrato valida contra `metodologia/nucleo-2/formato/envelope.schema.json` — rode o validador (check-jsonschema/ajv) e cole a saída no checklist. Envelope fora do schema = não concluído (causa-raiz D6).
- **Guardas tipadas (v0.3.3):** toda transição da FSM usa guarda do vocabulário nomeado — prosa em `quando:` = não concluído.
- Tabela de autonomia completa? (célula vazia ou sem motivo = não concluído — inclusive slots de match)
- **Completude de warnings — varredura pela lista-mestra, nunca de memória:** enumere `LACUNAS.md` + as seções `Lacunas` de cada modelo, **linha por linha**; para cada: vira `warnings[]` | absorvida (justificativa) | não-operativa (justificativa). A tabela de completude tem o **mesmo número de linhas da lista-mestra** — varredura de memória reprova (3 de ~37 escaparam na v0.3).
- Toda afirmação com âncora localizável? Side effects declarados? `next_steps[]` com caveat onde exige HITL?

### Passada 3 — Estresse adversarial próprio

Pré-mortem (Klein, HBR 2007): "este workflow falhou em produção — por quê?" — os 3 motivos mais prováveis e o que os cobre. Tente quebrar contra os modelos: erro documentado não mapeado? código polissêmico? ramo sem saída operacional? **Artefato:** achados ancorados.

### Passada 4 — Coerência

Resolva cada achado da passada 3 e re-leia o contrato inteiro uma vez: a correção não quebrou outra parte? **Loop 2→4 até zero achados novos com âncora** num ciclo inteiro — esse é o critério de convergência.

### Gate externo

**Verificação adversarial: quem dispara é o orquestrador, nunca você.** Registre no contrato "verificação adversarial: pendente externa". Um segundo agente, sem seu raciocínio, confere a tabela célula a célula e ataca cada "esgotado".

## Erros comuns

- **Perguntar o inferível** ou pergunta sem prova de esgotamento — "não achei" sem a tabela é falha de método.
- **Autonomia só em slots de valor** — match/variação fora da passada foi o gap recorrente das v0.2.
- **Lacuna operativa que não vira warning** — o mecanismo existe; a completude é a regra.
- **Histórico por filtro parcial** — busca na pessoa errada; usa a blocking-key do registro.
- **Retry cego de escrita após timeout** — passa por `incerto` + busca de conteúdo.
- **Erro em prosa** — o modelo pequeno não extrai correção de texto; estrutura ou HITL.
- **Gate humano em passo reversível** — banaliza a confirmação; gate é só no pivot.
- **Side effect silencioso no pivot** — neutralizar por padrão e declarar na prévia.
- **Schema profundo/verboso** — >2 níveis, >30 campos, enum longo: o 0.8B quebra na gramática.
- **Estado no contexto** — histórico inteiro por turno derruba 7–91% (LongFuncEval).
- **Declarar pronto sem os artefatos das passadas** — "terminei" sem evidência (postmortem 0002).
- **Emitir envelope sem validar contra o schema** — a v031 divergiu do `envelope.schema.json` porque a bancada não o leu (D6); o gate de envelope existe por isso.
- **Guarda de transição em prosa** — o controlador não faz branch em texto livre; usa o vocabulário nomeado.
- **Editar o render à mão** — edita-se o YAML, re-renderiza.

## Saída

`contrato-<tarefa>.vX.yaml` (fonte única) + envelope conforme `envelope.schema.json` + checklist da passada 2 + achados da passada 3 + "verificação adversarial: pendente externa". **Gerados, nunca escritos à mão:** render Markdown, export Arazzo 1.1 + `x-n2-*`, introspecção (`schema` offline + SKILL.md da tarefa — gws `generate-skills`; llms.txt não gerar, 97% zero requests). **Log de trajetória JSONL ligado desde o primeiro run** ("logar rico, render tarde" — APIGen): turnos user/assistant/tool, flag `train`, `outcome` verificável via read-after-write; PII local, dataset derivado anonimizado.
