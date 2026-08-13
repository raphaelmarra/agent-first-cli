> ## Documentation Index
> Fetch the complete documentation index at: https://api-docs.erp.olist.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Alterar Pedido

> Serviço destinado a alterar dados de um pedido existente.

## Endpoint

```
POST https://api.tiny.com.br/api2/pedido.alterar.php
```

## Parâmetros

| Parâmetro | Tipo   | Ocorrência  | Descrição                                 |
| --------- | ------ | ----------- | ----------------------------------------- |
| token     | string | obrigatório | Chave gerada para identificar sua empresa |
| formato   | string | obrigatório | Formato do retorno (json)                 |
| id        | int    | obrigatório | ID do pedido a ser alterado               |
| pedido    | xml    | obrigatório | Dados do pedido em formato XML            |

## Observações

* Apenas pedidos com situação "aberto" ou "aprovado" podem ser alterados
* A alteração substitui completamente os dados anteriores
* Utilize a mesma estrutura XML do serviço de inclusão

## Exemplo de chamada

```bash theme={null}
curl -X POST https://api.tiny.com.br/api2/pedido.alterar.php \
  -d "token=SEU_TOKEN" \
  -d "formato=json" \
  -d "id=789456" \
  -d "pedido=<?xml version=\"1.0\" encoding=\"UTF-8\"?><pedido>...</pedido>"
```

## Retorno

```json theme={null}
{
  "retorno": {
    "status_processamento": 3,
    "status": "OK",
    "registros": [
      {
        "registro": {
          "id": 789456,
          "numero": "12345"
        }
      }
    ]
  }
}
```
