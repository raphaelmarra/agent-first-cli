# Matriz consolidada de insumos — CLI agent-first de excelência (pré-N3)

- **Data:** 2026-08-12 · **Frente:** síntese das pesquisas A–E do estudo do Núcleo 3.
- **Fontes:** `pesquisa-A-clis-referencia.md` (mercado, I1–I21), `pesquisa-B-benchmarks-tool-use.md` (benchmarks), `pesquisa-C-codegen-vs-runtime.md` (arquitetura, §6.2), `pesquisa-D-runtime-executor.md` (runtime, insumos por peça + L-D-1..5), `pesquisa-E-gap-preliminar-n1-n2.md` (simulação interna, G-E-1..12).
- **Método da síntese:** deduplicação das 5 listas de insumos; cada status `entregue`/`parcial`/`ausente` foi **verificado pontualmente nos artefatos reais** pelo sintetizador (não herdado cegamente das frentes): `tests/tiny/` (ODG N1), `tests/bench/2026-08-11-n2-v031-estresse/candidato-v031/contrato-criar-pedido.v031.yaml` (contrato N2; citado como `contrato:N`), `tests/bench/2026-08-11-n2-escala-3-cadastros/`, `metodologia/nucleo-2/formato/envelope.schema.json`.
- **"Quem entrega":** N1 = modelo da API (ODG); N2 = contrato da tarefa / formato; runtime-N3 = o executor/runner (escopo do Núcleo 3); bancada = infraestrutura de avaliação τ-bench.

---

## 1. Lista unificada de insumos (deduplicada)

### 1.1 Insumos do N1 (modelo da API / ODG)

| ID | Insumo | Fontes | Status | Evidência verificada |
|---|---|---|---|---|
| INS-1 | Catálogo de operações: id, método HTTP, URL completa, domínio | A (I1), C §6.2, D (transp.1), E | **entregue** | `tests/tiny/GRAFO.md:11-26` (tabela de 16 nós); nó por modelo, ex. `tests/tiny/modelos/incluir-pedido.md:9-20` (`method: POST`, `path: https://api.tiny.com.br/api2/pedido.incluir.php`) |
| INS-2 | Classificação de risco por operação | A (I1), B, D | **parcial** | ODG tem `risk: read\|write` binário (`GRAFO.md:11-26`; `incluir-pedido.md` Metadados `risk: write`; `pesquisar-contatos.md:50` `risk: read`). A granulação `low\|medium\|high\|destructive` pedida por A (I1) **não existe no N1**; a classificação fina vive no contrato N2 (`helland: retriable\|pivot\|pivot_proprio` + gates). **Divergência registrada:** A atribui as 4 bandas ao N1; o projeto as materializou no N2. Decisão pendente: N1 adota 4 bandas ou N3 deriva de `helland`. |
| INS-3 | Constraints IDL por campo (tipo, tamanho, vocab, required, formato) | A (I2), B, C §6.2, D (transp.4), E | **entregue** | `incluir-pedido.md:38-116` (tabelas por seção; `string(30)`, data `dd/mm/aaaa`, decimal com `.`); constraints `Requires`/`relational` (`incluir-pedido.md:172-180`; `pesquisar-contatos.md:62-65` Requires `pesquisa`) |
| INS-4 | Catálogo de erros por endpoint (código + condição + ação + evidência) | A (I3), B, C §6.2, D (FSM/transp.), E | **entregue** | `incluir-pedido.md:147-167` (cod 2, 30 ×3 condições com `action` e `evidence`); `pesquisar-contatos.md:53-61` (cod 2, 20). Ressalva: cobertura da API é parcial por lacuna da própria doc — L-GLOBAL-1 (`tests/tiny/LACUNAS.md:8`), registrada, não inventada |
| INS-5 | Idempotência nativa da API (suporte a key; unicidade/conflito na criação) | A (I4, I7), D §2 | **parcial** (suficiente para emulação) | Tiny não aceita idempotency-key; duplicata de `numero_pedido_ecommerce` rejeitada cod 30 documentada (`incluir-pedido.md:164-167`); idempotência formal é lacuna registrada L-INC-5 (`LACUNAS.md:19`). O insumo "a API não ajuda + conflito documentado" está entregue; a estratégia de emulação é INS-21 (N2) |
| INS-6 | Arestas `consumes`/`produces`/`writes` com confidence e proveniência | A (I5), B, C §6.2, D (FSM), E | **entregue** | Nós com `produces`/`consumes` (`incluir-pedido.md:18-19`); `GRAFO.md` (consolidação das arestas; regra de confidence→lacuna no cabeçalho) |
| INS-7 | Paginação por endpoint (parâmetros, tamanho de página) | A (I6), E | **entregue** | `pesquisar-contatos.md:32,40` (`pagina`, "padrão: 1, 100 registros por página"); `pesquisar-pedidos.md:39,46` |
| INS-8 | Autenticação: mecanismo e como o token entra na chamada | A (I8), E | **entregue** | "token estático como parâmetro form-encoded em toda chamada" — documented (`incluir-pedido.md:146`; `pesquisar-contatos.md:52`). De onde o **CLI** lê a credencial é runtime (INS-32), não N1 |
| INS-9 | Rate limits / headers de throttling | D (transp.5) | **ausente** (lacuna da API, registrada) | L-GLOBAL-3 (`LACUNAS.md:10`): "rate limits... não documentados". Fallback definido pela frente D: tabela default do runtime + `Retry-After` dinâmico |
| INS-10 | Exemplo serializado de request nos modelos de escrita | E (G-E-9) | **parcial** | `incluir-contato.md:25` tem a forma explícita `{"contatos":[{"contato":{...}}]}`; `incluir-pedido.md` dá só notação de path (`itens[].item.*`, linha 68) e o summary "form-encoded" (linha 17) — exemplo concreto existe apenas nas fontes congeladas, fora do kit |
| INS-11 | Catálogo de lacunas referenciável por ID | C §6.2, D, E | **entregue** | `tests/tiny/LACUNAS.md` (globais + por endpoint, prefixos L-*); contrato referencia por ID (ex.: `contrato:386-407`) |

**Observação de formato (divergência menor):** C §6.2 assume `odg.yaml` como insumo do runner, mas o piloto Tiny existe como **Markdown por modelo + GRAFO.md** (a regra "YAML fonte única, Markdown é render" do ADR 0004 foi institucionalizada depois; não há `odg.yaml` em `tests/tiny/`). O N3 precisa definir se consome o YAML do pipeline atual ou se o Tiny será re-renderizado/migrado. Registrar como pendência de formato, não de conteúdo.

### 1.2 Insumos do N2 (contrato da tarefa / formato)

| ID | Insumo | Fontes | Status | Evidência verificada |
|---|---|---|---|---|
| INS-12 | Comando de negócio consolidado: escopo tipado (pivot, sub-pivots, fecho de leituras) + slots × 5 fontes com vereditos | A (I9), C §6.2, E | **entregue** | `contrato:24-57` (escopo), `contrato:67-188` (17 slots com veredito) |
| INS-13 | Entity resolution: estratégia, blocking-keys, evidências por entidade, bandas (auto/revisão/rejeita com gap como eixo independente), disposições, payload de revisão | A (I10), C §6.2, D (13), E | **entregue** | `contrato:305-319`; blocking-keys nos modelos N1 (`pesquisar-contatos.md:28-29`, `pesquisar-produtos.md:28-31`); disposições também no schema (`envelope.schema.json:216-222`) |
| INS-14 | Scorer de ER + thresholds (t_alto, t_baixo, g) | C §6.3(c), E (G-E-3) | **ausente** | `contrato:311`: "Platt scaling [bancada: piso ~30 rótulos] — t_alto/t_baixo/g **calibrados fora deste contrato**". Não existe scorer, rótulos nem thresholds em nenhum artefato. As bandas de `contrato:307-310` não executam sem eles |
| INS-15 | FSM como dados: estados, transições, regra de persistência, estado `incerto` com saída obrigatória por busca de conteúdo | A (I11), C §6.2, D (6,7), E | **entregue** | `contrato:286-300` (6 estados, 6 transições, `persistencia: a cada transição`, saída do `incerto` em `contrato:295`); classificação por passo `helland`/`gate` (`contrato:259-378`) |
| INS-16 | Guardas/condições de transição executáveis | C §6.2, D (L-D-1) | **ausente** (formato) | `contrato:290-296`: `quando:` é prosa ("humano confirma a prévia única"...). Sem linguagem de guarda, o controlador depende de convenção de nomes — decisão a cobrar do formato N2 ou do N3 |
| INS-17 | Mapa de erros de negócio: 2 canais, match polissêmico (endpoint × código × padrão de mensagem), `retentar_com` com aplicabilidade, parser de 2 camadas, fallback para erro desconhecido | A (I3/I11), C §6.2, D (11), E | **entregue** | `contrato:333-363` (11 regras ancoradas, cod 30 polissêmico em `contrato:340-344`, `tiny.DESCONHECIDO`→HITL em `contrato:351`, parser 2 camadas `contrato:359-362`); normativo em `envelope.schema.json:70-144` |
| INS-18 | Política HITL por risco: gates nomeados com posição/cobertura, gate único antes do pivot, proibição de gates em leitura | A (I12), B, C §6.2, D (9), E | **entregue** | `contrato:245`, `contrato:368-381` (`gates_em_passos_reversiveis: PROIBIDOS`, linha 381); 4 bandas de confirmação validadas na bancada v0.3.2 |
| INS-19 | Prévia única (confirmação): conteúdo obrigatório, budget 200–400 tokens, comandos de disposição, regra de expiração | A (I14), C §6.2, D (5/9), E | **entregue** | `contrato:368-381` + normativo `envelope.schema.json:146-225` (`plano.pivots`, `matches`, `inferidos` com proveniência, `side_effects_neutralizados`, `chave_idempotencia`, `comandos` enum linha 221, `expira_em` linha 224) |
| INS-20 | Mecanismo de expiração da prévia (fingerprint/hash do plano) | D §3/§4, E (G-E-5) | **ausente** | Regra existe ("prévia STALE é recusada", `contrato:380`; `contrato:292`), mas nenhum artefato define o mecanismo (hash de quê, comparado com quê). D §3.1 explicita: "a aprovação precisa estar ligada ao hash do plano" |
| INS-21 | Idempotência emulada: campo-chave de negócio + regra de reenvio com a MESMA chave | A (I13), C §6.2, D (10), E | **parcial** | Mecanismo entregue (`contrato:297-300`: chave `numero_pedido_ecommerce` + unicidade da API, âncora `incluir-pedido.md:errors`); **formato/geração da chave ausente** — único dado é o exemplo `WF-7f3a2c` (`envelope.schema.json:213`), sem regra de geração/tamanho/unicidade (G-E-10) |
| INS-22 | Política de retry: decisor (CLI por tabela, nunca o modelo), budget, backoff | B, D (11,17), E (G-E-7, G-E-10) | **parcial** | Regra entregue (`contrato:352-353`), mas budget é a faixa "**2–3** retentativas" e **não existe tabela de backoff/timeouts em nenhum artefato** (L-D-5; W-RATE-LIMIT admite "não ancorado", `contrato:388`) |
| INS-23 | Envelope de saída normativo (schema JSON dos outcomes) | A (I15), C §6.2, D (14), E (G-E-6) | **parcial** | `envelope.schema.json` existe e é normativo (4 outcomes, `oneOf` linhas 6-11), **mas**: (a) o contrato v031 declarou não tê-lo lido (D6, `contrato:418`) e diverge — outcomes `sucesso`/`erro` (`contrato:326,333`) vs `ok`/`erro` (`envelope.schema.json:20,76`); warnings `W-*` com campo `msg` (`contrato:386-407`) vs pattern `dominio.MOTIVO` + `detalhe` obrigatório (`envelope.schema.json:31-47`); payload de erro do contrato (`contrato:337`) omite `kind`, `message`, `retryable` exigidos pelo schema (`envelope.schema.json:73,82-100`); (b) sem outcome para dry-run (L-D-2 — o `oneOf` tem só 4 outcomes); (c) destino stdout do sucesso/previa é implícito, só o protocolo declara canal (`envelope.schema.json:124`) |
| INS-24 | Tabela `kind` → `exit_code`/`retryable` | A (I17), E (G-E-8) | **ausente** | `envelope.schema.json:84` declara kinds "com exit_code/retryable declarados (pesquisa D §2)" mas a tabela não está no schema nem no contrato — a referência aponta para fora do kit |
| INS-25 | `next_steps` invocáveis derivados do grafo | A (I5/I9), E (G-E-12) | **parcial** | Forma entregue (`contrato:329-332`; `envelope.schema.json:50-66` com `exige_hitl`+`caveat`), mas os alvos de escrita ("lançar estoque", "lançar contas") **não têm contrato N2 próprio** — "invocável" é nominal, não executável |
| INS-26 | Saídas geradas: export Arazzo (`x-n2-*`), comando de introspecção (`schema`), spec do log de trajetória | C §6.2, D (14), E | **parcial** | Mapeamento Arazzo declarado no contrato canônico v0.1 (linhas 695-706, citado por D §6) e regra de trajetória em `contrato:427-428` (jsonl ligado, flag train, PII); **formato das linhas, path e retenção do jsonl: ausentes** (G-E-10); export Arazzo é gerador a implementar (INS-37/INS-39) |
| INS-27 | Lacunas e decisões do contrato como dados (warnings `W-*` ↔ `L-*`, decisões `D-*`) | C §6.2, D (15), E | **entregue** | `contrato:386-407` (21 warnings ancorados em lacunas N1), `contrato:410-422` (D1–D10 marcadas) |

### 1.3 Insumos de runtime / N3 (ninguém entrega hoje — é escopo do Núcleo 3)

| ID | Insumo | Fontes | Status | Evidência verificada |
|---|---|---|---|---|
| INS-28 | Superfície do CLI: comandos, flags, formato de entrada, mapeamento flag → slot | A (I9), E (G-E-1) | **ausente** | Nenhum artefato define interface de comando; N3 é placeholder ("só direção", `metodologia/nucleo-3/construir-testar.md:3`) |
| INS-29 | Protocolo de sessão/continuação multi-turno: id de run, flag de retomada, como a disposição HITL volta ao CLI | D §3/§4, E (G-E-2) | **ausente** | `contrato:288` exige estado persistido por transição, mas id de sessão/retomada/transporte da resposta humana não existem em lugar nenhum |
| INS-30 | Persistência: journal de runs (formato, local, lock, GC, versionamento de contrato no journal) | C §6.2, D (20, L-D-3), E (G-E-4) | **ausente** | Nenhuma fonte normativa local define localização/formato; D registra como decisão de design N3 (L-D-3) |
| INS-31 | Transporte HTTP: classificação de resposta (429/5xx/4xx), backoff exponencial com jitter, `Retry-After` (segundos e HTTP-date), timeouts configuráveis | C §6.2, D §2, E (G-E-7) | **ausente** (engenharia pesquisada, números por calibrar) | Política detalhada em D §2.1 (fontes AWS/MDN/Stripe/IETF); números concretos (base/cap/tentativas) vêm de fonte secundária de vendor — L-D-5 manda calibrar em bancada |
| INS-32 | Config e credenciais: leitura via env/arquivo/stdin (nunca flag), redaction de segredos, base URL, defaults | A (I21), C §6.2, D (16), E (G-E-11) | **ausente** | Nenhum artefato trata de configuração do CLI (verificado na simulação E, Passo 1) |
| INS-33 | Canal HITL executável: emissão da prévia, freeze/retomada assíncrona, recebimento da disposição, política de bypass do `--yes` por banda de risco | C §6.2, D (21, L-D-4), E (G-E-2) | **ausente** | L-D-4: o que `--yes` pode pular por banda (ex.: `pivot_proprio` com `idempotencia: desconhecida_critica`) não está normatizado em contrato nem envelope |
| INS-34 | Detecção de ambiente (TTY/CI/agente) + modo não-interativo de primeira classe (`--non-interactive`/`--agent`, erro `TTY_REQUIRED`-like) | A (I18), C §6.2 | **ausente** | Critério de mercado consolidado (A §9.5, §10.1-6); nada local |
| INS-35 | Catálogo de códigos de erro do próprio CLI + convenção de exit codes + meta-testes de conformidade (`--json` coverage etc.) | A (I16, I17) | **ausente** | Kinds do envelope existem (`envelope.schema.json:85,135`); códigos do CLI, exit codes honrados e meta-testes (padrão RAVI/pscale, A §8-9) não |
| INS-36 | Descobribilidade executável e ecossistema: `--help` rico (teste do agente cego), introspecção machine-readable, completions, AGENTS.md/skill gerados junto com o CLI | A (I19, I20), C §6.2 | **ausente** | Critérios A §10.1-8/11; o contrato prevê `introspeccao_gerada` (D §6) mas o gerador não existe |
| INS-37 | Linter de contrato N2 com checagem cruzada contra o ODG (gates existem, endpoints existem, `codigo_n2` no pattern, transições com estados declarados) | C §6.2, D §6 | **ausente** | Existe lint do **ODG** (`pipeline/lint.py:1-25`); o equivalente para contratos N2 não existe |
| INS-38 | Mock/simulador de API dirigido pelo ODG (bancada sem credencial real) | C §6.2, B | **ausente** | Pendência conhecida da validação dinâmica Tiny (`memory-bank/activeContext.md:31`, citado por C §6.2) |
| INS-39 | Engine: controlador FSM, avaliador de guardas/expressões, executor de `retentar_com`, ledger de idempotência, emissor de envelope validado contra o schema | C §6.2, D §1/§2, E | **ausente** | "o formato do estado existe, a engine não" (D §0, sobre `contrato:422` do v0.1); peças enumeradas em `memory-bank/activeContext.md:28` |

### 1.4 Insumos da bancada (avaliação τ-bench — frente B)

| ID | Insumo | Fontes | Status | Evidência |
|---|---|---|---|---|
| INS-40 | Sandbox com estado inicial reproduzível/resetável + estado-objetivo anotado + funções de asserção por cenário (modelo OSWorld/τ²-bench) | B | **ausente** | Direção registrada (`construir-testar.md:9-13`); infraestrutura não existe |
| INS-41 | Simulador de usuário/HITL instruído (personas fácil/difícil) + modo "confirmação scriptada" (ablação No-User) | B | **ausente** | τ²-bench Figura 7 (persona ausente degrada resultado); nada local |
| INS-42 | Registro completo de trajetória (tool calls + mensagens + writes) + juiz LLM para NL assertions + taxonomia de falha (`used_wrong_tool`...) + orçamento pass^k (k≥4) com custo/latência | B | **parcial** | `wire.jsonl` é disciplina do projeto (`memory-bank/activeContext.md:18`) e o contrato especifica o jsonl de trajetória (`contrato:427-428`); juiz, taxonomia e orçamento não existem |

---

## 2. Verificação dos gaps estruturais G-E-1..12 (conferidos nos artefatos)

| Gap | Veredito da verificação |
|---|---|
| G-E-1 (superfície do CLI) | **Confirmado.** Nenhum artefato em `metodologia/nucleo-2/formato/`, `tests/tiny/` ou `construir-testar.md` define comandos/flags. |
| G-E-2 (protocolo de sessão) | **Confirmado.** `contrato:288` exige persistência por transição; nada define id de run nem retorno da disposição HITL. |
| G-E-3 (scorer/thresholds ER) | **Confirmado.** `contrato:311` delega "fora deste contrato"; o fora não existe. |
| G-E-4 (persistência não especificada) | **Confirmado.** Idem L-D-3 da frente D (convergência entre frentes). |
| G-E-5 (expiração de prévia sem mecanismo) | **Confirmado.** Regra em `contrato:380`/`envelope.schema.json:224` (`expira_em` é string descritiva); mecanismo ausente. |
| G-E-6 (divergência contrato v031 ↔ envelope.schema.json) | **Confirmado nos 3 pontos:** (i) `sucesso` vs `ok` (`contrato:326` vs schema:20); (ii) `W-*`+`msg` (`contrato:386-407`) vs pattern+`detalhe` (schema:31-47); (iii) payload de erro sem `kind`/`message`/`retryable` (`contrato:337` vs schema:73,82-100). Causa raiz verificada: D6 (`contrato:418`) — a bancada não leu o schema. |
| G-E-7 (transporte sem números) | **Confirmado.** `LACUNAS.md:10` (L-GLOBAL-3) + `contrato:388` ("não ancorado"); nenhum número em nenhum artefato. |
| G-E-8 (tabela kind→exit_code) | **Confirmado.** `envelope.schema.json:84` referencia "pesquisa D §2" sem trazer a tabela. |
| G-E-9 (exemplo serializado de escrita) | **Confirmado como parcial.** `incluir-contato.md:25` tem; `incluir-pedido.md` não (só path-notation, linha 68). |
| G-E-10 (regras finas: paginação na ER, critério de estoque, limite de retries, geração de chave, stdout, formato do jsonl) | **Confirmado.** Retry "2–3" em `contrato:353`; stdout implícito (schema:124 só declara stderr do protocolo); chave só com exemplo (schema:213). |
| G-E-11 (config do CLI) | **Confirmado.** Nada sobre credencial/base URL em nenhum artefato do kit. |
| G-E-12 (next_steps sem alvo) | **Confirmado.** `contrato:330-331` aponta para tarefas sem contrato N2 próprio. |

**Convergências entre frentes (registradas):** L-D-3 ↔ G-E-4 (persistência); L-D-5 ↔ G-E-7 (números de transporte); L-D-1 ↔ INS-16 (guardas em prosa); C §6.3(a-d) antecipou G-E-6/G-E-3/G-E-11 como suspeitas — a simulação E as confirmou.

**Divergências entre frentes (registradas):**
- **Onde mora a classificação de risco fina:** A (I1) pede `low|medium|high|destructive` no N1; o N1 tem `read|write` e a granulação fina está no N2 (`helland`+gates). A matriz adota: risco binário = N1 (entregue), bandas finas = N2 (entregue), e a harmonização da nomenclatura fica como pendência (INS-2).
- **Envelope é insumo de quem:** A (I15-I17) lista envelope/códigos/exit codes como "runtime"; o projeto já instituiu o envelope como **formato normativo do N2** (`envelope.schema.json`). A matriz adota: schema = N2-formato (INS-23/24), emissor/executor = runtime (INS-39). Não é contradição, é divisão formato × engine — mas a frente A precisa ser lida com essa correção.
- **Forma do ODG:** C assume `odg.yaml`; o piloto Tiny é Markdown+GRAFO.md (ver §1.1, observação de formato).

---

## 3. Veredito — pergunta-mãe

> **"O N2 (com o N1) entrega TUDO que é necessário para o desenvolvimento de uma CLI agent-first de excelência?"**

**Não — mas a divisão do que falta é precisa e favorável.** A síntese da frente E se sustentou em toda a verificação: **a camada de decisão de negócio está essencialmente completa; o que falta é a camada de máquina (que é escopo do N3) mais um punhado de buracos fecháveis no N1 e no N2.**

### 3.1 O que já está coberto (verificado, não alegado)

- Modelo da API operacional: operações, constraints por campo, erros com ação ancorada, arestas, paginação, auth, lacunas catalogadas (INS-1, 3, 4, 6, 7, 8, 11).
- Workflow executável-em-potencial: escopo e slots, ER (menos scorer), FSM com `incerto` e recuperação, mapa de erros polissêmico 2-canais com `retentar_com`, HITL com gate único e prévia normativa, idempotência emulada (mecanismo), lacunas/decisões como dados (INS-12, 13, 15, 17, 18, 19, 21-parcial, 27).
- A evidência τ²-bench (frente B §2) de que "política em formato workflow" melhora desempenho do agente joga a favor desse desenho.

### 3.2 O que falta no N1 (pequeno, fechável)

1. **INS-10** — transcrever 1 exemplo serializado de request nos modelos de escrita (padrão já existe em `incluir-contato.md:25`).
2. **INS-2** — harmonizar a nomenclatura de risco (read|write no ODG × 4 bandas no mercado/contrato).
3. **Forma do artefato** — decidir `odg.yaml` vs Markdown do piloto Tiny como entrada do runner.
4. **INS-9 (rate limits)** — não é fechável pelo N1: é lacuna da API, já registrada (L-GLOBAL-3); o fallback é do runtime. **Não conta como dívida do N1.**

### 3.3 O que falta no N2 (médio, fechável numa vNext do formato)

1. **INS-23/G-E-6** — reconciliar contrato v031 ↔ `envelope.schema.json` (desfazer D6: regerar o contrato lendo o schema).
2. **INS-24/G-E-8** — incorporar a tabela `kind → exit_code/retryable` ao schema ou ao contrato.
3. **INS-14/G-E-3** — scorer de ER + thresholds, ou defaults conservadores declarados (ex.: match só por blocking-key exata, resto → revisão — degradando para `contrato:309-310`).
4. **INS-16/L-D-1** — tipar as condições da FSM (guardas nomeadas/executáveis).
5. **INS-20/G-E-5** — definir o fingerprint da prévia (apoio ao mecanismo do N3).
6. **INS-21/G-E-10 (parcial)** — regra de geração da chave de idempotência.
7. **INS-23/L-D-2** — outcome dry-run no envelope.
8. **INS-25/G-E-12** — contratos das tarefas adjacentes (lançar estoque/contas) ou downgrade declarado dos next_steps para "descritivo".

### 3.4 O que é intrinsecamente N3/runtime e bancada (não é gap — é escopo, e está 0% especificado)

- **Runtime (INS-28..39):** superfície do CLI, protocolo de sessão, persistência/journal, transporte numerado, config/credenciais, canal HITL, agent-mode, códigos/exit codes do CLI, help/introspecção/ecossistema, linter de contrato, mock de API, engine (FSM+guardas+retentar_com+ledger+emissor). A frente D já entregou a engenharia de referência de cada peça (retry com jitter, `Retry-After`, durable execution, HITL assíncrono); a frente C já decidiu a arquitetura (interpretação em runtime, contratos como dados, Arazzo só como export).
- **Bancada (INS-40..42):** sandbox resetável, estado-objetivo + asserções, simulador de usuário com personas, juiz LLM, orçamento pass^k. A direção τ-bench está registrada (`construir-testar.md:9-13`); a infraestrutura não existe.

**Frase-síntese:** N1+N2 respondem "o que o CLI deve fazer" com completude verificada; não respondem "como o CLI existe" (superfície, sessão, persistência, transporte) — e essa segunda metade é, por desenho do projeto (ADR 0006), o N3. Os únicos buracos que NÃO são escopo do N3 são os 3 do N1 e os 8 do N2 listados acima.

---

## 4. O que precisa acontecer antes/durante a especificação do N3 (ordenado por bloqueio)

1. **Reconciliar `envelope.schema.json` ↔ contrato v031 (G-E-6) e incorporar a tabela `kind→exit_code` (G-E-8) e o outcome dry-run (L-D-2).** Bloqueia tudo que emite ou valida envelope (INS-23/24). Dono: N2-formato. É o único item que corrompe artefato já existente se adiado — cada contrato novo gerado sem ler o schema repete o erro do D6.
2. **Especificar a superfície do CLI e o protocolo de sessão (G-E-1, G-E-2):** comandos/flags, mapeamento slot→flag, id de run, `--resume`, retorno da disposição HITL. Dono: N3. Sem isso não há o que implementar — a FSM do contrato pressupõe um executor orientado a turns que ninguém descreveu.
3. **Definir persistência/journal + fingerprint de prévia + geração da chave de idempotência (G-E-4, G-E-5, INS-21).** Dono: N3 com apoio do N2 (fingerprint e chave são formato). Sem isso, idempotência e resume — os dois mecanismos que sustentam pass^k sob falha — não existem de fato.
4. **Fechar o scorer de ER ou declarar o default conservador (G-E-3).** Dono: N2 vNext ou decisão de design N3 registrada como D-*. Bloqueia as bandas de ER; o default seguro já está descrito (matching só por blocking-key exata, resto → revisão humana).
5. **Numerar a política de transporte (G-E-7, L-D-5):** tabela de backoff/timeout declarada como decisão N3, a calibrar na bancada com o mock (INS-38). Dono: N3. Sem números, o comportamento sob 429/5xx/timeout é indefinido — e é dele que depende o estado `incerto`.
6. **Decisões finas a registrar como D-* do N3 (G-E-10, L-D-4):** varredura de páginas na ER, critério exato da pré-checagem de estoque, limite exato de retries, destino stdout declarado, formato do jsonl de trajetória, política de bypass do `--yes` por banda. Dono: N3. Não bloqueiam o início; bloqueiam a excelência.
7. **Em paralelo, sem bloquear:** N1 — exemplo serializado nos modelos de escrita (G-E-9) e decisão `odg.yaml` vs Markdown; N2 — contratos das tarefas adjacentes ou downgrade dos next_steps (G-E-12); bancada — levantar sandbox/assertions/simulador (INS-40..42) junto com a primeira implementação, porque o critério de aceite (`cenario.md` commitado antes de rodar) depende deles.

---

## Fontes locais verificadas nesta síntese

- `metodologia/nucleo-2/formato/envelope.schema.json` (lido integralmente: outcomes 6-11, 20, 76; pattern de códigos 31-47; kind 82-86, 133-137; retentar_com 101-117; erro_protocolo 122-144; previa 146-225; chave exemplo 213)
- `tests/bench/2026-08-11-n2-v031-estresse/candidato-v031/contrato-criar-pedido.v031.yaml` (escopo, slots, FSM 286-300, ER 305-319, saída 325-363, warnings 386-407, decisões D1-D10 410-422, trajetória 427-428)
- `tests/bench/2026-08-11-n2-escala-3-cadastros/resultados.md:11` (contrato v031 como referência; contratos de cliente/produto próprios em `contratos/`)
- `tests/tiny/GRAFO.md:11-26`, `tests/tiny/LACUNAS.md:8-19`, `tests/tiny/modelos/incluir-pedido.md` (nó 9-20, auth 146, errors 147-167), `incluir-contato.md:25`, `pesquisar-contatos.md:27-40,50-65`
- `metodologia/nucleo-3/construir-testar.md:3,9-13` (placeholder + direção τ-bench)

---

## 5. Atualização pós-bancadas (2026-08-12)

Os itens do N1 (§3.2) e do N2 (§3.3) foram fechados e validados em bancada (`tests/bench/2026-08-12-n1-v034-exemplo-escrita/` MELHOROU; `tests/bench/2026-08-12-n2-v033-envelope-er/` MELHOROU com desvio de critério registrado):

- **INS-2** → entregue: divisão de risco normatizada (ADR 0007 + nota na spec N1 v3.4).
- **INS-10** → entregue: exemplo serializado obrigatório em escrita (spec v3.4; validado no blind — Q1 0,5→1,0).
- **Forma do ODG (odg.yaml vs Markdown)** → decisão registrada: Tiny fica como evidência datada; o runner do N3 consumirá `odg.yaml` do pipeline. Sem migração retroativa.
- **INS-23** → entregue: `envelope.schema.json` v0.2 (dry_run, plano extraído); contrato v033 valida com 0 violações — D6 morta.
- **INS-24** → entregue: `x-kind-table` normativa na raiz do schema v0.2.
- **INS-14** → entregue (default conservador): auto só com blocking-key exata única; calibração Platt segue lacuna de bancada futura.
- **INS-16** → entregue: guardas tipadas + emenda `busca_inconclusiva` + regra anti-colisão (mesma guarda nunca sai 2× do mesmo estado).
- **INS-20** → entregue: `plano_hash` obrigatório no `$defs/plano` (mecanismo de expiração da prévia).
- **INS-21** → entregue: regra da chave `WF-<16 hex>`, uma por run, persistida, reuso só em retentativas do mesmo run. **Ressalva da bancada:** a regra cobre o pivot; estender a sub-pivots é candidata à vNext (item 3 do blind).
- **INS-25** → parcial→mecanismo entregue: `next_steps[].papel` invocavel|descritivo no schema; contratos das tarefas adjacentes seguem pendentes (downgrade declarado cobre o gap).

Os insumos de runtime/N3 (INS-28..39) e bancada (INS-40..42) seguem **ausentes** — são o objeto da spec do N3, próximo passo.
