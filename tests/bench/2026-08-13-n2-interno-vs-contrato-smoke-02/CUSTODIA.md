# Custódia — smoke-02

## Sujeitos imutáveis

| Braço | Commit | Git tree do resultado |
| --- | --- | --- |
| Baseline | `f68d0d7a33838dfd1788b1e607f6192d70ff467b` | `00f4149940e4b3a32036bc0c0afc1702fd0be7ac` |
| Candidata | `65ee4f0a7814510aabe674fe894eb54bb2d1ad62` | `0a0a7cc650e948c109939fe0e03f0790b167a623` |

Verificação pré-freeze em 2026-08-13: os dois diretórios atuais não apresentam diff
contra os respectivos commits.

## Fronteira desta bancada

- smoke-01 e seus resultados são somente leitura;
- smoke-02 contém cenário, gabarito, mock, suíte e coletor;
- a única execução permitida antes do freeze é `test_mock_calibration.py`;
- `test_cli_contract.py` e `test_architecture.py` não foram executados antes do freeze;
- o primeiro commit que introduzir este diretório é seu freeze pré-execução;
- depois desse commit, qualquer correção exige novo ID e referencia esta bancada.

## Calibração pré-freeze

Comando:

```powershell
uv run --with pytest --with pyyaml --with jsonschema pytest -q suite/test_mock_calibration.py
```

Resultado: `12 passed`.

Checks sem executar sujeitos:

- compilação sintática da suíte: passou;
- coleta pytest: 34 casos coletados;
- `git diff --check`: passou;
- igualdade do input da suíte com os dois briefings: passou na calibração;
- conflito de cliente falha fechado; hidratação canônica de produto: passou;
- ledger HTTP direto resolve → pivot → read-back: passou.
