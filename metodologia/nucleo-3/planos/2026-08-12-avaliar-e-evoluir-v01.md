# Avaliação e evolução causal do N3 v0.1 — plano de implementação

> **Status:** superseded em 2026-08-12 por `2026-08-12-replicar-v01-kiss.md`. O plano tentou materializar infraestrutura de IV&V antes de repetir o experimento básico. Preservado como histórico; não executar.

> **Para agentes executores:** SUB-SKILL OBRIGATÓRIA: usar `subagent-driven-development`. Cada papel isolado recebe somente os inputs declarados na tarefa. O coordenador revisa artefatos e evidências entre tarefas.

**Objetivo:** Avaliar de forma independente a implementação `criar-pedido` produzida pelo N3 v0.1, confirmar e investigar seus gaps e, somente se a evidência exigir, produzir e testar uma versão candidata do N3.

**Arquitetura:** O ciclo usa um pacote de bancada versionado como ledger de proveniência. Implementação, suíte e investigações são produzidas por papéis isolados; o coordenador controla os gates sequenciais e liga requisito, teste, execução, gap, causa, hipótese e versão por IDs estáveis.

**Stack:** Git, Markdown/YAML/JSON, Python 3.11 do `.venv`, pytest, jsonschema, SHA-256 e agentes isolados.

## Restrições globais

- Versão sob teste: N3 v0.1, commit da spec `f6a1c0d26653b3e1c91690eede758104a25cf41e`.
- Workflow: `criar-pedido`, contrato N2 v0.3.3 no commit `0d4f57bba373dd05f3ecfa1d230d227e54ff9eb4`.
- Modelo N1: `casos/tiny/odg/odg.yaml` no commit `0d4f57bba373dd05f3ecfa1d230d227e54ff9eb4` e metadados `tests/tiny/modelos/` no commit `f346bab0c43019f3a14a2a1c16f412fb9367b552`.
- Envelope: v0.2 no commit `f012602ef6338881e15af37796179125515a5c7b`.
- Cenário pré-execução: commit `36bfb10fce037c35cda50ee8bc5e4ad129547c37`.
- A implementação atual em `cli/` é evidência congelada: não corrigir, formatar ou completar.
- Etapas são sequenciais; somente investigações do mesmo conjunto de gaps podem ocorrer em paralelo.
- Nenhuma promoção sem nova bancada comparável.

---

### Task 1: Congelar a entrega bruta do executor

**Arquivos:**

- Preservar: `cli/agentfirst/**/*.py`
- Preservar: `cli/agentfirst/catalog/tiny-v2.catalog.yaml`
- Preservar: `cli/tests/*.py`
- Preservar: `cli/RELATORIO-EXECUTOR.md`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/entrega-executor.yaml`

**Produz:** commit imutável do candidato e seu hash de árvore.

- [ ] Remover somente caches Python derivados (`cli/**/__pycache__/`), após listar os alvos exatos.
- [ ] Calcular SHA-256 de todos os arquivos restantes de `cli/`, ordenados por caminho.
- [ ] Escrever `entrega-executor.yaml` com `cycle_id`, data, commit base, lista de arquivos, hashes, relatório declarado e observação de que nenhum arquivo foi alterado.
- [ ] Rodar `git diff -- cli/` e confirmar que a entrega é integralmente nova, sem sobreposição com arquivos versionados.
- [ ] Commitar apenas `cli/` e `entrega-executor.yaml`:

```powershell
rtk git add -- cli tests/bench/2026-08-12-n3-v01-cli-tiny/entrega-executor.yaml
rtk git commit -m "test(bench): congela entrega bruta do executor N3 v0.1"
```

### Task 2: Materializar a cadeia de custódia da avaliação

**Arquivos:**

- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/manifest.yaml`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/inputs/lock.yaml`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/briefing/autor-suite.md`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/briefing/avaliador.md`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/briefing/investigador.md`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/runs/INVALID-001.md`

**Produz:** pacote pinado antes da IV&V.

- [ ] Declarar `cycle_id: N3-CYCLE-2026-08-12-001` e `evaluation_run_id: N3-CYCLE-2026-08-12-001-RUN-002`.
- [ ] Registrar no manifesto versões/commits do N1, N2, N3, envelope, candidato, suíte ainda `pending`, Python, dependências, sistema, timezone e critérios do `cenario.md`.
- [ ] Registrar no lock cada input com caminho, commit e SHA-256.
- [ ] Escrever briefings exatos, incluindo listas fechadas de caminhos permitidos e proibidos por papel.
- [ ] Registrar `INVALID-001`: tentativas de pytest de retomada, timestamps aproximados, comandos, timeouts/abort e razão para ausência de veredito.
- [ ] Validar que nenhum briefing contém resposta esperada, código do candidato ou achados `L-EXEC-*` quando destinado ao autor da suíte.
- [ ] Commitar antes de despachar o autor da suíte:

```powershell
rtk git add -- tests/bench/2026-08-12-n3-v01-cli-tiny
rtk git commit -m "test(bench): fixa cadeia de custodia da avaliacao N3 v0.1"
```

### Task 3: Autor independente cria a suíte de conformidade

**Papel:** subagente novo, contexto limpo, autor de suíte.

**Pode ler:** somente os caminhos enumerados em `briefing/autor-suite.md`.

**Não pode ler:** `cli/`, `cli/tests/`, `cli/RELATORIO-EXECUTOR.md`, resultados e gaps do executor.

**Arquivos:**

- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/meta-schema.json`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/report.schema.json`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/scenarios/*.yaml`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/goldens/*`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/harness/*.py`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/tests/*.py`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/rtm.yaml`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/RELATORIO-AUTOR.md`

**Produz:** suíte derivada da spec, sem conhecimento da implementação.

- [ ] Despachar o subagente com o conteúdo exato de `briefing/autor-suite.md`.
- [ ] Exigir relatório de todos os caminhos lidos e comandos executados.
- [ ] Cobrir todos os requisitos `tier: nucleo` aplicáveis ao slice ou registrar, requisito a requisito, por que não é exercitável neste ciclo.
- [ ] Implementar primeiro a autoverificação: schemas, init/sol, oráculos literais, RTM bidirecional e independência de cenários.
- [ ] Implementar os três gates binários e os seis cenários τ-style congelados no `cenario.md`.
- [ ] Proibir importação de módulos sob `cli/` nos testes da suíte; interação apenas pela interface do processo e estado observável do mock.
- [ ] Encerrar o subagente após a entrega, sem pedir correções baseadas no candidato.

### Task 4: Revisar e congelar a suíte sem executar o candidato

**Arquivos:**

- Modificar: `tests/bench/2026-08-12-n3-v01-cli-tiny/manifest.yaml`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/revisao-coordenador.md`

**Produz:** versão independente e pinada da suíte.

- [ ] Conferir o relatório de acessos do autor e procurar referências proibidas a `cli/`.
- [ ] Rodar apenas meta-testes e testes init/sol que não iniciem o candidato.
- [ ] Confirmar que os oráculos são literais e não derivados da saída do CLI.
- [ ] Gerar a RTM e falhar se houver requisito/teste órfão no escopo declarado.
- [ ] Registrar qualquer ambiguidade da spec sem adaptar a suíte ao comportamento presumido do candidato.
- [ ] Commitar a suíte e inserir seu commit no manifesto:

```powershell
rtk git add -- tests/bench/2026-08-12-n3-v01-cli-tiny/suite tests/bench/2026-08-12-n3-v01-cli-tiny/manifest.yaml
rtk git commit -m "test(bench): adiciona suite independente do N3 v0.1"
```

### Task 5: Executar a avaliação limpa do candidato congelado

**Arquivos:**

- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/runs/N3-CYCLE-2026-08-12-001-RUN-002/*`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/resultados-brutos.json`

**Produz:** evidência integral, sem interpretação causal.

- [ ] Verificar e encerrar apenas processos órfãos identificados como pertencentes às tentativas inválidas anteriores.
- [ ] Criar estado temporário fresco dentro do diretório do run.
- [ ] Executar a autoverificação da suíte e capturar comando, stdout, stderr, exit code e duração.
- [ ] Executar o candidato uma única vez pela suíte completa pinada, com timeout declarado por cenário.
- [ ] Preservar journals, request logs, envelopes e estado final do mock.
- [ ] Validar o relatório bruto contra `report.schema.json`.
- [ ] Repetir somente quando o próprio cenário exige repetição determinística; tentativa extra recebe novo run-id.
- [ ] Commitar toda evidência bruta antes da análise:

```powershell
rtk git add -- tests/bench/2026-08-12-n3-v01-cli-tiny/runs tests/bench/2026-08-12-n3-v01-cli-tiny/resultados-brutos.json
rtk git commit -m "test(bench): registra execucao independente do N3 v0.1"
```

### Task 6: Emitir o veredito e confirmar gaps

**Arquivos:**

- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/resultados.md`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/gaps/<gap-id>/registro.yaml`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/gaps/<gap-id>/reproducao.md`
- Criar: `tests/bench/2026-08-12-n3-v01-cli-tiny/gaps/<gap-id>/evidencias/*`

**Produz:** veredito do v0.1 e conjunto de gaps confirmados.

- [ ] Computar os gates antes da mediana dos clusters.
- [ ] Aplicar exatamente `FUNCIONA`, `FUNCIONA PARCIALMENTE` ou `NÃO FUNCIONA` conforme `cenario.md`.
- [ ] Comparar falhas observadas com `L-EXEC-*`, sem aceitar o autorrelato como prova.
- [ ] Para cada falha, reproduzir isoladamente e registrar esperado, observado, requisito, teste, hashes e dono provisório.
- [ ] Registrar falsos positivos e divergências da suíte separadamente.
- [ ] Commitar veredito e reproduções mínimas.

### Task 7: Investigar causalmente cada gap confirmado

**Papel:** um subagente investigador novo por gap; gaps independentes podem rodar em paralelo somente nesta tarefa.

**Arquivos por gap:**

- Criar: `gaps/<gap-id>/rca.md`
- Criar: `gaps/<gap-id>/matriz-evidencias.yaml`
- Criar: `gaps/<gap-id>/decisao.md`

**Produz:** causa confirmada/refutada/inconclusiva e atribuição de dono.

- [ ] Despachar cada investigador com o briefing congelado e apenas o registro/evidências do seu gap.
- [ ] Exigir reprodução mínima, árvore de falhas, 5 Whys, causas concorrentes e hipóteses falsificáveis.
- [ ] Exigir ao menos uma tentativa de refutação/contrafactual por causa aceita.
- [ ] Classificar o dono final como N1, N2, N3, suíte, infraestrutura ou executor.
- [ ] Fazer revisão cruzada independente das RCAs antes de aceitar causas.
- [ ] Commitar RCAs e decisões sem alterar spec, skill ou candidato.

### Task 8: Aplicar correção trivial ou pesquisar correção não trivial

**Arquivos:**

- Criar por gap não trivial: `gaps/<gap-id>/pesquisa.md`
- Criar: `hipoteses/<hypothesis-id>.md`
- Modificar somente o dono normativo determinado pela RCA.

**Produz:** hipótese única de melhoria, ou decisão de não mudar o N3.

- [ ] Aplicar os cinco critérios de trivialidade do protocolo; registrar cada resposta como verdadeiro/falso.
- [ ] Se trivial, alterar uma única instrução/valor na próxima candidata e criar teste de regressão antes da mudança.
- [ ] Se não trivial, pesquisar em frentes independentes métodos científicos, padrões de mercado, frameworks e engenharia reversa.
- [ ] Citar fontes primárias, comparar ao menos duas alternativas e a opção de não mudar.
- [ ] Formular uma hipótese com mecanismo, métrica de ganho material e regressões proibidas.
- [ ] Se o dono não for N3, atualizar o backlog/núcleo correto e não fabricar uma versão N3.

### Task 9: Versionar spec e skill candidatas

**Skills obrigatórias se uma skill N3 for criada ou alterada:** `skill-creator` e `writing-skills`.

**Arquivos condicionais:**

- Modificar: `metodologia/nucleo-3/spec/*.md`
- Criar ou modificar: `skills/<skill-n3>/SKILL.md`
- Criar: `tests/bench/<novo-ciclo>/diff-semantico.md`
- Criar ADR novo se houver decisão arquitetural.

**Produz:** `N3-v0.2-candidato.1` ou o próximo número derivado da natureza da mudança.

- [ ] Atualizar a referência normativa primeiro.
- [ ] Refletir todas e somente as novas obrigações na skill executável.
- [ ] Gerar diff requisito por requisito ligado às hipóteses.
- [ ] Auditar coerência, coesão, links e rastreabilidade.
- [ ] Commitar a candidata sem promovê-la a oficial.

### Task 10: Rodar a bancada comparativa e decidir promoção

**Arquivos:**

- Criar: `tests/bench/<novo-ciclo>/cenario.md`
- Criar: `tests/bench/<novo-ciclo>/manifest.yaml`
- Criar: `tests/bench/<novo-ciclo>/resultados.md`
- Atualizar após veredito: `memory-bank/activeContext.md`, `memory-bank/progress.md` e documentos de governança aplicáveis.

**Produz:** promoção, rejeição ou reinício causal.

- [ ] Commitar cenário, manifesto, rubrica e thresholds antes da nova execução.
- [ ] Manter tudo igual entre v0.1 e candidata salvo a hipótese declarada.
- [ ] Usar novo executor isolado e preservar sua entrega bruta.
- [ ] Aplicar a mesma suíte pinada; mudanças inevitáveis na suíte invalidam comparação causal até justificadas.
- [ ] Se melhorar materialmente, remover o sufixo candidato e promover a versão.
- [ ] Se empatar, registrar hipótese não demonstrada e manter a versão anterior.
- [ ] Se regredir, registrar a regressão como gap e retornar à Tarefa 6.
- [ ] Se contaminado, declarar o braço inválido e refazer sem interpretar os scores.
- [ ] Atualizar memória, progresso, ADR/TIL/postmortem e ponteiros no mesmo commit do fechamento.

## Gate de saída do plano

O plano termina somente quando houver uma cadeia verificável:

```text
N3 v0.1 pinado
→ candidato congelado
→ suíte independente pinada
→ execução integral
→ veredito
→ gaps confirmados
→ RCAs revisadas
→ hipótese versionada (se necessária)
→ nova bancada
→ promoção/rejeição/regressão registrada
```

Se a avaliação do v0.1 não produzir gap confirmado atribuível ao N3, não haverá v0.2 por inércia; o próximo ciclo deve ampliar a cobertura com outro workflow/endpoint.
