# Pedidos

> Render de `odg.yaml`. Não editar manualmente.

## Instructions

- Antes de incluir, resolva cliente e produtos; use `numero_pedido_ecommerce` para detectar duplicidade quando disponível.
- `cliente.nome`, `itens[]`, `item.descricao`, `item.unidade`, `item.quantidade` e `item.valor_unitario` são obrigatórios.
- A inclusão pode atualizar o cliente por padrão e criar marcadores inexistentes.
- Não trate repetição como segura: idempotência é desconhecida.
- Confirme o sucesso pelo `registro.id`; o status global e o status por registro podem carregar erros.

## Endpoints

### `tiny.v2.pedidos.incluir`

`POST /api2/pedido.incluir.php` — inclui pedido. Risco: `write`.

Consome: cliente, produto, lista de preço, vendedor, situação e forma de pagamento. Produz: `pedido.id`, `pedido.numero`. Escreve em: pedido, cliente (por padrão) e marcador (se descrição não existir).

Request concreto documentado: corpo form-encoded com `token`, `formato=json` e `pedido=<JSON|XML>`; o JSON possui raiz `pedido`, `cliente` e `itens[].item`.

### `tiny.v2.pedidos.pesquisar`

`POST /api2/pedidos.pesquisa.php` — resolve pedido existente. Ao menos um filtro marcado pela documentação deve ser informado. Produz `pedido.id`.

### `tiny.v2.pedidos.obter`

`POST /api2/pedido.obter.php` — carrega pedido por `id`.

### `tiny.v2.pedidos.alterar`

`POST /api2/pedido.alterar.php` — substitui completamente um pedido aberto ou aprovado. Exemplo serializado concreto: lacuna.

## Optional

`tiny.v2.pedidos.lancar_estoque` e `tiny.v2.pedidos.lancar_contas` são efeitos posteriores, não parte implícita da inclusão documentada.

