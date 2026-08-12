# INVALID-001 — tentativas de retomada sem veredito

- **Ciclo:** `N3-CYCLE-2026-08-12-001`
- **Data/hora:** 2026-08-12, durante a retomada; horários exatos não foram
  preservados.
- **Classificação:** execução inválida, sem veredito de conformidade.

## Evidência preservada

| Ordem aproximada | Comando ou escopo | Resultado conhecido |
| --- | --- | --- |
| 1 | `PYTHONDONTWRITEBYTECODE=1 .venv/Scripts/python.exe -m pytest cli/tests/ -q` | timeout de 120 s; exit 124. |
| 2 | diagnóstico `PYTHONDONTWRITEBYTECODE=1 .venv/Scripts/python.exe -m pytest cli/tests/ -vv -x` | timeout de 60 s; exit 124. |
| 3 | coleta de testes (`--collect-only`) | 46 testes coletados em 0,15 s. |
| 4 | subconjunto emissor/hash | 4 testes passaram. |
| 5 | subconjunto transporte | 8 testes passaram. |
| 6 | demais tentativas | interrompidas ou em timeout; sem resultado integral preservado. |

Os seletores exatos dos subconjuntos 4 e 5 e os timestamps de cada tentativa
não foram preservados. Eles não são reconstruídos nesta nota.

## Consequência

Coleta e subconjuntos verdes não substituem execução integral nem IV&V. Os
timeouts e interrupções impedem qualquer veredito sobre a conformidade do
candidato. A próxima execução válida deve partir do lock, da suíte independente
e do ambiente declarados no manifesto, gerando artefatos em um diretório de run
novo.
