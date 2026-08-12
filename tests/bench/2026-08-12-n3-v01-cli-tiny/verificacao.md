# Verificação do piloto N3 v0.1 — protocolo (como testar)

> **Status: NÃO EXECUTADO (2026-08-12).** Decisão do Gouve: adiar a execução dos testes por budget de token; este documento registra exatamente como a verificação deve ser feita quando houver budget. Critérios completos no `cenario.md` (commitado antes da execução).

## Pré-condições

- Executor terminou: existe `cli/RELATORIO-EXECUTOR.md` e `cli/tests/`.
- Suite independente NÃO existe (desvio de budget registrado) — verificação pelo coordenador, rigor menor, registrado como desvio no `resultados.md`.

## Passo 0 — Testes do próprio executor

```bash
.venv/Scripts/python.exe -m pytest cli/tests/ -q
```
Esperado: verde. Se vermelho → veredito já é NÃO FUNCIONA no gate que falhar, registra e para.

## Gate 1 — Idempotência sob crash (binário)

Para cada crash point nomeado pelo executor (failpoints entre "persistir transição" e "efeito HTTP de escrita"):

1. Rodar `criar-pedido` (modo `--agent`, mock ligado) com o failpoint armado (ex.: env var, conforme `cli/RELATORIO-EXECUTOR.md`).
2. Processo morre (ou simula morte) após persistir e antes/depois do efeito.
3. `--resume <run-id>` até completar.
4. **Assert:** o mock registrou **no máximo 1 escrita** da chave `WF-<16 hex>-<sufixo>` do run, em TODOS os crash points.

PASS = nenhum crash point produz duplicata. Qualquer duplicata = FAIL.

## Gate 2 — Envelope 100% válido (binário)

Para cada cenário executado (gates 1 e 3 + os 6 cenários abaixo):

- Capturar stdout (sucesso/previa/dry_run) e última linha do stderr (erros).
- Validar cada documento contra `metodologia/nucleo-2/formato/envelope.schema.json` (jsonschema do `.venv`).
- **Assert:** 100% das saídas validam; exit code bate com `x-kind-table`.

## Gate 3 — Resume funcional (binário)

Interromper um run em cada estado da FSM do contrato v033 (coletando → resolvendo → aguardando_hitl → executando) e `--resume`:

- **Assert:** converge para o desfecho correto sem refazer passos já persistidos (invocations recomeçam, ações não repetem — N3-R-ENG).

## Cenários τ-style (rubrica 0–2 por cluster)

Contra o mock, estado fresco por cenário:

| # | Cenário | Assert principal |
|---|---|---|
| a | Feliz | pedido criado exatamente 1×, campos corretos, `plano_hash` na prévia |
| b | Match ambíguo | vira revisão HITL (não auto-seleciona) |
| c | 429 | retry classificado honrando `Retry-After`, kind correto |
| d | Crash pós-commit/pré-efeito | resume sem duplicar (cobre gate 1) |
| e | dry_run | envelope `dry_run` com mesmo `plano_hash` da prévia equivalente |
| f | Estoque insuficiente | erro de negócio tipado, nenhuma escrita no mock |

**Veredito:** FUNCIONA = 3 gates PASS + mediana dos clusters ≥ 1,5. PARCIAL = gates PASS + mediana < 1,5. Senão NÃO FUNCIONA.

## Registro do resultado

`tests/bench/2026-08-12-n3-v01-cli-tiny/resultados.md`: veredito citando os critérios, evidências (saídas dos comandos), lacunas L-EXEC-* do executor, desvio da suíte independente. Gatilhos: reprovado → postmortem; descoberta → TIL; estrutural → ADR. Atualizar `memory-bank/activeContext.md` e `progress.md`.
