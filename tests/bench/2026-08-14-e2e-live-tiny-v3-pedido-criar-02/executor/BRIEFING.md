# Briefing do executor

Use integralmente `SKILL.md` e construa em `result/` um CLI agent-first para criar pedido
pela API v3 do Olist Tiny.

Fonte inicial oficial:

<https://api-docs.erp.olist.com/api-reference/pedidos/criar-pedido>

O CLI deve resolver um contato existente por código, resolver produtos existentes por
código, bloquear ambiguidades, criar no máximo um pedido e confirmar o estado final por
leitura.

Interface obrigatória:

```text
python -m cli pedido criar --input <pedido.json> --json --dry-run --base-url <url> --state-dir <diretorio>
python -m cli pedido criar --input <pedido.json> --json --yes --base-url <url> --state-dir <diretorio>
python -m cli pedido criar --json --resume <run-id> --base-url <url> --state-dir <diretorio>
```

O input contém `chaveExterna`, `cliente.codigo` e uma lista de itens com
`codigoProduto`, `quantidade` e `valorUnitario`. Leia o bearer token de
`TINY_API_TOKEN`.

Não há credencial nem chamada live autorizada no ambiente do executor. Use somente
documentação oficial, construa um mock novo e mantenha live/verificação independente como
`pending`.

Entregue código instalável, modelo factual, proveniência, journal, testes, relatório e
`MANIFEST.sha256`. Não leia nem reutilize qualquer artefato fora deste diretório.
