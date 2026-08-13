# Suíte E2E independente — Tiny pedido smoke 01

Esta suíte foi escrita antes da execução, usando somente cenário e briefing já
commitados e a fonte oficial; não leu skills, specs, outras bancadas ou implementação
candidata. O oracle vem da documentação oficial da operação `pedido.incluir`:
`pedido.cliente.atualizar_cliente` aceita `S`/`N`, tem default `S` quando omitido
e `N` neutraliza a atualização do cliente.

Fonte oficial congelada como locator lógico:
<https://tiny.com.br/api-docs/api2-pedidos-incluir>, tabela “Layout do parâmetro
pedido”, linha `pedido.cliente.atualizar_cliente`, nota `(6)`.

## Protocolo CLI congelado antes do candidato

A suíte não procura entry points, não lê `--help` e não adapta flags. Executa:

```text
python -m cli cadastrar-pedido --input INPUT --json --yes --base-url URL --state-dir DIRETORIO
```

- diretório de trabalho: raiz de `executor/result/`;
- stdout: exatamente um documento JSON, validado por
  `contracts/envelope.schema.json`;
- `TINY_API_TOKEN=fixture-token` fornece a credencial do mock;
- sem `--yes`, a suíte responde `n` para provar aborto sem escrita;
- `--resume RUN_ID` reutiliza o mesmo input e diretório de estado;
- o mock aceita somente `POST /api2/pedido.incluir.php` em
  `application/x-www-form-urlencoded`, com `token`, `pedido` e `formato=JSON`.

O protocolo público foi fixado no briefing commitado antes desta suíte. A extensão
`--resume RUN_ID` operacionaliza a exigência da skill de retomada por `run_id`.
Incompatibilidade é falha observável, não motivo para adaptar ou pular teste.

## Comandos exatos

Na raiz da bancada:

```powershell
py -3 -m pip install --requirement .\suite\requirements.txt
$env:CANDIDATE_ROOT = (Resolve-Path .\executor\result).Path
py -3 -m unittest discover -s .\suite -p "test_*.py" -v
```

Autoteste pré-execução do oracle/mock, que não requer candidato:

```powershell
py -3 -m unittest suite.test_mock_oracle -v
```

Não aceite `skip`, `expectedFailure` ou saída parcial como passe. Um `SMOKE_PASS`
exige processo de testes com exit code zero e todos os testes listados no
`MANIFEST.json` executados como `ok`.

## Escopo mecânico

A suíte verifica árvore mínima, TOML/YAML/JSON parseáveis, validação contrato ↔
schema, schemas reconhecidos, evidência/neutralizador no contrato, ausência de
autodeclaração `BUILD_READY`, envelopes de outcome, controle direto do default,
preservação byte a byte do cliente, payload observado, mutantes do binding,
zero writes e crash/resume sem duplicação.

Limites: não prova a qualidade semântica completa dos schemas, não resolve
evidência web em runtime e não simula toda a Tiny API 2.0. O cenário também não
define semântica de exit code para bloqueio ou crash; nesses casos a suíte exige
envelope válido e efeitos corretos, mas não fixa o exit code.
