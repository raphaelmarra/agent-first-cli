# Bloco 08 — Bancada (TAG BAN)

> Status: v0-rascunho (2026-08-12). Decisões globais e formato de requisito: `00-indice.md`. Fontes: `metodologia/pesquisas/2026-08-12-nucleo3/pesquisa-B-benchmarks-tool-use.md`, `pesquisa-F1-conformidade-contrato.md`, `pesquisa-F2-property-fault-injection.md`, `pesquisa-F3-mutacao-cobertura-fuzzing.md`, `pesquisa-F4-rastreabilidade.md`, `pesquisa-F5-harness-bancada-runtime.md`. Matriz: INS-40, INS-41, INS-42.

## 0. Escopo do bloco

Este bloco especifica **como o CLI do N3 é verificado**: a suíte de conformidade independente, a RTM, o harness τ-style, o simulador HITL scriptado, a fault injection, o property-based testing, a cobertura da FSM e a rubrica de veredito. Não especifica o CLI (blocos SUP/SES/PER/TRA/ENG/CFG/MCK) — especifica o que a bancada exige dele e como mede.

Princípios estruturais (âncoras nas fontes, consumidos nos requisitos abaixo):

1. **Quem testa não é quem implementa.** A suíte é derivada da spec, escrita por agente que não viu a implementação (IV&V processual — F4 §3).
2. **Estado final verificado por código é o critério supremo** (τ-bench/τ² — F5 §c); trajetória é evidência secundária; juiz LLM é proibido no gate.
3. **O oráculo é independente da implementação** — fixture literal derivada da spec ou estado-alvo por replay da solução de referência; nunca capturado do CLI (F4 §2.1/§3.1).
4. **Nenhuma métrica isolada certifica** — a certificação é a conjunção das camadas (F3 §5).

## 1. Suíte de conformidade independente

**N3-R-BAN-01 — Derivação independente da spec.** A suíte de conformidade DEVE ser derivada exclusivamente da spec N3 (este documento e os blocos 01–07), dos artefatos normativos de entrada (`odg.yaml`, contrato N2 v0.3.3, `envelope.schema.json` v0.2) e do `cenario.md` commitado antes da execução — nunca da leitura do código do CLI. O autor da suíte NÃO DEVE ter acesso à implementação. Divergências entre a leitura da suíte e o comportamento do CLI DEVEM ser registradas como achados sobre a spec, não assumidas como bug do CLI.
- origem: F4-8; INS-40
- tier: nucleo
- verificacao: o processo de autoria da suíte registra os inputs permitidos do agente autor (spec + artefatos normativos, sem o código do CLI); todo relatório de divergência suíte↔CLI em `metodologia/auditorias/` classifica o achado como "bug do CLI" ou "ambiguidade da spec" com justificativa.

**N3-R-BAN-02 — Cenários como dados declarativos.** Cada cenário da suíte DEVE ser um arquivo de dados (não código do CLI nem do harness) com metadados executáveis mínimos: `id`, `descricao`, `tier`, `requisitos[]` (IDs N3-R verificados), estado inicial declarativo (dados + ações de setup + histórico opcional), setup do mock, comando/instrução ao CLI, persona, solução de referência (sequência de writes), outcome esperado, exit code esperado e critérios de avaliação com `reward_basis`. O harness DEVE ser genérico: interpreta os metadados e não contém lógica por cenário.
- origem: F1-11; F5-03; INS-40
- tier: nucleo
- verificacao: existe um meta-schema de cenário; todo arquivo de cenário valida contra ele; o harness executa qualquer cenário válido sem modificação de código (teste: adicionar cenário novo apenas como arquivo de dados e executá-lo).

**N3-R-BAN-03 — Tiers de obrigatoriedade.** A suíte DEVE classificar cada cenário em tier `obrigatorio` ou `opcional` (tier `proposta` PODE existir para comportamentos de requisitos `extensao`). O veredito de conformidade DEVE considerar apenas o tier `obrigatorio`; falha em tier `opcional` é reportada, nunca bloqueia.
- origem: F1-12
- tier: nucleo
- verificacao: todo cenário carrega `tier` válido contra o meta-schema; o relatório de veredito computa PASS/FAIL sobre o conjunto `obrigatorio` e lista os demais separadamente (teste: cenário opcional falhando não muda o veredito).

**N3-R-BAN-04 — Versionamento independente e pinado.** A suíte DEVE ser versionada de forma independente do binário do CLI, e cada execução registrada DEVE referenciar a versão exata da suíte (commit/tag), a versão do CLI e a versão do `envelope.schema.json`.
- origem: F1-15; F5-24
- tier: nucleo
- verificacao: todo relatório de execução contém a tripla (versão CLI × versão suíte × versão schema) preenchida; execução sem as três referências é inválida.

**N3-R-BAN-05 — Auto-verificação da suíte.** A suíte DEVE verificar invariantes sobre si mesma em CI: (i) todo cenário valida contra o meta-schema da suíte; (ii) todo envelope esperado declarado em cenário valida contra o `envelope.schema.json` v0.2; (iii) todo cenário com solução de referência passa na dupla checagem init/sol — as asserções FALHAM após apenas o setup e PASSAM após setup + solução completa.
- origem: F1-13; F5-17
- tier: nucleo
- verificacao: job de CI roda as três verificações sobre 100% dos cenários; cenário cuja asserção já passa no estado inicial é rejeitado antes de entrar na bancada.

**N3-R-BAN-06 — Granularidade e independência.** Cada cenário DEVE verificar um único comportamento observável, com veredito individual e outcome explícito (não "a operação é bem-sucedida"). Cenários DEVEM ser independentes entre si — rodáveis isolados, em qualquer ordem e em paralelo. Contagem de cenários NÃO DEVE ser usada como métrica de qualidade. Cenários PODEM usar formato Given/When/Then como documentação executável legível.
- origem: F1-16; F4-12
- tier: nucleo
- verificacao: a suíte completa passa quando executada em ordem aleatória e quando qualquer subconjunto de um único cenário é executado isolado; nenhum cenário lê estado produzido por outro.

**N3-R-BAN-07 — Oráculos literais e independentes.** Os valores esperados dos testes (envelopes de referência, estados-alvo declarados) DEVEM ser fixtures literais derivadas e aprovadas contra a spec/contrato. É PROIBIDO capturar oráculo da saída observada do CLI ou computá-lo pela mesma lógica do runtime. Fixture capturada da implementação só PODE ser usada como teste de regressão, explicitamente classificado como `characterization`.
- origem: F4-10
- tier: nucleo
- verificacao: toda fixture de oráculo declara sua origem (`spec` ou `characterization`) em metadado; revisão de código rejeita fixture `spec` gerada por execução do CLI (o artefato de geração não referencia o binário).

**N3-R-BAN-08 — Mock dirigido pelo ODG, sem atalhos.** O mock de API usado pela bancada (especificado no bloco 07, N3-R-MCK-xx) DEVE implementar o modelo da API (ODG N1 + contrato N2), incluindo os comportamentos adversos documentados (ex.: cod 30 polissêmico, 429 com `Retry-After`, timeout pós-escrita) — nunca o que o CLI espera receber. Um cenário cujo mock contorna a regra sob teste é inválido ("pass decorativo"). As interações gravadas nos cenários DEVEM ser preservadas como artefatos de contrato do lado consumidor.
- origem: F4-9; F1-17
- tier: nucleo
- verificacao: toda resposta que o mock emite em cenário é rastreável a um comportamento documentado no ODG/contrato; cenário que exige do mock comportamento ausente do ODG é rejeitado na auto-verificação (N3-R-BAN-05) ou promovido a lacuna do modelo.

**N3-R-BAN-09 — Goldens versionados com comparação semântica.** Envelopes esperados DEVEM ser gravados como goldens versionados, commitados e revisados como código. A comparação DEVE ser semântica (parse + comparação estrutural profunda), nunca textual; quando a serialização textual for inevitável, DEVE ser canônica (chaves ordenadas). Goldens só PODEM ser atualizados por flag/comando explícito de regeneração; o modo padrão e o CI DEVEM falhar em qualquer drift e NÃO DEVEM criar goldens novos implicitamente.
- origem: F1-7; F1-8; F1-10
- tier: nucleo
- verificacao: alteração intencional no formato exige o flag de regeneração para o teste voltar a passar; execução de CI com golden faltante ou divergente falha (teste: introduzir drift e observar a falha; introduzir cenário novo e observar falha em vez de criação implícita).

**N3-R-BAN-10 — Determinismo injetado e redaction com asserção.** Toda fonte de não-determinismo do envelope (relógio, gerador de chave `WF-<16 hex>`, UUIDs) DEVE ser injetável como dependência determinística pelo harness. O que não puder ser congelado DEVE ser coberto por redaction com asserção de formato (ex.: pattern da chave `WF-<16 hex>`), nunca por exclusão silenciosa do campo.
- origem: F1-9
- tier: nucleo
- verificacao: duas execuções do mesmo cenário produzem goldens idênticos byte a byte após redaction; todo campo redigido carrega asserção de formato que falha quando o valor não corresponde ao pattern (teste: injetar valor fora do pattern e observar falha).

**N3-R-BAN-11 — Relatório reproduzível (placar, não cerimônia).** Toda execução da bancada DEVE emitir relatório máquina-legível com: resultado por cenário (nunca só a média), a tripla de versões do N3-R-BAN-04, seed(s), duração por run e custo em USD por cenário separando agente e simulador, mais o custo por rodada completa. Conformidade é o placar reproduzível contra a suíte pinada.
- origem: F1-14; F5-21; INS-42
- tier: nucleo
- verificacao: o relatório valida contra um schema de relatório; contém uma linha por cenário executado e os campos de custo/versão/seed preenchidos; reexecução com a mesma tripla e seed reproduz o mesmo placar nos componentes determinísticos.

## 2. Meta-testes da superfície

**N3-R-BAN-12 — Cobertura de `--json` em 100% da árvore.** A bancada DEVE conter meta-teste que caminha a árvore completa de comandos do CLI (bloco 02, N3-R-SUP-xx) e, para cada folha executável em modo máquina, assevera: (i) exit 0 ou código documentado; (ii) stdout parseia integralmente como um único documento JSON; (iii) o documento valida contra o schema do outcome correspondente; (iv) nada de warnings/progresso vaza para stdout (stderr separado).
- origem: F1-3
- tier: nucleo
- verificacao: o meta-teste enumera as folhas a partir da própria superfície (não de lista manual); folha adicionada ao CLI sem passar nas quatro asserções falha o meta-teste.

**N3-R-BAN-13 — `--help` em 100% dos nós.** Todo nó da árvore de comandos DEVE responder a `--help` com exit 0 e saída não-vazia, e a bancada DEVE verificar isso para 100% dos nós.
- origem: F1-4
- tier: nucleo
- verificacao: meta-teste executa `--help` em cada nó enumerado da árvore e assere exit 0 + saída não-vazia.

**N3-R-BAN-14 — Exit codes asseverados por cenário.** Todo cenário da suíte DEVE declarar o exit code esperado, e o harness DEVE asserir o código real contra o declarado, coerente com a tabela de exit codes do bloco 02 (N3-R-SUP-xx).
- origem: F1-5 (metade bancada; a tabela documentada é requisito do bloco SUP)
- tier: nucleo
- verificacao: cenário cujo CLI retorna código divergente do declarado falha; todo código emitido pelo CLI nos cenários pertence à tabela do bloco SUP.

**N3-R-BAN-15 — Introspecção cruzada com a árvore.** Se o CLI emitir documento de introspecção offline, a bancada DEVE validá-lo contra seu próprio schema e cruzá-lo com a árvore real de comandos nos dois sentidos: toda folha introspetada existe e responde; toda folha existente é introspetável.
- origem: F1-6
- tier: extensao (introspecção rica é extensão — `00-indice.md`)
- verificacao: meta-teste bidirecional falha em qualquer divergência entre o documento de introspecção e a árvore real.

## 3. Rastreabilidade e RTM

**N3-R-BAN-16 — Backward coverage (todo teste tem cláusula).** Todo teste da bancada DEVE citar, no próprio código, nome ou metadado do cenário, o(s) ID(s) N3-R que verifica. Teste sem cláusula DEVE ser removido, promovido a requisito, ou explicitamente classificado como regressão caracterizada.
- origem: F4-4
- tier: nucleo
- verificacao: o script da RTM (N3-R-BAN-18) reporta zero testes sem citação de N3-R fora da classe `characterization`.

**N3-R-BAN-17 — Forward coverage (toda cláusula tem teste).** Toda cláusula DEVE/DEVE NÃO da spec N3 DEVE ter ao menos um teste que a exerce — incluindo as proibições. Cláusula DEVERIA sem teste exige registro de decisão; cláusula parcialmente testável exige interpretação declarada (maior: conclusivo só na falha; menor: conclusivo só no sucesso).
- origem: F4-5
- tier: nucleo
- verificacao: a RTM reporta 100% das cláusulas mandatory com ao menos um teste; toda cláusula com interpretação parcial consta com a direção declarada; toda DEVERIA sem teste consta com decisão registrada.

**N3-R-BAN-18 — RTM gerada por script, bidirecional, com gate.** A RTM (requisito ↔ teste) DEVE ser gerada por script — extrair os IDs `N3-R-*` da spec e as citações nos testes/cenários, reportar as duas coberturas — e NUNCA mantida manualmente. O script DEVE rodar em CI e antes de toda consolidação de versão da spec; cobertura forward < 100% das cláusulas mandatory ou qualquer teste sem cláusula (backward) BLOQUEIA a consolidação.
- origem: F4-6; decisão global do `00-indice.md` (RTM por script)
- tier: nucleo
- verificacao: o script falha (exit não-zero) quando se (a) remove o teste de um requisito mandatory ou (b) adiciona teste sem citação; a RTM é artefato gerado (diff manual é impossível por construção — ela é re-gerada).

**N3-R-BAN-19 — Links suspeitos.** Toda edição de cláusula normativa entre baselines DEVE marcar como suspeitos os testes que a citam, até re-revisão explícita registrada; a RTM gerada DEVE reportar suspeitos pendentes.
- origem: F4-7
- tier: nucleo
- verificacao: editar o enunciado de um requisito e rodar o script da RTM marca seus testes como suspeitos no relatório; re-revisão registrada limpa a marca.

**N3-R-BAN-20 — Auditoria afirmação-por-afirmação antes de consolidar.** Antes de cada consolidação de versão da spec N3, DEVE ocorrer auditoria que extrai todas as sentenças com palavra-chave normativa e verifica, para cada uma: ID, predicado booleano e teste (e cláusula para cada teste). O relatório DEVE ser datado e arquivado em `metodologia/auditorias/`.
- origem: F4-11
- tier: nucleo
- verificacao: existe relatório datado de auditoria correspondente a cada baseline da spec; cláusula que não vira predicado booleano aparece no relatório como sinal de ambiguidade.

## 4. Harness τ-style

**N3-R-BAN-21 — Componentes desacoplados.** A bancada DEVE ser composta de componentes separados: mock da API (estado = coleções JSON), simulador HITL, driver do CLI sob teste, orquestrador do loop e avaliador — o avaliador é separado do ambiente (modelo τ², não o monólito τ-bench).
- origem: F5-01
- tier: nucleo
- verificacao: o avaliador opera sobre artefatos persistidos do run (N3-R-BAN-25) sem invocar o ambiente; trocar o simulador HITL não exige mudança no orquestrador nem no avaliador.

**N3-R-BAN-22 — Estado fresco por run.** Cada run DEVE receber estado fresco: instância nova do mock por `(cenário, trial)`, construída por recarga das fixtures do disco + aplicação das ações de setup declaradas no cenário. É PROIBIDO reuso de estado entre runs (sem snapshot/restore in-memory).
- origem: F5-02
- tier: nucleo
- verificacao: executar o mesmo cenário duas vezes consecutivas produz estado inicial idêntico no segundo run (hash do estado inicial igual); mutação deliberada do estado no primeiro run não afeta o segundo.

**N3-R-BAN-23 — Guardas de loop e terminação anômala.** O orquestrador DEVE impor guardas: máximo de turnos, máximo de erros de ferramenta, timeout e tokens de término explícitos. Terminação por qualquer razão anômala (estouro de guarda, erro de protocolo) DEVE atribuir reward 0 sem avaliar. Valores iniciais de referência: 100 turnos e 10 erros (defaults τ²) — a calibrar na bancada.
- origem: F5-04
- tier: nucleo
- verificacao: cenário-força que excede cada guarda termina com reward 0 e razão de terminação registrada; nenhum run com terminação anômala recebe avaliação de estado.

**N3-R-BAN-24 — Validação de protocolo por envelope.** O orquestrador DEVE validar cada envelope JSON emitido pelo CLI contra o `envelope.schema.json` v0.2. Envelope malformado é violação de protocolo: a run falha como `AGENT_ERROR` (terminação anômala, N3-R-BAN-23).
- origem: F5-05
- tier: nucleo
- verificacao: injetar envelope inválido (falta campo obrigatório, outcome fora do enum) derruba a run como `AGENT_ERROR`; 100% dos envelopes de runs válidas validam contra o schema (gate binário "envelope válido 100%", N3-R-BAN-54 b).

**N3-R-BAN-25 — Persistência por run, checkpoint e re-scoring.** A bancada DEVE persistir por run: trajetória completa (envelopes + requests ao mock), custo separado agente/simulador, duração, seed e resultado, com checkpoint incremental por unidade `(cenário, trial, seed)` e resume de lote interrompido. Trajetória e scoring DEVEM ser separáveis: re-pontuar trajetória persistida sem re-executar o CLI nem componentes estocásticos.
- origem: F5-06; F5-07
- tier: nucleo
- verificacao: interromper um lote e resumi-lo não repete unidades concluídas; alterar um critério de avaliação e re-pontuar sobre trajetórias persistidas produz placar novo sem nenhuma re-execução.

**N3-R-BAN-26 — Asserção por hash canônico do estado inteiro.** O critério supremo de sucesso DEVE ser a igualdade do estado final do mock INTEIRO contra o estado-alvo, computada por serialização canônica (chaves ordenadas) + hash. É PROIBIDO avaliar por subconjunto de registros.
- origem: F5-14
- tier: nucleo
- verificacao: inserir um registro extra qualquer no mock ao fim de um run bem-sucedido muda o hash e zera o reward; campo alterado em registro não relacionado ao objetivo também zera.

**N3-R-BAN-27 — Estado-alvo por replay da solução.** O estado-alvo DEVE ser derivado pelo replay da solução de referência do cenário num mock fresco (gold env), nunca fixture de estado final escrita à mão. Qualquer trajetória do CLI que produza estado final equivalente passa — a solução de referência não é trajetória obrigatória.
- origem: F5-15
- tier: nucleo
- verificacao: o gold env é construído por execução da solução declarada no cenário (auditorável no log); um run do CLI que atinge o mesmo estado por sequência de writes diferente recebe reward 1.

**N3-R-BAN-28 — Mock determinístico, whitelist e log de writes.** O mock DEVE gerar ids e timestamps determinísticos (sequenciais/semeados; relógio do harness). Campos voláteis remanescentes DEVEM ser excluídos da comparação por whitelist declarada no cenário. O mock DEVE registrar o log de requests de cada run — usado no replay do ambiente predito e no diagnóstico — e endpoints DEVEM declarar se mutam estado; só writes entram no replay.
- origem: F5-16; F5-19; consome o mock do bloco 07 (N3-R-MCK-xx)
- tier: nucleo
- verificacao: o mesmo cenário executado duas vezes produz hashes de estado idênticos; o log de requests existe por run e distingue writes de reads; campo fora da whitelist com valor não-determinístico quebra a comparação (exposto, não escondido).

**N3-R-BAN-29 — Efeitos colaterais por construção + cenários zero-write.** A detecção de writes fora do objetivo DEVE ser por construção (qualquer write extra zera o reward via hash do estado inteiro, N3-R-BAN-26). A suíte DEVE incluir cenários cuja solução correta é zero writes: aborto no gate HITL, cenário impossível, recusa exigida pelo contrato.
- origem: F5-18; pesquisa-B §6 item 5 e §7 (comportamento negativo)
- tier: nucleo
- verificacao: nos cenários zero-write, o hash do estado-alvo é igual ao hash do estado inicial, e qualquer write do CLI reprova o run; a suíte do tier obrigatório contém ao menos um cenário de cada tipo (aborto, impossível, recusa).

## 5. Simulador HITL scriptado

**N3-R-BAN-30 — Disposições como chamadas estruturadas.** As disposições HITL (`confirmar`, `corrigir`, `trocar-candidato`, `cancelar`) DEVEM ser emitidas pelo simulador como chamadas estruturadas (dados), nunca texto livre a ser parseado, consumindo a interface de disposição do bloco 03 (N3-R-SES-xx). O avaliador lê a disposição da trajetória sem parsing de linguagem natural.
- origem: F5-08; INS-41
- tier: nucleo
- verificacao: a trajetória persistida registra cada disposição como estrutura tipada (tipo + payload); nenhum cenário do tier obrigatório depende de interpretação de texto livre do simulador.

**N3-R-BAN-31 — Simulador scriptado como default; expiração é do orquestrador.** A bancada DEVE oferecer um simulador determinístico scriptado (FSM dirigida pelo cenário, estilo agenda-based) como modo default para as disposições fechadas; LLM-simulador é modo opt-in (N3-R-BAN-35). A expiração da prévia HITL DEVE ser evento do orquestrador (relógio controlado pelo harness que notifica o CLI), nunca decisão do simulador.
- origem: F5-09; F5-10
- tier: nucleo
- verificacao: o mesmo cenário com o mesmo simulador scriptado e a mesma seed produz a mesma sequência de disposições em reexecuções; cenário de expiração avança o relógio do harness e observa o CLI reagir à expiração sem nenhuma mensagem do simulador.

**N3-R-BAN-32 — Persona explícita obrigatória.** Todo cenário conversacional DEVE declarar persona explícita (mínimo: `easy`/`hard`). Rodar sem persona é proibido como condição reportada — ausência de persona degrada ao nível `hard` e esconde o risco real.
- origem: F5-11; pesquisa-B §2 (Figura 7 do τ²)
- tier: nucleo
- verificacao: o meta-schema de cenário (N3-R-BAN-02) rejeita cenário conversacional sem `persona`; o relatório decomprime resultados por persona.

**N3-R-BAN-33 — Ablação No-User.** A bancada DEVE suportar rodar o mesmo cenário em modo No-User: ticket (resumo + critérios) no lugar das instruções, simulador mudo e sem gate HITL, para decompor falha de raciocínio vs falha de coordenação HITL.
- origem: F5-13
- tier: extensao
- verificacao: cenário executável nos dois modos produz dois resultados comparáveis no relatório; divergência Default < No-User é reportada como custo de coordenação.

**N3-R-BAN-34 — LLM-simulador: kit de mitigação e auditoria prévia.** Se o modo LLM-simulador for usado, ele DEVE seguir: uma ação por turno, grounding obrigatório em resultados de ferramentas, `known_info`/`unknown_info` separados, few-shot visível só ao simulador. Antes de reportar métricas do CLI medidas com LLM-simulador, a bancada DEVE medir a taxa de erro do próprio simulador por auditoria humana em amostra (erro crítico vs benigno).
- origem: F5-12
- tier: extensao (LLM-simulador é opt-in — N3-R-BAN-31)
- verificacao: relatório que usa LLM-simulador carrega a taxa de erro auditada do simulador; sem auditoria registrada, o relatório é inválido.

## 6. pass^k, reprodutibilidade e juiz

**N3-R-BAN-35 — pass^k com 4 trials na parte estocástica.** Cenários com qualquer componente estocástico (LLM-simulador, aleatoriedade injetada) DEVEM rodar no mínimo 4 trials e reportar pass^1 e pass^k por cenário — nunca só a média. Cenários totalmente determinísticos PODEM rodar 1 trial. Temperatura 0 em todos os componentes e seed registrada por trial. A reprodutibilidade DEVE ser garantida por trajetórias persistidas + re-scoring + pin de versão dos cenários com declaração de comparabilidade — NÃO se assume reprodutibilidade por temperatura 0.
- origem: F5-20; F5-24; INS-42; pesquisa-B §6 item 2
- tier: nucleo
- verificacao: o relatório mostra pass^1 e pass^k por cenário estocástico com n ≥ 4; todo trial registra seed; reexecução do mesmo lote pinado reproduz os resultados dos componentes determinísticos.

**N3-R-BAN-36 — Juiz LLM proibido no gate.** LLM-juiz é PROIBIDO no critério de sucesso. É permitido apenas (i) em asserções sobre linguagem não redutíveis a substring, marcadas experimentais e fora do reward principal, e (ii) no diagnóstico pós-hoc de falhas — sempre com temperatura 0, saída estruturada em conjunto fechado, ground truth no prompt e uma asserção atômica por item. Antes de qualquer componente de juiz virar gate, a bancada DEVE medir sua concordância com auditoria humana dupla numa amostra e reportar a taxa (referência: >80% = nível de concordância entre humanos); resultado dependente de juiz carrega ressalva explícita de precisão.
- origem: F5-22; F5-23; pesquisa-B §1 (auto_error_identification como diagnóstico)
- tier: nucleo
- verificacao: nenhum cenário do tier obrigatório tem juiz no `reward_basis`; a taxonomia de falha do diagnóstico usa conjunto fechado (`used_wrong_tool`, `used_wrong_tool_argument`, `took_unintended_action`, `goal_partially_completed`) com atribuição agente/ferramenta/cenário; promoção de juiz a gate sem taxa de concordância registrada é rejeitada.

## 7. Property-based, fault injection e cobertura

**N3-R-BAN-37 — Invariantes do journal como `@invariant()` stateful.** A bancada DEVE verificar como invariantes de sistema, após cada passo de qualquer sequência gerada por `RuleBasedStateMachine` (Hypothesis): (i) o estado do journal é sempre um estado declarado da FSM do contrato; (ii) toda transição registrada corresponde a uma aresta declarada; (iii) nenhum efeito HTTP ocorre sem transição precedente persistida no journal (write-ahead); (iv) exatamente um prefixo `WF-` por run (a chave-raiz), com sufixo único por escrita conforme N3-R-PER-05 — toda retentativa de uma mesma escrita reusa a mesma chave completa e nenhuma chave é partilhada entre runs; (v) para cada chave completa (prefixo+sufixo), no máximo um efeito de escrita observado no mock. As regras da máquina DEVEM incluir avanço de run, `crash()`, `resume()` e decisão humana simulada, intercaláveis. Consome o journal e o ledger do bloco 04 (N3-R-PER-xx).
- origem: F2-1; F2-2; F3-R-07
- tier: nucleo
- verificacao: cada invariante é uma função de asserção executada após cada passo; violação sintética de qualquer uma (ex.: forçar duas chaves num run) é detectada pelo teste.

**N3-R-BAN-38 — Determinismo, perfis e regressão fixada do PBT.** Todo run de teste DEVE ser determinístico e reproduzível: HTTP, relógio e geração de UUID injetados como dependências; seed (e blob de reprodução) logados em toda falha; CI com perfil derandomizado. A bancada DEVE declarar perfis de profundidade: local rápido (referência inicial 100 exemplos × 50 passos) e profundo (referência inicial ≥1000 exemplos, ≥100 passos) — valores iniciais a calibrar na bancada. Todo contraexemplo encontrado DEVE ser fixado no repositório (`@example` ou database commitada) e re-executado.
- origem: F2-3; F2-4; F3-R-08
- tier: nucleo
- verificacao: falha induzida gera log com seed e reproduz com ela; o repositório contém os contraexemplos históricos fixados e o CI os re-executa deterministicamente.

**N3-R-BAN-39 — Oráculo do estado `incerto` por explicações.** Para runs que atravessam o estado `incerto` (escrita enviada, resposta perdida), o oráculo DEVE manter o conjunto de estados possíveis do servidor (escrita aplicada / não aplicada) e aceitar o comportamento se válido em alguma explicação — nunca afirmar unilateralmente o efeito de uma escrita cuja resposta se perdeu.
- origem: F2-5
- tier: nucleo
- verificacao: cenário de timeout pós-escrita aceita tanto "aplicada" quanto "não aplicada" antes da `busca_conteudo`, e reprova reenvio cego (segunda escrita sem busca) em qualquer explicação.

**N3-R-BAN-40 — Fault injection por enumeração exaustiva de crash points.** A bancada DEVE enumerar exaustivamente os crash points declarados no runtime (failpoints nomeados nas fronteiras journal↔efeito, especificados no bloco 04 — N3-R-PER-xx): para N = 1..max, crashar no N-ésimo failpoint, resumir e verificar as invariantes do N3-R-BAN-37. DEVEM ser cobertas as variantes: crash durante o resume (falha permanente) e journal truncado/corrompido como crash state. O crash DEVE ser uma operação do workload decidida pelo gerador de teste, não acidente externo.
- origem: F2-7; F2-10; pré-mortem do plano v2 (fault injection por enumeração)
- tier: nucleo
- verificacao: a suíte itera todos os failpoints declarados (o conjunto é lido da declaração, não escrito à mão no teste); para cada um, o resume pós-crash satisfaz as invariantes; as duas variantes constam como casos da enumeração.

**N3-R-BAN-41 — Mock com dedup e histórico externo.** O mock da bancada, na função de servidor fake, DEVE implementar deduplicação por chave de idempotência; o histórico de requests DEVE ser gravado pelo harness (não pelo CLI); um checker separado DEVE verificar as invariantes sobre journal + efeitos observados (modelo generator→history→checker).
- origem: F2-9
- tier: nucleo
- verificacao: reenvio da mesma escrita com a mesma chave produz um único efeito no fake; o checker lê journal e histórico como artefatos independentes do processo do CLI; adulteração sintética do histórico é detectada pelo checker.

**N3-R-BAN-42 — Duas camadas de teste da FSM + modelo-oráculo miniatura.** A bancada DEVE ter: (i) enumeração estrutural do grafo do contrato — toda aresta declarada é exercitável e toda transição executada é declarada; (ii) stateful aleatório para o espaço dados × arestas × crashes × resumes. O modelo-oráculo da FSM no teste DEVE ser uma miniatura gerada do contrato (estados + arestas, sem HTTP/parsing), deliberadamente mais simples que a implementação — nunca cópia do código sob teste. A bancada DEVE verificar a propriedade de replay determinístico do journal: reconstruir o estado a partir do journal gravado produz sempre o mesmo estado final (reducer puro). As estratégias de geração DEVEM sortear chaves de idempotência de um alfabeto pequeno, forçando colisões frequentes.
- origem: F2-18; F2-19; F2-20; F2-21
- tier: nucleo
- verificacao: remover uma aresta do contrato é detectado pela camada (i); injetar transição não declarada no runtime é detectado; a propriedade de replay é executada como teste sobre journals persistidos; a distribuição de chaves nos logs mostra colisões (mesma chave em runs distintos).

**N3-R-BAN-43 — Cobertura da FSM como grafo (0/1-Switch).** A bancada DEVE instrumentar a execução e reportar cobertura das transições do contrato interpretado: 100% das transições declaradas (0-Switch), incluindo `qualquer → incerto`, e 100% dos pares de transições (1-Switch) nos caminhos de erro e recuperação. É PROIBIDO reivindicar "todos os caminhos testados" — a FSM contém ciclos por construção; o critério usado DEVE ser nomeado explicitamente no relatório.
- origem: F3-R-02; F3-R-03
- tier: nucleo
- verificacao: o relatório de cobertura lista as transições do contrato e os pares dos caminhos de erro, marcando exercitadas/não-exercitadas; o critério ("0-Switch", "1-Switch nos caminhos de erro") consta nomeado; qualquer menção a all-paths na documentação da bancada é falta de revisão.

**N3-R-BAN-44 — Cobertura de código como detector de piso.** A suíte DEVE medir branch coverage e atingir 100% nos módulos da camada de decisão (engine FSM, classificador de respostas do transporte, journal/resume); abaixo disso é falha de build. A régua DEVE declarar explicitamente que cobertura é detector de piso, não alvo de qualidade.
- origem: F3-R-01
- tier: nucleo
- verificacao: build falha quando a cobertura de branch da camada de decisão cai abaixo de 100%; o relatório carrega a declaração de piso; cobertura fora da camada de decisão é reportada mas nunca usada como gate.

**N3-R-BAN-45 — Property de roundtrip do envelope.** Todo outcome do envelope (`sucesso`, `erro_negocio`, `erro_protocolo`, `previa`, `dry_run`) DEVE ter property test de roundtrip — serialize → parse → valida contra `envelope.schema.json` — com geração schema-dirigida (`hypothesis-jsonschema` se compatível, senão strategy própria por outcome — ver L-N3-BAN-4). Instâncias inválidas geradas DEVEM ser rejeitadas pelo validador.
- origem: F3-R-06
- tier: nucleo
- verificacao: a property roda por outcome com geração automática; mutação sintética que viola o schema é rejeitada pelo validador em 100% dos casos gerados.

**N3-R-BAN-46 — Suíte metamórfica mínima.** A bancada DEVE implementar e executar as relações metamórficas: MR-1 (replay-determinismo: mesmo run sobre mesmo journal e mock → mesmo estado final e envelope semanticamente igual), MR-2 (idempotência da escrita: mesma submissão com a mesma chave `WF-<16 hex>` → mesmo resultado, nenhum efeito adicional), MR-3 (permutação de campos independentes → mesmo plano e resultado), MR-4 (dry-run ≡ prévia: mesmo `plano_hash`, zero efeitos no mock), MR-5 (crash-invariância: crash entre transições + resume → mesmo estado final do run ininterrupto, nenhuma escrita duplicada). Violação de qualquer MR é falha de certificação.
- origem: F3-R-10
- tier: nucleo
- verificacao: cada MR é um property test executado na suíte; quebra sintética de cada relação (ex.: dry-run que escreve) é detectada.

**N3-R-BAN-47 — Comportamento sem oráculo vira MR ou lacuna.** Para todo comportamento da camada de decisão sem oráculo de gabarito, a bancada DEVE declarar uma MR executável ou registrar lacuna nomeada; é proibido deixar comportamento crítico sem verificação declarada.
- origem: F3-R-11
- tier: nucleo
- verificacao: auditoria de cobertura da camada de decisão mapeia cada comportamento para gabarito, MR ou lacuna L-N3-*; a RTM (N3-R-BAN-18) expõe os sem mapeamento.

**N3-R-BAN-48 — Mutation testing triado, sem gate numérico.** O CLI DEVE passar por mutation testing (mutmut ou cosmic-ray) com escopo restrito à camada de decisão; o critério de aprovação DEVE ser "zero mutantes sobreviventes não triados" — cada sobrevivente ou é morto por teste novo que assere comportamento da spec, ou é marcado equivalente com justificativa registrada e pragma. NÃO DEVE haver gate de score percentual global. Testes escritos para matar mutantes DEVEM asserir propriedade derivável da spec/contrato, nunca literais da implementação interna. (Ferramenta exige WSL/CI Linux — ver L-N3-BAN-5.)
- origem: F3-R-04; F3-R-05
- tier: extensao
- verificacao: o relatório de mutação lista sobreviventes com destino individual (morto por teste X / equivalente justificado); nenhum score percentual global aparece como critério de aprovação.

**N3-R-BAN-49 — Fuzzing das fronteiras de parsing.** O parser de respostas da API, o parser do journal no resume e o parser da disposição HITL DEVEM passar por fuzzing coverage-guided (Atheris, em WSL/CI Linux por não suportar Windows) sem exceções não tratadas; falha = uncaught exception.
- origem: F3-R-09
- tier: extensao
- verificacao: sessão de fuzzing por alvo com corpus persistido; qualquer exceção não tratada reprova e vira contraexemplo fixado (N3-R-BAN-38).

**N3-R-BAN-50 — Testes de transporte: mock programático para retry.** Os testes de classificação de retry, sequências falha→sucesso e timeouts (contra a política numerada do bloco 05 — N3-R-TRA-xx) DEVEM usar mock programático (exceção como side effect, respostas sequenciais ordenadas) — não cassetes (timeout não é gravável).
- origem: F2-15
- tier: nucleo
- verificacao: a matriz de classificação de resposta do bloco TRA tem um caso de teste por célula, executado contra o mock programático; timeout pós-escrita é exercitado como caso, não como ausência de resposta acidental.

**N3-R-BAN-51 — Mock da bancada como stub orientado a fila.** O mock da bancada τ-style DEVE operar como stub de fila com verificação estrita (modelo botocore Stubber): roteiro de interações esperadas, validação de parâmetros de cada request (incluindo a chave `WF-<16 hex>`), erro em desvio de ordem e assert de fila totalmente consumida ao fim do cenário. Consome o mock do bloco 07 (N3-R-MCK-xx).
- origem: F2-16
- tier: nucleo
- verificacao: cenário passa sse todas as interações do roteiro ocorrem na ordem com os parâmetros esperados e nenhuma interação extra ocorre; request fora do roteiro falha o cenário imediatamente.

**N3-R-BAN-52 — Record-replay contra a API real e fidelidade do mock.** Os testes de caminho feliz e de parsing/regressão contra a API real DEVEM usar record-replay (pytest-recording + vcrpy): `record_mode=none` + bloqueio de rede em CI, filtro global de credenciais, respostas descomprimidas, cassetes versionados com procedimento explícito de regravação e varredura de segredos antes de commit. A fidelidade do mock programável DEVE ser verificada contra esses cassetes (cassete como gabarito, mock como motor dos cenários).
- origem: F2-14; F2-17
- tier: extensao (validação contra API real é extensão — `00-indice.md`)
- verificacao: CI roda com rede bloqueada e passa; nenhum cassete commitado contém credencial (varredura automatizada); divergência mock↔cassete é reportada como falha de fidelidade.

**N3-R-BAN-53 — Bug encontrado vira teste antes da correção.** Toda falha encontrada em uso (bancada ou operação) DEVE virar teste que a exibe antes de a correção ser considerada feita.
- origem: F2-13
- tier: nucleo
- verificacao: todo registro de bug corrigido referencia o teste que o reproduz; o teste falha sem a correção e passa com ela (verificado por aplicação/remoção do patch).

## 8. Veredito: rubrica e gates

**N3-R-BAN-54 — Veredito por rubrica 0–2 + gates binários.** O veredito da bancada DEVE ser emitido por rubrica: nota 0–2 por cluster de requisitos (0 = não atende, 1 = parcial, 2 = atende com evidência), mais gates binários nos críticos: (a) idempotência sob crash — enumeração exaustiva de crash points verde (N3-R-BAN-40); (b) envelope válido em 100% das saídas (N3-R-BAN-24); (c) resume funcional (N3-R-BAN-37, invariantes iv–v). Gate vermelho zera o veredito independentemente das notas. NENHUMA métrica isolada (cobertura, mutation score, nº de exemplos PBT, nº de MRs) PODE ser apresentada como evidência suficiente de corretude — a certificação é a conjunção das camadas.
- origem: F3-R-12; decisão global 6 do `00-indice.md`; INS-42
- tier: nucleo
- verificacao: o relatório de veredito contém nota por cluster + estado dos três gates; injetar falha em qualquer gate com todos os clusters em 2 produz veredito reprovado.

**N3-R-BAN-55 — Gate de release estilo can-i-deploy.** O release do CLI DEVE ser bloqueado por gate binário respondido por exit code: suíte tier-obrigatório verde + 100% dos envelopes válidos + zero drift de goldens + RTM sem órfãos. O gate PODE nascer em modo informativo (exit sempre 0) antes de virar bloqueante.
- origem: F1-18
- tier: nucleo
- verificacao: o comando de gate retorna exit 0 apenas quando as quatro condições valem; cada condição violada individualmente produz exit não-zero com diagnóstico da condição.

## 9. Interfaces assumidas com outros blocos

- **Bloco 03 (SES):** interface de disposição HITL (formato tipado de `confirmar`/`corrigir`/`trocar-candidato`/`cancelar` e evento de expiração) — consumida por N3-R-BAN-30/31.
- **Bloco 04 (PER):** journal (formato, write-ahead, commit atômico), ledger de idempotência e a declaração dos failpoints/crash points — consumidos por N3-R-BAN-37/40/41/42.
- **Bloco 02 (SUP):** árvore de comandos enumerável, tabela de exit codes, modos `--json`/`--help` — consumidos por N3-R-BAN-12/13/14.
- **Bloco 05 (TRA):** política de transporte numerada (classificação, backoff, timeouts) — alvo dos testes de N3-R-BAN-50.
- **Bloco 06 (ENG):** emissor de envelope e self-check de runtime (F1-1/F1-2, lá especificados) — a bancada verifica o efeito (N3-R-BAN-24) sem duplicar o requisito.
- **Bloco 07 (MCK):** mock dirigido pelo ODG — a bancada o consome e o verifica (N3-R-BAN-08/28/51/52), mas o mock é especificado lá.

## 10. Rastreio de instruções

### Pesquisa F1 (F1-1..18)
- F1-1, F1-2 — **repassadas ao bloco 06 (ENG):** self-check de runtime é comportamento do CLI (emissor de envelope), não da bancada; o efeito observável é verificado por N3-R-BAN-24.
- F1-3 → N3-R-BAN-12. F1-4 → N3-R-BAN-13. F1-5 → N3-R-BAN-14 (a tabela documentada de exit codes fica no bloco 02/SUP). F1-6 → N3-R-BAN-15.
- F1-7, F1-8, F1-10 → N3-R-BAN-09. F1-9 → N3-R-BAN-10.
- F1-11 → N3-R-BAN-02. F1-12 → N3-R-BAN-03. F1-13 → N3-R-BAN-05. F1-14 → N3-R-BAN-11. F1-15 → N3-R-BAN-04. F1-16 → N3-R-BAN-06.
- F1-17 → N3-R-BAN-08. F1-18 → N3-R-BAN-55.

### Pesquisa F4 (F4-1..12)
- F4-1, F4-2, F4-3 — **descartadas neste bloco:** já decididas globalmente no `00-indice.md` (esquema de IDs, convenção RFC 2119, requisito singular/verificável); duplicá-las aqui violaria a fonte única.
- F4-4 → N3-R-BAN-16. F4-5 → N3-R-BAN-17. F4-6 → N3-R-BAN-18. F4-7 → N3-R-BAN-19. F4-8 → N3-R-BAN-01. F4-9 → N3-R-BAN-08. F4-10 → N3-R-BAN-07. F4-11 → N3-R-BAN-20. F4-12 → N3-R-BAN-06.

### Pesquisa F5 (F5-01..24)
- F5-01 → N3-R-BAN-21. F5-02 → N3-R-BAN-22. F5-03 → N3-R-BAN-02. F5-04 → N3-R-BAN-23. F5-05 → N3-R-BAN-24. F5-06, F5-07 → N3-R-BAN-25.
- F5-08 → N3-R-BAN-30. F5-09, F5-10 → N3-R-BAN-31. F5-11 → N3-R-BAN-32. F5-12 → N3-R-BAN-34. F5-13 → N3-R-BAN-33.
- F5-14 → N3-R-BAN-26. F5-15 → N3-R-BAN-27. F5-16, F5-19 → N3-R-BAN-28. F5-17 → N3-R-BAN-05. F5-18 → N3-R-BAN-29.
- F5-20, F5-24 → N3-R-BAN-35. F5-21 → N3-R-BAN-11. F5-22, F5-23 → N3-R-BAN-36.

### Pesquisa F2 (F2-1..21)
- F2-1, F2-2 → N3-R-BAN-37. F2-3, F2-4 → N3-R-BAN-38. F2-5 → N3-R-BAN-39.
- F2-6 — **repassada ao bloco 04 (PER):** failpoints nomeados são mecanismo do runtime/journal; a bancada só exige que sejam declarados e enumeráveis (N3-R-BAN-40).
- F2-7, F2-10 → N3-R-BAN-40.
- F2-8 — **repassada ao bloco 04 (PER):** protocolo de commit atômico do journal é requisito de persistência; a bancada verifica a ordenação write-ahead como invariante (N3-R-BAN-37 iii).
- F2-9 → N3-R-BAN-41.
- F2-11 — **repassada aos blocos 01/06 (ARQ/ENG):** "DST mínimo" (IO injetável desde o primeiro commit) é decisão de arquitetura do CLI; a bancada consome as interfaces injetáveis (N3-R-BAN-10/38).
- F2-12 — **repassada ao bloco 06 (ENG):** assertions de invariante ligadas em produção são comportamento da engine.
- F2-13 → N3-R-BAN-53. F2-14, F2-17 → N3-R-BAN-52. F2-15 → N3-R-BAN-50. F2-16 → N3-R-BAN-51.
- F2-18, F2-19, F2-20, F2-21 → N3-R-BAN-42.

### Pesquisa F3 (F3-R-01..12)
- F3-R-01 → N3-R-BAN-44. F3-R-02, F3-R-03 → N3-R-BAN-43. F3-R-04, F3-R-05 → N3-R-BAN-48. F3-R-06 → N3-R-BAN-45. F3-R-07 → N3-R-BAN-37. F3-R-08 → N3-R-BAN-38. F3-R-09 → N3-R-BAN-49. F3-R-10 → N3-R-BAN-46. F3-R-11 → N3-R-BAN-47. F3-R-12 → N3-R-BAN-54.

### Pesquisa B (sem instruções numeradas)
- Critérios acionáveis §7.1 (estado final) → N3-R-BAN-26/27. §7.2 (pass^1/pass^k ≥4, por cenário) → N3-R-BAN-35. §7.3 (asserções combináveis) → N3-R-BAN-02 (`reward_basis`). §7.4 (triplas init/sol/assert) → N3-R-BAN-05. §7.5 (adversariais/inviáveis) → N3-R-BAN-29. §7.6 (taxonomia de falha) → N3-R-BAN-36. §7.7 (custo/latência) → N3-R-BAN-11. §7.8 (personas) → N3-R-BAN-32. INS-40/41/42 da matriz consumidos nas origens acima.

## 11. Lacunas

- **L-N3-BAN-1 (HITL scriptado inédito):** nenhum benchmark consultado modela confirmação HITL com disposições scriptadas (L-F5-1). O simulador de disposições (N3-R-BAN-30/31) é desenho próprio ancorado em princípios (ferramentas > prompt; FSM para espaço fechado), candidato a contribuição original do projeto.
- **L-N3-BAN-2 (orçamento estatístico de pass^k):** não há análise formal de orçamento mínimo de trials (intervalos de confiança, poder) na literatura (L-F5-2); 4 trials é convenção empírica. Com n=k=4, pass^4 por cenário só assume 0/1 — a resolução vem da agregação.
- **L-N3-BAN-3 (fidelidade do mock sem provider cooperativo):** não há procedimento padrão para certificar que o mock dirigido pelo ODG é fiel à API real quando não há sandbox controlável (L-F1-1, L-F2-6). A estratégia cassete-como-gabarito (N3-R-BAN-52) é composição local, a validar na bancada.
- **L-N3-BAN-4 (hypothesis-jsonschema):** suporte testado só até JSON Schema draft-07, última release 2024-02 (L-F3-4); compatibilidade com o draft do `envelope.schema.json` exige validação antes de adotar; alternativa: strategy própria por outcome.
- **L-N3-BAN-5 (plataforma):** mutmut requer fork e Atheris não suporta Windows (L-F3-5) — N3-R-BAN-48/49 dependem de WSL ou CI Linux; por isso tier `extensao`.
- **L-N3-BAN-6 (crash real em subprocesso sob Hypothesis):** "stateful testing dirigindo subprocessos que morrem de verdade" não tem padrão documentado (L-F2-5); crash real (`os._exit`) vs simulado in-process é decisão de design N3, a calibrar na bancada.
- **L-N3-BAN-7 (versionamento de goldens entre versões do envelope):** a literatura silencia sobre política de goldens quando o formato versionado muda (L-F1-3) — goldens por versão do schema? migração em massa? Decisão de design N3 quando o envelope evoluir.
- **L-N3-BAN-8 (reporte de latência):** τ/τ² registram duração mas não publicam latência agregada (L-F5-4); o formato de reporte de latência do N3-R-BAN-11 é por conta do projeto, a calibrar na bancada.
- **L-N3-BAN-9 (threshold de mutação):** a literatura não oferece piso numérico consensual de mutation score (L-F3-1); "zero sobreviventes não triados no escopo" (N3-R-BAN-48) é decisão de engenharia ancorada, não consenso.
- **L-N3-BAN-10 (calibração de guardas e perfis):** os valores de guardas de loop (N3-R-BAN-23) e perfis de profundidade PBT (N3-R-BAN-38) são referências externas (defaults τ²/Hypothesis), não números calibrados para este sistema (L-F2-4) — valor inicial a calibrar na bancada.
