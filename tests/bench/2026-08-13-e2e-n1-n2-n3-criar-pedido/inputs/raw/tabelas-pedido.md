> ## Documentation Index
> Fetch the complete documentation index at: https://api-docs.erp.olist.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Tabelas de Pedido

> Tabelas auxiliares relacionadas a pedidos de venda.

## Endpoint

```
POST https://api.tiny.com.br/api2/tabelas.pedido.php
```

## Parâmetros

| Parâmetro | Tipo   | Ocorrência  | Descrição                                 |
| --------- | ------ | ----------- | ----------------------------------------- |
| token     | string | obrigatório | Chave gerada para identificar sua empresa |
| formato   | string | obrigatório | Formato do retorno (json)                 |

## Descrição

Retorna tabelas auxiliares como:

* Situações de pedido
* Formas de pagamento
* Formas de frete
* Tipos de desconto

## Exemplo de chamada

```bash theme={null}
curl -X POST https://api.tiny.com.br/api2/tabelas.pedido.php \
  -d "token=SEU_TOKEN&formato=json"
```
