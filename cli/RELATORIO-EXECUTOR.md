# RELATÓRIO DO EXECUTOR — Núcleo do CLI agent-first (bancada v0)

> Executor isolado, contexto zero. Escopo: SOMENTE requisitos `tier: nucleo` do
> vertical slice `criar-pedido`, conforme `metodologia/nucleo-3/spec/` (blocos 00–08).
> Data: 2026-08-12. Resultado: **46 testes, 46 passed** (`../.venv/Scripts/python.exe -m pytest cli/tests/ -q`).

## Como rodar

```bash
# da raiz do repo
.venv/Scripts/python.exe -m pytest cli/tests/ -q          # suíte completa (subprocessos + mock local)
PYTHONPATH=cli AF_TOKEN=<tok> AF_BASE_URL=http://127.0.0.1:<porta>/ \
  .venv/Scripts/python.exe -m agentfirst --json criar-pedido --cliente "Nome" --item produto=SKU,quantidade=2
PYTHONPATH=cli .venv/Scripts/python.exe -m agentfirst --help
```

Pacotes novos: **nenhum** (stdlib + `pyyaml` + `jsonschema`, já no `.venv`). Todo HTTP vai ao mock local (thread, `ThreadingHTTPServer` em 127.0.0.1) — nunca rede real.

## Arquitetura entregue (`cli/agentfirst/`)

| Módulo | Componente (N3-R-ARQ-03) |
|---|---|
| `surface.py` | parser de entrada: argv→chamada estruturada, slot→flag, validação pré-rede |
| `engine.py` | controlador FSM + planner + scorer ER + executor `retentar_com` (único detentor do estado) |
| `transport.py` | transporte: classifica, não decide |
| `journal.py` | journal JSONL append-only + lock + reducer puro de replay + ledger |
| `emitter.py` | emissor de envelope: único ponto de escrita em stdout/stderr, validação compilada 1× |
| `ports.py` | relógio/RNG/IdGen/HTTP injetáveis (N3-R-ARQ-08) |
| `config.py` | credenciais/config (env/arquivo/stdin; nunca flag) |
| `artifacts.py` | carga e validação dos artefatos (contrato, ODG, catálogo, schema) |
| `failpoints.py` | failpoints nomeados por env var com `os._exit` |
| `mock/server.py` | mock dirigido pelo catálogo (fixtures em disco, ids sequenciais, dedup, fault injection, log de requests) |
| `catalog/tiny-v2.catalog.yaml` | **artefato de dados** derivado dos modelos N1 (ver L-EXEC-1) |

## Mapa requisito → implementação (núcleo)

| Req | Onde | Teste |
|---|---|---|
| ARQ-01/02 (runtime, engine única) | engine/surface sem identificador do caso (audit estático) | `TestContratoSintetico` (2º contrato, tarefa `cadastrar-contato`, E2E sem mudança de código + auditoria estática) |
| ARQ-03/04 (componentes, ponto único de escrita) | módulos acima; só `emitter.py` e `main.py`(help) escrevem | meta-testes de canal em `TestGateEnvelopeValido` |
| ARQ-05/06 (determinismo, tabelas como dados) | exit codes/retryable lidos da `x-kind-table` do schema em runtime (`emitter.exit_code`) | `test_roteamento_canais` |
| ARQ-08 / TRA-08 / ENG-17 (injeção) | `ports.py` | `TestTransporte` (relógio/RNG/HTTP fakes) |
| ARQ-09 (validação pré-rede) | `surface.parse_item` + `_fase_coleta` | `test_item_mal_formado`, `test_erros_validam` (zero requests no mock) |
| ARQ-10 / ENG-02 (validação no load) | `artifacts.load_*`, `_validar_fsm`, `validar_referencias` | `TestCargaDeArtefatos` (3 mutações) |
| ARQ-12 (leitor tolerante/emissor restrito) | replay ignora eventos desconhecidos; gate de emissão | `test_mutante_barrado`, `test_campo_desconhecido...` |
| ARQ-14 (observabilidade) | evento `transicao` por transição (de/guarda/para) | inspecionado nos testes de crash |
| SUP-01..03 (comando de negócio, slot→flag, coleções) | `surface.py` | `test_help_100_por_cento`, `test_slot_gerado_por_cli_sem_flag`, `test_item_mal_formado` |
| SUP-04/05/06/07 (`--json`, canais, não-interativo, erro tipado, exit codes) | `emitter.py`, `surface.detectar_nao_interativo`, `_fase_coleta` | `TestGateEnvelopeValido`, `test_quantidade_ausente_confirmation_required` (retentativa idêntica = mesmo erro) |
| SUP-08 (`--dry-run`) | `_emitir_dry_run` | `test_dry_run_zero_escrita` |
| SUP-09/10 (help, meta-testes) | `help_raiz/help_folha` + meta-teste | `test_help_100_por_cento` (cruzamento parser×help via flags computadas) |
| SES-01..03 (run-id, `--resume`, estados de sessão) | `journal.py`, `main.py` | `TestGateResumeQualquerEstado` |
| SES-04/05 (prévia freeze, disposições) | `_loop`, `_processar_disposicao` | `test_cancelar_aborta_sem_escrita`, `test_trocar_candidato` |
| SES-06/07/08 (`plano_hash`) | `calc_plano_hash`, confirmar recalcula e compara | `TestPlanoHash`, `test_corrigir_reemite_previa_hash_novo`, `test_previa_stale_recusada` |
| SES-09 (resume atravessa gate) | freeze sem processo vivo + retomada | `test_resume_de_aguardando_disposicao` |
| SES-10 (`--yes` por banda) | bypass só do gate único, com plano hasheado registrado | `test_yes_bypass_registra_aprovacao` |
| SES-12/13 (HITL scriptado, expiração do orquestrador) | `--disposicao`/`--set`/`--slot`/`--candidato`; teste muta journal | `test_previa_stale_recusada` |
| PER-01..05 (JSONL, checkpoint, localização, write-ahead, chave por escrita) | `journal.py` (`chave_escrita = WF-<16hex>-<passo>`) | `TestGateIdempotenciaSobCrash` |
| PER-06/07/09 (lock, não-terminais intocáveis, identidade do contrato) | `Journal.adquirir_lock`, `retomar` | `TestLockEInvariantes`, `test_contrato_divergente_recusa_resume` |
| PER-10 / ENG-19 (failpoints) | `failpoints.py` (+ `AFC_FAILPOINT_EVENTO` p/ enumerar) | crashes em `after_journal_commit`/`efeito` |
| PER-11/12 (invariantes, assertions em produção) | `_transitar` + validação na reidratação | `test_journal_corrompido_aborta` |
| PER-13 (reducer puro) | `journal.replay` | `test_replay_deterministico` |
| TRA-01..07 | `transport.py` | `TestTransporte` (8 casos: tabela, backoff full jitter, Retry-After 2 sintaxes + clamp, pré-envio comprovável, 429 em escrita) |
| TRA-10/11 | FakeHttp programático; `ResultadoTransporte` | idem |
| ENG-03/18 (evento sem aresta = internal; invariantes) | `_transitar` | `test_journal_corrompido_aborta` |
| ENG-04/05/06 (guardas, vazia×inconclusiva, eventos) | `_recuperar_escrita` (`nao_modelada` → `busca_inconclusiva` → HITL) | fluxos apply_then_drop/timeout |
| ENG-07/08/09/10 (incerto, resume, ledger, chave) | `_recuperar_escrita`, `_executar_escrita` | gates de crash (chave bit-idêntica, ≤1 efeito) |
| ENG-11/12 (scorer conservador, vetos, variação) | `_score`, `_resolver_variacao` | `test_trocar_candidato`, ramo cadastro |
| ENG-13/14 (mapa_erros, retentar_com) | `_classificar_mapa`, `_erro_de_negocio`, `_aplicar_retentar_com` | `TestMapaErros` (polissemia cod 30, placeholder→needs_confirmation, estoque E2E) |
| ENG-15/16 (gate do emissor, roteamento) | `emitter.py` | `TestGateEmissor` |
| ENG-20 (registro p/ replay/cobertura) | eventos `transicao` | `test_replay_deterministico` |
| CFG-01..05 | `config.py` (env `AF_TOKEN`/`AF_BASE_URL`/`AF_STATE_DIR`, arquivo, stdin) | `test_auth_ausente`, `test_redaction_canario` |
| MCK-01..06 | `mock/server.py` + catálogo | toda a suíte (fixtures frescas, determinismo, faults, log read/write, redaction) |

## Decisões onde a spec era ambígua (D-EXEC)

1. **D-EXEC-1 — catálogo derivado como artefato de dados.** `casos/tiny/odg/odg.yaml` é tiny-**v3** (OpenAPI, 197 nós) e estrutural; o contrato v033 e os modelos são tiny-**v2** (`*.php` form-encoded). A interseção é vazia. O CLI carrega/valida o ODG estruturalmente (ARQ-10) e consome endpoints/constraints/erros de `cli/agentfirst/catalog/tiny-v2.catalog.yaml`, derivado dos modelos com proveniência por entrada. Na arquitetura-alvo esse catálogo é emitido pelo pipeline N1 (odg enriquecido). Cobre L-N3-MCK-3.
2. **D-EXEC-2 — plano de resolução por vocabulário estrutural.** O contrato não declara bindings executáveis; a engine deriva tudo de papéis: slot raiz (1º informable obrigatório escalar com `resolucao`), coleção (`<prefixo>[].*`), cadastro (2º endpoint de resolucao), herança por campo homônimo, roles do catálogo (`query/id/blocking_key/slot_ref/chave_run`).
3. **D-EXEC-3 — `regra_falha` como mini-expressão.** Slot `derivavel` com `regra_falha` no formato "campo < subcampo" é parseado (ex.: `saldo < quantidade`). Demais prosa não é interpretada.
4. **D-EXEC-4 — payload do pivot a partir de `payload_pivot.exemplo`** (dado do contrato) + `pivot_campo`/`pivot_campos`; placeholders `…`/`0` preenchidos ou omitidos; `WF-<16 hex>` substituído pela chave do run; itens replicados; parcela única com total calculado (Σ qtd×valor).
5. **D-EXEC-5 — preço: `preco_promocional` se ≠ 0 senão `preco`** (D-3 do contrato); `descricao` ← `nome` do cadastro; budget de correção concreto **2** (contrato diz "2–3" — L-N3-ENG-5).
6. **D-EXEC-6 — sufixo da chave por escrita: `-<passo>`** (ex.: `WF-…-P8`) — L-N3-PER-2/L-N3-ENG-3.
7. **D-EXEC-7 — gramática das disposições:** `--disposicao confirmar|cancelar [--motivo m]`; `corrigir --set campo=valor`; `trocar-candidato --slot <slot> --candidato <id|codigo>` (L-N3-SES-2).
8. **D-EXEC-8 — flag da coleção:** singularização `itens`→`--item` (`ns`→`m`); slot `<p>.nome` → `--<p>` (L-N3-SUP-1/2).
9. **D-EXEC-9 — erros estruturais de sessão:** run inexistente/inválido → `usage` (2); run não-pendente → `conflict` (7, `sessao.RUN_NAO_PENDENTE`); contrato divergente no resume → `usage` (2) com details; `cancelar` emite `ok` com `dados.status=abortado`.
10. **D-EXEC-10 — crash uniforme pós-intenção:** qualquer escrita `pendente`/`incerta` no resume passa por `busca_conteudo` (cobre `after_journal_commit` e `after_http_send` com o mesmo caminho); `busca_vazia` → reenvio com a mesma chave (dedup do mock como backstop).
11. **D-EXEC-11 — envelope de erro tipado de confirmação:** `confirmation_required` não existe no enum de `erro_protocolo` (schema v0.2) → emitido como `erro_negocio` (`coleta.SLOT_REQUESTABLE_PENDENTE`), kind `confirmation_required`, exit 8.
12. **D-EXEC-12 — fallback de listas/vendedores não é automático** (slot permanece omitido e declarado); sugestão por histórico só quando o domínio do slot tem endpoint de pesquisa no catálogo.

## Lacunas da spec encontradas (L-EXEC)

- **L-EXEC-1 (insumo crítico):** `odg.yaml` é tiny-v3; contrato/modelos são tiny-v2. O "mock dirigido pelo ODG" (MCK-01) é impossível contra este arquivo para os endpoints do slice — resolvido via catálogo derivado (D-EXEC-1). Ação: N1 precisa produzir o odg enriquecido da v2.
- **L-EXEC-2 (formato N2):** o contrato não declara bindings executáveis de parâmetros por passo nem mapeamento slot→param; a engine usa convenções estruturais (D-EXEC-2/3/4). Candidato a vNext do formato.
- **L-EXEC-3 (grafia de ids):** contrato usa `obter_estoque`/`formas_pagamento` (underscore) e modelos `obter-estoque`/`formas-pagamento` (hífen). Engine resolve tolerante; o formato deveria lintar.
- **L-EXEC-4 (schema):** `erro_protocolo.kind` não inclui `confirmation_required` embora a `x-kind-table` o defina — força uso de `erro_negocio` para o erro tipado de N3-R-SUP-06 (D-EXEC-11).
- **L-EXEC-5 (spec SUP-06 × SUP-03):** quantidade ausente é `confirmation_required` (8) mas subcampo mal formado é `usage` (2) — a fronteira "ausente × mal formado" não está explícita; adotado: ausência de requestable não é erro de parse.
- **L-EXEC-6 (verificação ARQ-03):** "ferramenta de arquitetura em CI" para grafo acíclico não foi instituída (nenhuma ferramenta indicada; `.venv` só tem pytest/jsonschema) — fronteiras garantidas por desenho + auditoria estática caseira.

## Fora de escopo (não implementado)

- Extensões do bloco 09 e tiers `extensao` (SUP-11/12, SES-14, PER-08, CFG-06, TRA-09, BAN-15/33/34/48/49/52).
- P10/P11 (`lancar-estoque`/`lancar-contas`): `pivot_proprio`/`gate_proprio` — extensões opcionais do próprio contrato; o ramo `busca_inconclusiva` está implementado, mas o slice não os executa.
- Bloco 08 (BAN) como suíte independente completa (RTM por script, Hypothesis stateful, goldens, harness τ-style, rubrica): o executor entregou a suíte de `cli/tests/` cobrindo os 3 gates + superfície + transporte + engine; a conformidade IV&V formal é passo posterior da bancada.
- Modo TTY humano (render da prévia + prompt): o slice roda não-interativo (pipes) — detecção implementada, render TTY é mínimo.
