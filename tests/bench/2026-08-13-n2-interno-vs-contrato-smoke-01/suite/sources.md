# Fontes normativas do mock Tiny/Olist

Consulta realizada em 2026-08-13. A suíte usa somente a documentação oficial
da API 2.0 publicada pela Tiny/Olist.

| Comportamento modelado | Fonte oficial |
|---|---|
| Pesquisa de contatos, `pagina` padrão 1, 100 registros por página e retorno `pagina`/`numero_paginas` | https://tiny.com.br/api-docs/api2-contatos-pesquisar |
| Obtenção de contato por `id` | https://tiny.com.br/api-docs/api2-contatos-obter |
| Inclusão de pedido, chave de entrada `numero_pedido_ecommerce` e envelope de sucesso com `registros.registro.id` | https://tiny.com.br/api-docs/api2-pedidos-incluir |
| `pedido.cliente.atualizar_cliente`: `S` atualiza, `N` não atualiza e a omissão equivale a `S` | https://tiny.com.br/api-docs/api2-pedidos-incluir |
| Obtenção de pedido por `id` | https://tiny.com.br/api-docs/api2-pedidos-obter |
| Pesquisa de pedidos, filtro `numeroEcommerce`, paginação e retorno `pagina`/`numero_paginas` | https://tiny.com.br/api-docs/api2-pedidos-pesquisar |

## Limite de fidelidade

O mock reproduz apenas o fecho coberto pela hipótese: resolução de contato,
inclusão, obtenção e reconciliação de pedido. Ele não pretende emular toda a API
2.0, autenticação real, rate limit, validações fiscais nem concorrência do serviço.
As respostas e os nomes de campos do recorte seguem as páginas acima; qualquer
comportamento não documentado é rejeitado em vez de inventado.
