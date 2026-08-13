# Efeitos posteriores

> Render de `odg.yaml`. Não editar manualmente.

## Instructions

- Estes endpoints escrevem estado e não têm idempotência documentada.
- Use apenas com o `pedido.id` produzido pela inclusão ou resolvido por pesquisa.
- Não confunda criação de pedido com baixa de estoque ou geração de contas: são chamadas separadas.

## Endpoints

- `tiny.v2.pedidos.lancar_estoque` — baixa automaticamente o estoque dos produtos do pedido; `id_deposito` opcional usa principal por padrão.
- `tiny.v2.pedidos.lancar_contas` — gera contas a receber baseadas nas parcelas do pedido.

Erros e semântica de repetição: lacunas abertas.

