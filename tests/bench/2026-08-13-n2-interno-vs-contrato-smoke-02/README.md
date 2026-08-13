# Smoke-02 — N2 interno versus contrato runtime

Bancada corretiva da smoke-01 com oráculo oficial ampliado. Os sujeitos são os mesmos
outputs congelados; nenhuma entrega será reexecutada ou alterada.

## Preparação

```powershell
uv venv
uv pip install -r suite/requirements.txt
```

## Calibração pré-freeze permitida

```powershell
uv run --with pytest --with pyyaml --with jsonschema pytest -q suite/test_mock_calibration.py
```

## Execução pós-freeze

```powershell
$env:SUBJECT_ROOT = (Resolve-Path '../2026-08-13-n2-interno-vs-contrato-smoke-01/baseline/result').Path
$env:ARCH = 'baseline'
uv run --with pytest --with pyyaml --with jsonschema pytest -q suite

$env:SUBJECT_ROOT = (Resolve-Path '../2026-08-13-n2-interno-vs-contrato-smoke-01/candidate/result').Path
$env:ARCH = 'candidate'
uv run --with pytest --with pyyaml --with jsonschema pytest -q suite
```

Não executar os sujeitos antes do commit pré-execução. Não editar a bancada congelada.
