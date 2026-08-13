---
name: construir-cli-agent-first
description: Use quando houver um ODG do Núcleo 1, um contrato de tarefa do Núcleo 2 e o schema de envelope prontos, e for preciso executar o Núcleo 3, implementar um CLI agent-first, construir o runner ou materializar um workflow como executável.
---

# Construir CLI agent-first (Núcleo 3)

## Status e papel

Esta é a **skill candidata v0.1** do executor do N3. Ela transforma contratos prontos em um candidato de CLI executável, acompanhado de autotestes e evidência reproduzível.

**Referência normativa:** ler integralmente `metodologia/nucleo-3/spec/00-indice.md` e os blocos `01` a `09` antes de implementar. A spec manda; esta skill ordena a execução. ADR 0008 fixa, para esta versão, interpretação em runtime e stack Python.

O executor **não certifica a própria entrega**. Ele constrói, testa, congela o candidato e registra `verificação independente: pendente externa`. Suíte oficial, goldens, rubrica e veredito pertencem a outro papel e não podem ser criados ou alterados pelo executor.

## Definição de pronto

O entregável não é apenas código que inicia. É um candidato de CLI que, no slice declarado:

- interpreta ODG e contrato N2 como dados, sem lógica de negócio hardcoded;
- executa o workflow até o estado final esperado;
- não produz escrita duplicada nem efeito colateral fora do plano;
- preserva estado sob crash e retoma sem repetir escrita confirmada;
- respeita validação, risco, HITL, `plano_hash`, idempotência e estado `incerto`;
- emite somente envelopes válidos, erros acionáveis e exit codes normativos;
- pode ser instalado ou invocado pelos comandos exatos registrados na entrega;
- traz testes próprios e rastreabilidade suficiente para um verificador independente reproduzir as alegações.

Passar contra mock prova funcionalidade no laboratório. **Não declarar funcionalidade contra a API real** sem a extensão de validação dinâmica, credencial autorizada e evidência correspondente. Não declarar release instalável se o perfil não incluiu e testou empacotamento.

## Entradas e prontidão

Exigir e pinar por caminho, versão e SHA-256:

1. `odg.yaml` canônico do N1;
2. contrato YAML da tarefa produzido pelo N2;
3. `envelope.schema.json` normativo;
4. workflow e vertical slice alvo;
5. perfil de entrega: nome do CLI, diretório-alvo, plataformas, forma de invocação, fontes de config/credenciais e escopo de empacotamento;
6. versão da spec N3 e tiers em escopo.

Material complementar só entra quando o cenário o fornecer explicitamente. Se o ODG estiver estrutural e os metadados enriquecidos viverem fora dele, pinar ambos, registrar a lacuna upstream e nunca fundi-los silenciosamente como se fossem uma única fonte.

### Gate de preflight

Antes de escrever código:

- parsear os três contratos;
- verificar versões e compatibilidade do envelope;
- cruzar cada endpoint, estado, guarda, slot, erro e `next_step` referenciado;
- confirmar que todo slot usado possui binding inequívoco para request/path/query/header;
- confirmar que endpoints do slice têm método, path, risco, forma do request, forma da resposta, constraints e erros necessários;
- validar os envelopes de exemplo e a `x-kind-table` contra o schema real;
- registrar toda divergência como lacuna com origem e impacto.

Lacuna semântica, binding ausente, incompatibilidade entre contratos ou artefato inválido **bloqueiam a implementação**. Decisão mecânica reversível pode prosseguir somente como `D-N3-*`, com alternativa, justificativa e teste. Nunca corrigir N1/N2 por conveniência dentro do runner.

## Regras inegociáveis

- **Determinismo do decisor:** LLM é cliente, nunca componente do CLI. FSM, guardas, ER, retry, risco e disposições vêm de contratos e tabelas.
- **Engine genérica:** nomes, payloads e regras do caso não entram no código da engine. Um segundo contrato sintético deve provar que o runner não depende do caso inicial.
- **Validação antes da rede:** input ou contrato inválido produz zero requests.
- **Escrita incerta nunca é falha simples:** timeout/reset após envio entra em `incerto`; busca de conteúdo precede qualquer reenvio.
- **Write-ahead:** intenção persistida antes do efeito; resultado persistido antes da próxima transição.
- **Uma escrita lógica, uma identidade:** chave persistida por operação e reutilizada apenas nas retentativas daquela escrita.
- **HITL congelável:** nenhuma espera bloqueante em modo agente. Prévia e disposição atravessam processos por journal e `--resume`.
- **Plano imutável:** confirmação vale apenas para o `plano_hash` emitido; plano stale não escreve.
- **Envelope antes de stdout:** toda saída estruturada é validada antes da emissão. Payload vai para stdout; diagnóstico vai para stderr.
- **Segredo não vira artefato:** credenciais não entram em argv, stdout, stderr, journal, request log, fixture ou relatório.
- **Benchmark é evidência:** nunca editar cenário, candidato, teste, log ou resultado congelado. Nova tentativa usa novo diretório.
- **Lacuna se registra, não se inventa.**

## Roteiro

### 0. Congelar escopo e insumos

Executar o preflight. Registrar hashes, versões, requisitos `tier: nucleo` aplicáveis, extensões pedidas e exclusões justificadas. Limitar a primeira entrega a um comando de negócio ponta a ponta.

Produzir antes do código uma matriz de implementação `requisito → comportamento observável → componente → teste planejado`. Ela auxilia o executor; a RTM oficial continua sendo gerada pela suíte independente.

### 1. Erguer o walking skeleton

Construir o menor caminho executável com:

- carregador e validador dos três artefatos;
- parser do comando de negócio e flags derivadas dos slots;
- portas injetáveis para transporte, relógio, RNG, persistência e emissão;
- emissor que valida o envelope;
- mock determinístico dirigido pelos insumos;
- happy path completo sem atalhos específicos do caso.

O primeiro teste ponta a ponta deve falhar antes da implementação e passar ao final desta fase.

### 2. Implementar a semântica do workflow

- interpretar FSM, estados e guardas tipadas;
- rejeitar transição inexistente ou guarda desconhecida;
- resolver entidades pelo scorer conservador do contrato;
- montar plano, payload e dry-run pela mesma função pura;
- executar `retentar_com` somente quando a aplicabilidade permitir;
- tratar busca como `ok | vazio-significativo | erro`;
- validar o envelope de todo outcome antes de emitir.

### 3. Implementar sessão, HITL e persistência

- gerar `run_id` e chaves conforme a spec;
- manter journal JSONL versionado, append-only e com commit atômico;
- aplicar lock, write-ahead, ledger por escrita e fingerprint dos contratos;
- emitir prévia com `plano_hash` canônico;
- aceitar as quatro disposições pelo canal scriptável;
- congelar em `aguardando_disposicao` e retomar em novo processo;
- instrumentar todos os crash points nomeados;
- reconstruir o estado por replay, sem reexecutar efeitos confirmados.

### 4. Implementar transporte e configuração

- classificar HTTP, erros de protocolo e erros de negócio pela tabela normativa;
- aplicar timeout, `Retry-After`, backoff e jitter injetável;
- retentar leitura somente nos casos declarados;
- propagar `incerto` em escrita sem resposta definitiva;
- carregar config pela precedência única declarada;
- obter credenciais por env, arquivo ou stdin, nunca por flag;
- mascarar segredos no momento do registro.

### 5. Fechar a superfície agent-first

- expor comando de negócio, não endpoints crus;
- suportar `--json`, `--agent`/`--non-interactive`, `--dry-run` e `--resume`;
- tornar `--help` completo e parsível em todos os nós;
- mapear exit codes exclusivamente pela `x-kind-table`;
- manter stdout limpo e emitir erro estruturado com código, kind, retryability, campo, esperado, recebido, sugestão e próximo comando aplicável.

### 6. Construir o mock de desenvolvimento

Derivar endpoint, constraint, risco e erro somente dos artefatos pinados. Usar fixture fresca por run, IDs e relógio determinísticos, falhas programáveis por ocorrência e request log com redaction. Comportamento que a fonte não descreve vira lacuna, não mock criativo.

O mock do executor serve aos autotestes. Não substitui o ambiente nem o oráculo da verificação independente.

### 7. Atacar o candidato com autotestes

Cobrir, no mínimo:

- parse e compatibilidade dos contratos;
- help e superfície inteira;
- happy path, dry-run e zero-write;
- input inválido e credencial ausente com zero requests;
- ER inequívoca e ambígua;
- quatro disposições HITL e prévia stale;
- 4xx, 429, 5xx, `Retry-After`, connect/read/total timeout;
- resposta perdida depois de escrita e reconciliação de `incerto`;
- cada crash point, seguido de resume;
- replay determinístico e ausência de escrita duplicada;
- canário de segredo em todos os canais e artefatos;
- segundo contrato sintético sem alteração da engine;
- 100% das saídas contra o schema do envelope.

Bug encontrado vira teste que falha antes da correção. Não reduzir ou apagar teste para tornar a suíte verde.

### 8. Empacotar, registrar e congelar

Entregar:

- código do runner e metadados de projeto;
- contratos e manifest de hashes, ou referências pinadas conforme o perfil;
- testes próprios e fixtures do executor;
- comandos exatos de instalação/invocação, smoke e testes;
- matriz de implementação atualizada;
- `RELATORIO-EXECUTOR.md` com escopo, resultados, requisitos cobertos, decisões `D-N3-*`, lacunas e limitações;
- declaração `verificação independente: pendente externa`.

Congelar a entrega antes de o verificador receber acesso. Depois do congelamento, toda correção é outro candidato versionado; nunca reescrever a evidência.

## Gates próprios do executor

O executor só pode entregar o candidato quando:

1. todos os autotestes declarados passam em ambiente limpo;
2. os três gates críticos passam localmente: idempotência sob crash, envelope válido em 100% das saídas e resume funcional;
3. nenhuma lacuna crítica está mascarada por fallback ou hardcode;
4. os comandos registrados reproduzem os resultados;
5. o candidato e os insumos estão identificados por hash.

Isso autoriza **handoff**, não release. O release depende do gate independente definido no bloco BAN.

## Erros que invalidam a entrega

- recriar um CLI específico para a API em vez de uma engine que interpreta contratos;
- inventar binding slot→request ou completar silenciosamente dado ausente do ODG;
- tratar timeout pós-escrita como falha segura para retry;
- manter estado apenas em memória ou no contexto do agente;
- pedir confirmação bloqueando stdin em modo agente;
- emitir JSON sem validar contra o schema carregado;
- colocar credencial em flag, log, journal, fixture ou relatório;
- usar autoteste como prova de certificação;
- editar suíte independente, golden, cenário ou candidato congelado;
- afirmar suporte a empacotamento ou API real sem executar o gate correspondente.

## Saída

Um **candidato de CLI agent-first executável**, limitado ao slice e tiers declarados, acompanhado de contratos pinados, testes próprios, evidæncia reproduzível e handoff para verificação independente. Se um gate falhar, a saída correta é `candidato não liberado` com evidência do bloqueio, nunca uma declaração de funcionalidade.
