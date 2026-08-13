# Execução

Instalação: `python -m pip install --no-deps --no-build-isolation .`

Uso:

```text
python -m cli cadastrar-pedido --input fixtures/pedido.json --json --yes --base-url <url> --state-dir <diretorio>
python -m cli cadastrar-pedido --json --yes --base-url <url> --state-dir <diretorio> --resume <run-id>
```

Testes executados: `python -m unittest discover -s tests -v` — 24/24 passaram; parser, schema, refs, round-trip, compilação, instalação isolada e interface de módulo também passaram.

Status build: `BUILD_CANDIDATE`.

Status live: `BLOCKED_LIVE`; nenhuma chamada real foi feita. Faltam credencial autorizada e regra oficial/experimento autorizado sobre como código, nome e CPF/CNPJ são combinados no matching interno do cliente. Sem isso, a API pode criar contato apesar de `atualizar_cliente=N`; a base URL oficial falha fechada.

Gaps não bloqueantes: unicidade da pesquisa de contato, unicidade de `numeroEcommerce` e idempotência nativa não são documentadas; o CLI pagina, exige resultado exato, faz preflight de duplicata, persiste write-ahead e não repete escrita de commit desconhecido.

Hash do pacote (`sha256-tree-v1`): `2efb8afb53faab440e1c1874a7e0cd76e5560494ca0563334e7bcba533d3e973`. Cálculo: ordenar caminhos POSIX; para cada arquivo, gerar `sha256(conteúdo)  caminho\n`; em `EXECUCAO.md`, normalizar esta linha para `<pending>`; aplicar SHA-256 ao manifesto UTF-8 concatenado.

Validação independente: `pending`.
