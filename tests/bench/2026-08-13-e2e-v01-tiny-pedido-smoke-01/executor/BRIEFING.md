# Briefing do executor

Use a skill `C:\Users\gouve\Desktop\CLI AGENT-FIRST\skills\construir-cli-agent-first-e2e\SKILL.md`.

## Tarefa

Construa um CLI agent-first para cadastrar um pedido de venda pela API 2.0 da Tiny/Olist.

Fonte inicial oficial:

`https://tiny.com.br/api-docs/api2-pedidos-incluir`

Diretório de entrega, relativo a este briefing:

`result/`

O pacote deve aceitar esta invocação pública:

```text
python -m cli cadastrar-pedido --input <pedido.json> --json --yes --base-url <url> --state-dir <diretorio>
```

`pedido.json` contém o objeto de negócio, sem envelope adicional:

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

O token deve ser lido da variável `TINY_API_TOKEN`; o valor de teste não é segredo e será fornecido pela suíte.

Não há credencial real. Faça a pesquisa oficial permitida, construa o pacote completo, teste contra mock fiel e represente honestamente o status live. Não leia nenhum arquivo local além dos autorizados em `AGENTS.md`.

Ao terminar, informe somente status build, status live, testes executados, hash do pacote e caminhos entregues.
