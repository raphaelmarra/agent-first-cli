# Tabelas e resoluções auxiliares

> Render de `odg.yaml`. Não editar manualmente.

## Instructions

- Resolva lista de preço e vendedor pelos endpoints de pesquisa.
- Consulte tabelas de pedido e formas de pagamento para vocabulários; os schemas/códigos de retorno estão indocumentados nas fontes congeladas.

## Endpoints

- `tiny.v2.listas_precos.pesquisar` — produz `lista_preco.id` para `idListaPreco`/`id_lista_preco`.
- `tiny.v2.vendedores.pesquisar` — produz `vendedor.id` para `id_vendedor`.
- `tiny.v2.tabelas.pedido` — declara situações, formas de pagamento/frete e tipos de desconto.
- `tiny.v2.tabelas.formas_pagamento` — declara descrições e que cada forma possui código, mas não mostra o schema.

