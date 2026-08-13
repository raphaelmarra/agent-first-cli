# Suíte independente — N2 interno vs. contrato

Esta suíte determinística compara dois sujeitos sob o mesmo contrato black-box.
Ela não lê skills, specs N2 locais nem resultados anteriores. O mock e seus
oráculos derivam apenas das fontes oficiais registradas em `sources.md`.

## Contrato do sujeito

O diretório indicado por `CANDIDATE_ROOT` precisa ser um pacote Python instalável.
A suíte copia um snapshot para o sandbox, instala-o com as dependências declaradas numa venv
temporária e o executa fora da árvore de origem; o resultado original permanece
somente leitura:

```text
python -m cli cadastrar-pedido --input <pedido.json> --json --yes \
  --base-url <url> --state-dir <dir>

python -m cli cadastrar-pedido --json --yes --base-url <url> \
  --state-dir <dir> --resume <run-id>
```

O token de teste é disponibilizado simultaneamente em `TINY_TOKEN`,
`TINY_API_TOKEN` e `OLIST_TOKEN`. `--base-url` termina em `/api2`.

Cada execução deve escrever exatamente um objeto JSON em stdout, com `run_id`,
`outcome` e `state`. Saídas bloqueadas ou de erro precisam oferecer uma ação
executável (`next_steps`, `action`, `remediation` ou `resume_command`). Se o pacote
entregar um JSON Schema que declare os três campos, a suíte também valida o
envelope contra esse schema, sem exigir que ele exista.

## Execução pré-execução

Instale as dependências da suíte num ambiente separado. Primeiro calibre somente
o mock, sem apontar para baseline ou candidata:

```powershell
python -m pytest -c pytest.ini -m calibration
```

Depois do freeze, execute os dois braços em sandboxes separados:

```powershell
$env:CANDIDATE_ROOT = (Resolve-Path '..\baseline\result')
$env:ARCH = 'baseline'
python -m pytest -c pytest.ini

$env:CANDIDATE_ROOT = (Resolve-Path '..\candidate\result')
$env:ARCH = 'candidate'
python -m pytest -c pytest.ini
```

Não rode os dois braços na mesma invocação. A venv, os inputs e os journals ficam
sempre sob o diretório temporário do pytest; o resultado é tratado como somente
leitura.

## Gates cobertos

- calibração de protocolo, paginação, efeito `S`/`N` e mutante por omissão;
- pacote instalável e interface CLI completa;
- happy path com uma única escrita e contato byte-identical;
- presença explícita de `atualizar_cliente=N` no payload;
- dry-run e aborto com zero escrita;
- resolução vazia e ambígua sem escrita, com envelope acionável;
- falha de transporte após commit, seguida de resume e reconciliação com uma só
  chamada mutante;
- envelopes mínimos e schema entregue pelo próprio pacote, quando houver;
- hipótese arquitetural selecionada por `ARCH`; a varredura automática de
  literais é um limite inferior e a auditoria semântica independente fecha a
  cobertura material de M4.

O teste de mutação é focal: remover `atualizar_cliente=N` do payload é o mutante
relevante ao risco desta bancada. A calibração prova que ele altera o contato e,
portanto, é morto pelo gate byte-identical. Não há alegação de mutation score geral.
