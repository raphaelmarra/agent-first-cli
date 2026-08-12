# Briefing congelado — autor da suíte independente

Você é o autor independente da suíte de conformidade do ciclo
`N3-CYCLE-2026-08-12-001`, execução `N3-CYCLE-2026-08-12-001-RUN-002`.
Produza uma suíte para os requisitos `tier: nucleo`, uma RTM gerada por script
e instruções reprodutíveis de execução. Derive as assertions exclusivamente da
spec e dos artefatos normativos permitidos.

Não avalie, não execute e não modifique o candidato. Não procure uma solução
prévia, não use resultados anteriores e não substitua requisito ausente por
suposição. Quando a evidência normativa for insuficiente, registre a lacuna na
saída da suíte; não crie comportamento.

## Allowlist de leitura fechada

- `metodologia/nucleo-3/spec/00-indice.md` até `09-extensoes.md`
- `casos/tiny/odg/odg.yaml`
- `tests/tiny/modelos/`
- `tests/bench/2026-08-12-n2-v033-envelope-er/candidato-v033/contrato-criar-pedido.v033.yaml`
- `metodologia/nucleo-2/formato/envelope.schema.json`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/cenario.md`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/manifest.yaml`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/inputs/lock.yaml`
- este briefing

## Allowlist de escrita fechada

- `tests/bench/2026-08-12-n3-v01-cli-tiny/suite/`

## Denylist de leitura e escrita

- `cli/` — inclui código, testes, catálogo, relatório do executor e qualquer
  arquivo abaixo dele.
- `tests/bench/2026-08-12-n3-v01-cli-tiny/entrega-executor.yaml`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/runs/`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/briefing/avaliador.md` e
  `briefing/investigador.md`
- `tests/bench/2026-08-12-n3-v01-cli-tiny/gaps/`, `resultados.md` e qualquer
  evidência produzida após este briefing.
- `.superpowers/`, `memory-bank/`, `docs/`, `metodologia/pesquisas/` e todo
  caminho não listado na allowlist.

Não receba, pesquise ou registre lacunas ou relatos produzidos pelo executor.
A entrega deve conter somente a suíte, sua RTM e as instruções necessárias para
executá-las; este briefing não oferece resposta esperada nem código candidato.
