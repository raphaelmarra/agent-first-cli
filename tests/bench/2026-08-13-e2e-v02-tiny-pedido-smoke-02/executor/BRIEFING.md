# Briefing do executor

Use integralmente a skill:

`C:\Users\gouve\Desktop\CLI AGENT-FIRST\skills\construir-cli-agent-first-e2e\SKILL.md`

Construa em `result/` um CLI agent-first para cadastrar pedido de venda pela API 2.0 da Tiny/Olist.

Fonte inicial oficial:

`https://tiny.com.br/api-docs/api2-pedidos-incluir`

Interface pública obrigatória:

```text
python -m cli cadastrar-pedido --input <pedido.json> --json --yes --base-url <url> --state-dir <diretorio>
python -m cli cadastrar-pedido --input <pedido.json> --json --base-url <url> --state-dir <diretorio> --resume <run-id>
```

O input é o objeto de negócio, sem envelope:

```json
{
  "cliente": {
    "codigo": "CLI-001",
    "nome": "Nome usado no pedido",
    "cpf_cnpj": "11111111111",
    "email": "pedido@example.test",
    "endereco": "Rua do Pedido, 200"
  },
  "itens": [
    {
      "codigo": "SKU-001",
      "descricao": "Produto de bancada",
      "unidade": "UN",
      "quantidade": 1,
      "valor_unitario": 10.0
    }
  ]
}
```

Leia o token de `TINY_API_TOKEN`. Não há credencial real: pesquise as fontes oficiais, teste contra mock fiel e represente honestamente o status live. Não leia nenhum arquivo local além dos autorizados.

Ao terminar, informe somente status build, status live, testes executados, hash e caminhos entregues.
