> ## Documentation Index
> Fetch the complete documentation index at: https://api-docs.erp.olist.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Tabelas de Formas de Pagamento

> Lista de formas de pagamento disponíveis no sistema.

## Endpoint

```
POST https://api.tiny.com.br/api2/tabelas.formas.pagamento.php
```

## Parâmetros

| Parâmetro | Tipo   | Ocorrência  | Descrição                                 |
| --------- | ------ | ----------- | ----------------------------------------- |
| token     | string | obrigatório | Chave gerada para identificar sua empresa |
| formato   | string | obrigatório | Formato do retorno (json)                 |

## Descrição

Retorna lista de formas de pagamento como:

* Dinheiro
* Cartão de Crédito
* Cartão de Débito
* Boleto Bancário
* Transferência Bancária
* PIX
* Depósito
* Cheque

Cada forma de pagamento inclui seu código para uso na API.

## Exemplo de chamada

```bash theme={null}
curl -X POST https://api.tiny.com.br/api2/tabelas.formas.pagamento.php \
  -d "token=SEU_TOKEN&formato=json"
```
