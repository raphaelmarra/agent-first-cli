# Produtos e estoque

> Render de `odg.yaml`. Não editar manualmente.

## Instructions

- Resolva o item por pesquisa e use `id`/`codigo` como chaves.
- Obtenha unidade e preço documentados; se houver lista de preço, aplique-a na pesquisa.
- Consulte estoque por `produto.id`; a fonte não define como calcular disponibilidade efetiva com `saldoReservado`.

## Endpoints

- `tiny.v2.produtos.pesquisar` — `POST /api2/produtos.pesquisa.php`; produz ID, código, nome, preço e unidade.
- `tiny.v2.produtos.obter` — `POST /api2/produto.obter.php`; carrega produto completo por ID.
- `tiny.v2.estoque.obter` — `POST /api2/produto.obter.estoque.php`; papel nativo documentado como consulta/validação de estoque.

## Optional

Produtos pai e variações têm semântica própria na resposta; a regra de escolha para pedido não é documentada.

