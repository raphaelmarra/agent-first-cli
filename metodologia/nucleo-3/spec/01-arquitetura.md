# Spec N3 v0 — Bloco 01: Arquitetura (TAG ARQ)

> **Status: v0-rascunho (2026-08-12).** Obedece às decisões globais de `00-indice.md`. Escopo: arquitetura de componentes do CLI e fluxo de dados entre eles; o princípio "contratos como dados, interpretação em runtime" (modelo botocore, pesquisa C); política de compatibilidade do envelope; limites de responsabilidade engine × formato. Fontes: `metodologia/pesquisas/2026-08-12-nucleo3/pesquisa-C-codegen-vs-runtime.md`, `pesquisa-D-runtime-executor.md` (§0/§1), `metodologia/nucleo-2/formato/envelope.schema.json` v0.2.

## 1. Posição arquitetural (informativo)

A pesquisa C comparou codegen (spec → código de CLI) contra interpretação em runtime e recomendou: **interpretação em runtime com runner próprio, contratos como dados, Arazzo só como export** (`pesquisa-C:111`). O precedente de escala é botocore/AWS CLI: interpretador estável + modelos de dados empacotados — "data-driven approach where service definitions are loaded from JSON files" ([DeepWiki botocore](https://deepwiki.com/boto/botocore/1-overview-of-botocore), citado em `pesquisa-C:88`). A semântica que diferencia o produto (FSM com `incerto`, HITL por risco, retry por tabela, idempotência emulada) não é gerável por nenhuma ferramenta existente (`pesquisa-C:113`). Codegen do esqueleto de transporte é otimização adiável, registrada como extensão (`09-extensoes.md`; ressalva de `pesquisa-C:121`).

As entradas oficiais do CLI são as do índice: `odg.yaml` do pipeline N1 (decisão registrada em `matriz-insumos.md:171` — o runner consome o YAML; o Tiny em Markdown fica como evidência datada, sem migração retroativa), contrato N2 v0.3.3 e `envelope.schema.json` v0.2.

## 2. Requisitos

### N3-R-ARQ-01 — Contratos como dados, interpretação em runtime

O CLI DEVE ser um interpretador estável que carrega `odg.yaml` (N1) e o contrato da tarefa (N2) como **dados em runtime**; nenhuma lógica específica de API ou de tarefa DEVE residir no código do CLI (endpoints, slots, estados, guardas, códigos de erro e bandas de risco existem nos artefatos, nunca hardcoded).

- origem: pesquisa C §3.4/§5 (modelo botocore); matriz-insumos §3.4 (INS-39, engine)
- tier: nucleo
- verificacao: fixture com um segundo contrato sintético válido (tarefa distinta de `criar-pedido`) executa de ponta a ponta contra o mock sem nenhuma alteração de código-fonte; auditoria estática falha se identificador de endpoint/slot do caso Tiny aparecer no código do CLI.

### N3-R-ARQ-02 — Engine única, genérica; codegen proibido no núcleo

O CLI DEVE ter uma única engine genérica que interpreta qualquer contrato válido ("a mesma engine serve qualquer contrato", `pesquisa-D:29`), e NÃO DEVE gerar nem compilar código por API ou por contrato no núcleo v0. Mudança de contrato é mudança de dados: "diff do contrato = diff do comportamento" (`pesquisa-C:101`).

- origem: pesquisa C §4/§5; pesquisa D §1.1
- tier: nucleo
- verificacao: alterar uma regra de gate no YAML de uma fixture (ex.: banda de confirmação de um passo) muda o comportamento observado na bancada sem rebuild nem edição de código; o pipeline de build/teste não contém etapa de geração de código a partir de contrato.

### N3-R-ARQ-03 — Decomposição em componentes e fluxo de dados

O CLI DEVE ser decomposto nos componentes abaixo, com responsabilidades fixas e fluxo unidirecional:

1. **Parser de entrada** — transforma `argv` em chamada estruturada (comando, flags, slots) e valida contra o contrato/ODG **antes de qualquer rede** (ver N3-R-ARQ-09). Não conhece HTTP nem FSM.
2. **Controlador** — interpreta a FSM do contrato, avalia guardas, decide transições e orquestra os demais componentes. É o único detentor do estado da tarefa.
3. **Transporte** — executa chamadas HTTP e devolve resultados classificados (ver N3-R-ARQ-07). Não decide transição de estado.
4. **Journal** — persiste cada transição antes do efeito correspondente (write-ahead; formato, local, lock e invariantes são do bloco 04, N3-R-PER-xx). Nenhum efeito externo ocorre sem transição precedente persistida (invariante verificada na bancada, bloco 08).
5. **Emissor de envelope** — único componente que escreve em stdout/stderr; monta e valida os outcomes contra `envelope.schema.json` (semântica detalhada no bloco 06, N3-R-ENG-xx).

- origem: pesquisa C §6.2 (peças de runtime); pesquisa D §0/§7; INS-28 (parcial), INS-39
- tier: nucleo
- verificacao: o grafo de dependências entre os módulos dos 5 componentes é acíclico na direção declarada (parser → controlador → {transporte, journal, emissor}), verificado por ferramenta de arquitetura em CI; violação de fronteira (ex.: transporte importando controlador) falha o build.

### N3-R-ARQ-04 — Ponto único de escrita nos canais de saída

Toda escrita em stdout e stderr DEVE passar pelo emissor de envelope; nenhum outro componente escreve diretamente nos canais. A disciplina de conteúdo dos canais (stdout = dados/outcomes, stderr = diagnóstico + envelope de erro de protocolo, exit codes por kind conforme `x-kind-table`) é do bloco 02 (N3-R-SUP-xx).

- origem: pesquisa C §6.1-4 ("Output Is A Contract"); `envelope.schema.json:14` (x-kind-table, canais por outcome)
- tier: nucleo
- verificacao: auditoria estática não encontra chamada de escrita em stdout/stderr fora do módulo emissor; meta-teste da bancada (bloco 08) assevera que stderr nunca vaza para stdout em modo máquina.

### N3-R-ARQ-05 — Determinismo do decisor

Toda decisão do CLI (transição de FSM, retry, guarda, disposição HITL, classificação de erro) DEVE ser computada a partir de dados (contrato, ODG, `x-kind-table`), nunca delegada a modelo LLM; o agente é cliente do CLI, não componente dele. O CLI DEVE executar a bancada inteira sem nenhuma chamada a serviço de LLM.

- origem: decisão global 1 do índice; pesquisa D §1.2 (`retry.decisor: cli_por_tabela`); `envelope.schema.json:5` ("quem decide retry é o CLI por tabela, nunca o modelo")
- tier: nucleo
- verificacao: a suíte de conformidade (bloco 08) roda com rede bloqueada para qualquer destino fora do mock de API e sem credencial de LLM presente; 100% dos cenários passam nessa condição.

### N3-R-ARQ-06 — Tabelas normativas consumidas como dados

O CLI DEVE ler em runtime as tabelas normativas dos artefatos — `x-kind-table` (kind → exit_code/retryable, `envelope.schema.json:13-27`), `fsm` (estados/transições/guardas), `mapa_erros`, bandas de risco e `previa.conteudo_obrigatorio` do contrato — e NÃO DEVE duplicá-las em código ("a tabela deve ser gerada do contrato, não escrita à mão", `pesquisa-D:33`).

- origem: pesquisa D §1.1; pesquisa C §5 (item 2) e §6.1-8; INS-24 (tabela kind→exit_code, entregue no schema v0.2)
- tier: nucleo
- verificacao: mutação de fixture — alterar o `exit_code` de um kind na cópia de teste do schema muda o exit code observado do CLI sem alteração de código; idem para uma transição da FSM no contrato de teste.

### N3-R-ARQ-07 — Transporte classifica, controlador decide

O transporte DEVE entregar ao controlador um resultado classificado (sucesso | kind de protocolo | payload de negócio com código/padrão) e NÃO DEVE decidir transição de estado: retry cego × estado `incerto` × HITL é decisão exclusiva do controlador, por tabela do contrato (classe de risco por passo, `helland`, `mapa_erros`). Retentativas de transporte (backoff, `Retry-After`, timeouts) seguem a política numerada do bloco 05 (N3-R-TRA-xx) e nunca reenviam escrita por conta própria — **exceção:** 429 em escrita PODE ser retentado pelo transporte honrando `Retry-After`, conforme N3-R-TRA-02/05; todo outro reenvio de escrita é decisão do controlador.

- origem: pesquisa D §2.1 ("classificar a resposta antes de decidir retry"); decisão global 1 do índice
- tier: nucleo
- verificacao: fault injection — resposta 5xx/timeout após envio de escrita produz transição para `incerto` registrada no journal pelo controlador; o mock não observa nenhum reenvio originado dentro do componente de transporte (fora o caso 429/`Retry-After` de N3-R-TRA-02).

### N3-R-ARQ-08 — Não-determinismo atrás de interfaces injetáveis

Toda fonte de não-determinismo do CLI — relógio, gerador de UUID/chave `WF-<16 hex>`, HTTP, filesystem — DEVE ficar atrás de interfaces injetáveis desde o primeiro commit, sem monkey-patch ("DST mínimo"; F2-11). É o que viabiliza replay determinístico, goldens e fault injection da bancada.

- origem: F2-11 ([sled simulation guide](https://sled.rs/simulation.html), [sqlite.org/testing.html](https://sqlite.org/testing.html)); F1-9 (fontes de não-determinismo do envelope injetáveis no harness)
- tier: nucleo
- verificacao: duas execuções do mesmo cenário com as mesmas dependências injetadas (relógio fixo, RNG semeado, HTTP fake) produzem journal e envelopes idênticos; o harness injeta as dependências por construção (construtor/fábrica), não por patch.

### N3-R-ARQ-09 — Validação de entrada antes da rede

O parser DEVE validar a chamada contra os slots do contrato e as constraints IDL do ODG (tipos, required, vocabulário) antes de qualquer chamada HTTP; falha de entrada é erro de uso (`kind: usage`, exit 2) e a chamada à API não acontece.

- origem: pesquisa C §6.1-7 (Fern/Speakeasy: validação local antes da rede); INS-28 (parcial); `envelope.schema.json:17` (kind usage: "a chamada não aconteceu")
- tier: nucleo
- verificacao: invocar o comando com slot obrigatório ausente e com valor fora de constraint → exit 2, envelope de protocolo `usage` no stderr, zero requests registradas no mock.

### N3-R-ARQ-10 — Validação dos artefatos no carregamento

O CLI DEVE validar contrato e ODG no load — parse, campos obrigatórios e referências internas mínimas (estados da FSM declarados, endpoints dos passos presentes no ODG) — e falhar rápido, antes de qualquer efeito, com erro estruturado, diante de artefato malformado. O linter referencial completo de contrato N2 (INS-37) é extensão (`09-extensoes.md`); no núcleo, a validação de load é o mínimo necessário à execução segura.

- origem: pesquisa C §6.2 ("linter de contrato … rodando em CI e no load do runner"); pesquisa D §6
- tier: nucleo
- verificacao: fixtures de contrato/ODG malformados (YAML quebrado, passo apontando endpoint inexistente, transição para estado não declarado) → o CLI aborta antes da primeira request, com diagnóstico no stderr e exit não-zero documentado.

### N3-R-ARQ-11 — Política de compatibilidade do envelope: só-aditiva

A evolução do envelope é **só-aditiva** (decisão global 4 do índice; `envelope.schema.json:5` regras 3–4): campos novos são sempre opcionais; códigos (`dominio.MOTIVO`) nunca mudam de significado nem são reutilizados; kinds novos entram com exit code novo e códigos existentes nunca mudam de número nem de significado (`envelope.schema.json:14`, descrição da `x-kind-table`). Mudança não-aditiva exige artefato novo (nova versão de schema), nunca edição in-place do vigente.

- origem: decisão global 4 do índice; `envelope.schema.json:5,14`; pesquisa D (Stripe: códigos estáveis só-aditivos, citado na descrição do schema)
- tier: nucleo
- verificacao: gate de CI compara cada proposta de `envelope.schema.json` contra a versão vigente e falha em remoção/renomeação de campo, mudança de tipo, fechamento de `additionalProperties` ou renumeração de exit code; aceita apenas adições opcionais.

### N3-R-ARQ-12 — Campo desconhecido: leitor tolerante, emissor restrito

Verificação de fato no schema v0.2 (lido integralmente): `additionalProperties: true` nos envelopes de outcome (`sucesso:35`, `erro_negocio:96`, `previa:245`, `dry_run:264`), em `plano:172` e no objeto `error` interno de protocolo (`:153`); `additionalProperties: false` na raiz de `erro_protocolo` (`:148`) e nos itens de `warnings[]` (`:49`), `next_steps[]` (`:73`), `retentar_com` (`:128`) e `inferidos[]` (`:215`). Diante disso:

1. Todo **leitor** de envelope (consumidor, harness, orquestrador da bancada) DEVE ignorar campos desconhecidos sem falhar — consumidor tolerante a campo novo (`envelope.schema.json:5` regra 4: "consumidor tolera código desconhecido"); é proibido parsear `message`, que é opaca (AIP-193, `:111`).
2. O **emissor** (o CLI) DEVE emitir apenas campos do schema vigente; campo desconhecido na própria saída é erro interno do CLI (validação na emissão: bloco 06, N3-R-ENG-xx).
3. Os pontos com `additionalProperties: false` NÃO são extensíveis por adição: evoluí-los exige revisão do schema (ver L-N3-ARQ-4 sobre a assimetria de `erro_protocolo`).

- origem: `envelope.schema.json` v0.2 (verificação direta); decisão global 4 do índice
- tier: nucleo
- verificacao: (a) harness alimentado com envelope contendo campo extra em ponto aberto processa normalmente; (b) fixture de envelope com campo extra em `warnings[]` é inválida contra o schema; (c) mutação no emissor que adiciona campo não declarado é capturada pela validação de emissão e aborta como erro interno.

### N3-R-ARQ-13 — Limite engine × formato (o que é dado, o que é lógica)

A divisão de responsabilidade DEVE ser a seguinte, e o CLI NÃO DEVE absorver para o código nada da coluna "dado":

- **Dado (contrato N2 / ODG N1 / schema):** estados, transições e guardas da FSM; classificação `helland`/`gate` por passo; `mapa_erros` (código × padrão → `codigo_n2` + `retentar_com`); bandas de confirmação e `previa.conteudo_obrigatorio`; estratégia de idempotência (campo, formato, regra de reenvio); slots e defaults; endpoints, constraints e erros do ODG; `x-kind-table`; lacunas como dados.
- **Lógica do CLI (engine):** avaliação das guardas e do scorer de ER; aplicação de `retentar_com.machine_applicable`; geração da chave `WF-<16 hex>`; cálculo e comparação do `plano_hash`; montagem do plano/prévia; classificação HTTP → kind conforme a tabela; política concreta de backoff (bloco 05); journal e resume (bloco 04); emissão validada do envelope (bloco 06).

É a divisão formato × engine registrada na matriz: "schema = N2-formato; emissor/executor = runtime" (`matriz-insumos.md:99`).

- origem: pesquisa C §6.2; pesquisa D §0 ("o N2 entrega a política; a pesquisa define a engenharia", `:21`) e §7 (tabela de insumos); matriz-insumos §2
- tier: nucleo
- verificacao: auditoria da RTM cruzada com os artefatos — cada item da coluna "dado" tem origem em contrato/ODG/schema e nenhum aparece como constante no código; mutação de fixture na banda de risco de um passo altera o gate aplicado sem mudança de código.

### N3-R-ARQ-14 — Observabilidade estrutural das transições

O CLI DEVE registrar cada transição de FSM como evento estruturado correlacionado por `run_id` (estado de origem, evento, estado de destino, timestamp do relógio injetado), persistido no journal (bloco 04) e refletido no log de trajetória. É a mitigação obrigatória do custo de depuração da abordagem declarativa ("o engine precisa expor estado interno observável", `pesquisa-C:84`; `pesquisa-C:134` item 6).

- origem: pesquisa C §3.3/§6.1-6; pesquisa D §4 (checkpoint a cada transição)
- tier: nucleo
- verificacao: executar um cenário de bancada ponta a ponta e asseverar que o journal contém exatamente uma entrada por transição executada, com os 5 campos mínimos; nenhuma transição ocorre sem registro (cruzável com o histórico de requests do mock).

### N3-R-ARQ-15 — Distribuição runner + contratos

O CLI PODE ser distribuído como binário do runner com contratos empacotados (modelo botocore) ou lendo contratos de arquivos locais; na bancada v0 a forma é arquivo local com caminho explícito.

- origem: pesquisa C §4 (linha "Distribuição" da tabela comparativa, `:102`)
- tier: extensao
- verificacao: (quando implementada) o artefato empacotado executa um cenário da suíte sem arquivos externos além de credenciais/config.

## 3. Interfaces assumidas com outros blocos

- **Bloco 02 (SUP):** superfície de comandos/flags, disciplina de canais e exit codes; este bloco fixa apenas o ponto único de escrita (N3-R-ARQ-04) e a validação pré-rede (N3-R-ARQ-09).
- **Bloco 03 (SES):** `run_id`, `--resume`, canal HITL prévia→disposição; o ARQ assume que toda espera HITL é freeze com estado persistido, sem processo bloqueante (pesquisa D §3.1).
- **Bloco 04 (PER):** formato, local, lock, GC e invariantes do journal (incl. write-ahead e failpoints); N3-R-ARQ-03/14 consomem o journal sem definir seu formato.
- **Bloco 05 (TRA):** tabela concreta de backoff/timeout (L-D-5), classificação detalhada de respostas, replay; N3-R-ARQ-07 fixa só a fronteira classifica × decide.
- **Bloco 06 (ENG):** semântica da FSM, guardas, scorer de ER, `retentar_com`, emissor com validação de saída (F1-1/F1-2); N3-R-ARQ-12-2 depende dessa validação.
- **Bloco 07 (CFG/MCK):** credenciais, config e localização dos artefatos de entrada (ver L-N3-ARQ-1); mock dirigido pelo ODG usado nas verificações deste bloco.
- **Bloco 08 (BAN):** RTM gerada por script, harness, meta-testes e fault injection que executam as verificações aqui declaradas.

## 4. Rastreio de instruções

**Pesquisa C (fonte do bloco):**

- C §5 recomendação (interpretação em runtime, runner próprio, contratos como dados) → N3-R-ARQ-01, N3-R-ARQ-02.
- C §5 item 4 (Arazzo como export, nunca runtime) → remetida ao bloco 09 (extensões; export Arazzo é INS-26/INS-37 adjacente, fora do núcleo v0).
- C §5 item 5 (copiar features do codegen, não a arquitetura) → distribuída: dry-run → blocos 03/06; introspecção → bloco 02 e 09 (INS-36); agent-mode → bloco 02 (INS-34); keychain/auth → bloco 07; outputs formatados → bloco 02.
- C §6.1-1 (dry-run) → remetida aos blocos 03/06 (prévia/dry_run como outcomes do envelope v0.2).
- C §6.1-2 (introspecção máquina-legível) → remetida ao bloco 02 (núcleo) e 09 (INS-36 parcial).
- C §6.1-3 (agent-mode: detecção de ambiente, supressão de interatividade) → remetida ao bloco 02 (INS-34).
- C §6.1-4 (contrato de saída de terminal) → consumida parcialmente em N3-R-ARQ-04 (ponto único de escrita); disciplina de canais/exit codes remetida ao bloco 02.
- C §6.1-5 (auth por perfil, redaction) → remetida ao bloco 07 (CFG; INS-32).
- C §6.1-6 (observabilidade do engine, log por transição) → N3-R-ARQ-14.
- C §6.1-7 (validação de entrada antes da rede) → N3-R-ARQ-09.
- C §6.1-8 (retry com política em dado) → N3-R-ARQ-06; política numerada remetida ao bloco 05.
- C §6.2 (insumos que a implementação recebe; peças de runtime) → N3-R-ARQ-03 (decomposição), N3-R-ARQ-10 (linter no load), N3-R-ARQ-13 (limite engine × formato); itens por peça remetidos aos blocos 03–08.
- C ressalva §5 (codegen do esqueleto de transporte como otimização adiável) → remetida ao bloco 09.
- C lacuna §4 (sem evidência pública codegen × runtime para FSM+HITL) → registrada como L-N3-ARQ-3.

**Pesquisa D §0/§1 (fonte do bloco):**

- D §0 ("o formato do estado existe, a engine não"; N2 entrega política) → N3-R-ARQ-13.
- D §1.1 (FSM como dados; engine genérica; tabela gerada do contrato) → N3-R-ARQ-01, N3-R-ARQ-02, N3-R-ARQ-06.
- D §1.1 (estado `incerto` transversal; nunca reenvio cego sem `busca_conteudo`) → remetida ao bloco 06 (ENG) — semântica da FSM.
- D §1.1 (guardas/eventos tipados; recusa de evento inválido = erro de programação) → remetida ao bloco 06 (ENG); a origem da tabela como dado fica em N3-R-ARQ-06.
- D §1.1 (invocations recomeçam, ações não, no resume) → remetida aos blocos 04 (PER) e 06 (ENG).
- D §1.2 (insumos do controlador: do contrato, do ODG, de runtime) → N3-R-ARQ-13; guardas executáveis (L-D-1) remetida ao bloco 06 — resolvida no formato v0.3.3 (INS-16 entregue, `matriz-insumos.md:175`).
- D critério acionável 1 (engine única dirigida pelo contrato) → N3-R-ARQ-02; cláusulas de `incerto`/eventos remetidas ao bloco 06.

**Pesquisa F (instruções transversais absorvidas por este bloco):**

- F2-11 (DST mínimo; não-determinismo atrás de interfaces injetáveis desde o primeiro commit) → N3-R-ARQ-08; as cláusulas de driver determinístico/PBT/failpoints ficam nos blocos 04 e 08.
- F1-9 (relógio/gerador de chave injetáveis no harness; redaction com asserção de formato) → parcialmente em N3-R-ARQ-08 (injetabilidade); redaction e goldens remetidos ao bloco 08.

Nenhuma instrução das fontes deste bloco foi descartada sem destino.

## 5. Lacunas registradas

- **L-N3-ARQ-1 (interface/formato):** convenção de localização e resolução dos artefatos de entrada (como o CLI descobre `odg.yaml` e o contrato: flag explícita, diretório padrão, empacotamento) não tem fonte normativa; assume-se caminho explícito na v0 — fechar com os blocos 02 (SUP) e 07 (CFG).
- **L-N3-ARQ-2 (política):** compatibilidade runner × versão de formato — o comportamento quando um contrato de versão mais nova encontra um runner mais velho (recusar, degradar, avisar) não está em nenhuma fonte. Valor inicial a calibrar na bancada: recusar com erro estruturado e mensagem de versão.
- **L-N3-ARQ-3 (evidência):** a decisão "interpretação em runtime" (N3-R-ARQ-01/02) é inferência das specs dos geradores, não benchmark — lacuna herdada da pesquisa C §4 (`pesquisa-C:105`). Mitigação registrada: codegen como otimização adiável no bloco 09, sem custo de reversão, pois o contrato executável é o mesmo artefato nos dois mundos (`pesquisa-C:121`).
- **L-N3-ARQ-4 (formato):** assimetria verificada no schema v0.2 — a raiz de `erro_protocolo` é fechada (`additionalProperties: false`, `:148`) enquanto o objeto `error` interno é aberto (`:153`); o schema não registra se o fechamento da raiz é deliberado. A política de N3-R-ARQ-12-3 assume que é; confirmar com o N2-formato na próxima revisão do schema.
