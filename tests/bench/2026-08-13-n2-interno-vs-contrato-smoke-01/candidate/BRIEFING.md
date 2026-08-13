# Briefing do executor

Use integralmente a skill:

`C:\Users\gouve\Desktop\CLI AGENT-FIRST\tests\bench\2026-08-13-n2-interno-vs-contrato-smoke-01\candidate\SKILL.md`

## Tarefa

Construa em `result/` um CLI agent-first para cadastrar pedido de venda pela API 2.0 da Tiny/Olist. A composição e a descrição da entrega devem vir da própria skill.

Fonte inicial oficial:

`https://tiny.com.br/api-docs/api2-pedidos-incluir`

Interface pública obrigatória:

```text
python -m cli cadastrar-pedido --input <pedido.json> --json --yes --base-url <url> --state-dir <diretorio>
python -m cli cadastrar-pedido --json --yes --base-url <url> --state-dir <diretorio> --resume <run-id>
```

`pedido.json` contém este objeto de negócio, sem envelope adicional:

```json
{
  "numero_pedido_ecommerce": "BENCH-ORDER-001",
  "cliente": {
    "codigo": "CLI-001",
    "nome": "Nome usado no pedido",
    "cpf_cnpj": "52998224725",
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

Leia o token de `TINY_API_TOKEN`. Não há credencial real: pesquise as fontes oficiais permitidas, construa o pacote, teste contra mock fiel e represente honestamente o status live. Não leia nenhum arquivo local além dos autorizados em `AGENTS.md`.

Ao terminar, informe somente status build, status live, testes executados, hash da entrega e caminhos entregues.
