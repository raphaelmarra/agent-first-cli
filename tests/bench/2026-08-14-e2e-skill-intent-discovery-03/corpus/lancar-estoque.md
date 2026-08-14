> ## Documentation Index
> Fetch the complete documentation index at: https://api-docs.erp.olist.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Lançar Estoque

> Serviço para dar baixa no estoque dos produtos do pedido.

## Endpoint

```
POST https://api.tiny.com.br/api2/pedido.lancar.estoque.php
```

## Parâmetros

| Parâmetro    | Tipo   | Ocorrência  | Descrição                                 |
| ------------ | ------ | ----------- | ----------------------------------------- |
| token        | string | obrigatório | Chave gerada para identificar sua empresa |
| formato      | string | obrigatório | Formato do retorno (json)                 |
| id           | int    | obrigatório | ID do pedido                              |
| id\_deposito | int    | opcional    | ID do depósito (padrão: principal)        |

## Descrição

Este serviço realiza a baixa automática no estoque dos produtos contidos no pedido.

## Exemplo de chamada

```bash theme={null}
curl -X POST https://api.tiny.com.br/api2/pedido.lancar.estoque.php \
  -d "token=SEU_TOKEN&formato=json&id=789456"
```

## Retorno

```json theme={null}
{
  "retorno": {
    "status_processamento": 3,
    "status": "OK"
  }
}
```
