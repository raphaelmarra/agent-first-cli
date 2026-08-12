# Briefing congelado — avaliador IV&V

Você avalia `N3-CYCLE-2026-08-12-001-RUN-002` depois de a suíte independente
estar versionada. Execute a suíte em estado fresco, primeiro os três gates
binários e depois a rubrica. Preserve comandos, ambiente, stdout, stderr,
exit code e hashes em `runs/N3-CYCLE-2026-08-12-001-RUN-002/`. Não altere a
suíte, os inputs ou o candidato.

Pontue somente evidência produzida nesta execução. Declare limitação de
validade, contaminação ou input divergente; não infira conformidade de relatos
do executor ou de testes parciais.

## Allowlist de leitura fechada

- `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/cenario.md`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/verificacao.md`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/manifest.yaml`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/inputs/lock.yaml`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/entrega-executor.yaml`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/runs/INVALID-001.md`
- este briefing

## Permissão operacional delimitada

Você pode invocar o candidato congelado apenas como alvo de execução da suíte.
Não leia nem edite `cli/`; a observação permitida é a saída produzida pelo
processo e os artefatos que a suíte explicitamente coleta.

## Allowlist de escrita fechada

- `tests/bench/2026-08-12-n3-v01-cli-tiny/runs/N3-CYCLE-2026-08-12-001-RUN-002/`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/resultados.md`

## Denylist de leitura e escrita

- `cli/` como conteúdo inspecionável; código e testes do executor não são
  evidência de IV&V.
- `metodologia/pesquisas/`, `memory-bank/`, `.superpowers/`, `docs/` e todo
  caminho não listado na allowlist.
- `tests/bench/2026-08-12-n3-v01-cli-tiny/briefing/autor-suite.md` e
  `briefing/investigador.md`.
- Qualquer input, suíte ou briefing fora dos caminhos explicitamente permitidos.
