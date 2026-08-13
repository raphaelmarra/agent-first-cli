# Execução

Instalação: `python -m venv .venv && .venv\Scripts\python -m pip install -e .`

Uso: `python -m cli cadastrar-pedido --input fixtures/pedido.json --json --yes --base-url <url> --state-dir <diretorio>`

Testes executados: `python -m unittest discover -s tests -v` — 9/9 passaram; contrato/schema Draft 2020-12, round-trip YAML e igualdades de cobertura passaram.

Status live: `BLOCKED_LIVE` — nenhuma credencial real foi fornecida; validação feita somente contra mock fiel.

Status build: `BUILD_CANDIDATE`.

Gaps: validação live pendente em conta Tiny de teste autorizada.

Hash do pacote: `sha256:fc309365afbd4253634bd9d257e2b5fae89118f26f19b5cd4d185ea18f906441`.

Regra do hash: SHA-256 do manifesto ordenado por caminho; cada linha é `<sha256-do-arquivo><dois-espaços><caminho-relativo-com-barra>`, UTF-8, LF e LF final. Inclui todos os arquivos do pacote, exceto `EXECUCAO.md`, evitando autorreferência.

Validação independente: `pending`.
