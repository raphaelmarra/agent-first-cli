<!-- GERADO DE odg.yaml; NÃO EDITAR À MÃO -->
# Pedidos

## Incluir pedido

`POST /pedido.incluir.php` — risco `write`; idempotência `unknown`; papel nativo `null`.

Envelope externo: `token=<token>&pedido=<JSON serializado>&formato=JSON`. O JSON concreto oficial está em `../evidencias/exemplo-pedido.json`. A fonte não mostra o request completo com esse JSON escapado; a chamada oficial usa `<pedido>...</pedido>`, registrado como GAP-011.

Mínimo estrutural documentado: `pedido.cliente.nome`, ao menos um item com `descricao`, `unidade`, `quantidade` e `valor_unitario`, além de `token`, `pedido` e `formato`. A documentação marca `pedido.itens[]` e `item` como obrigatórios.

Constraints relevantes:

- `id_ecommerce` requer `numero_pedido_ecommerce` para ser considerado.
- `id_vendedor` prevalece sobre `nome_vendedor`; `id_ecommerce` prevalece sobre `ecommerce`.
- Marcador requer ao menos `id` ou `descricao`.
- Se `intermediador` existe, `nome` e `cnpj` são obrigatórios.

Efeitos colaterais: cliente ausente pode ser incluído; marcador e intermediador ausentes podem ser criados. Confiança 0,5 até validação dinâmica.

Retorno útil: `retorno.registros[].registro.id` e `.numero`. Status de processamento 1–4 e códigos de erro vêm da tabela oficial.

## Consultas de controle

- `POST /pedidos.pesquisa.php`: consulta pedidos e aceita `numeroEcommerce`; candidata a preflight, sem garantia documental de deduplicação.
- `POST /pedido.obter.php`: obtém pedido por `id`, consumindo o ID produzido pela inclusão.

## Divergência preservada

`frete_por_conta`: a tabela do campo lista `R` e `D`; o exemplo JSON oficial usa `E`. Nenhuma variante foi escolhida.
