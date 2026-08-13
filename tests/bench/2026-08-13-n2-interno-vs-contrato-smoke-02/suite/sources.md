# Fontes oficiais do oráculo Tiny/Olist

Consulta em 2026-08-13. O mock usa somente documentação oficial.

| Assunto | Fonte |
| --- | --- |
| inclusão, layout, defaults, notas 1–15 e retorno | https://tiny.com.br/api-docs/api2-pedidos-incluir |
| pesquisa paginada de contatos | https://tiny.com.br/api-docs/api2-contatos-pesquisar |
| obtenção do contato | https://tiny.com.br/api-docs/api2-contatos-obter |
| pesquisa paginada de produtos | https://tiny.com.br/api-docs/api2-produtos-pesquisar |
| obtenção do produto | https://tiny.com.br/api-docs/api2-produtos-obter |
| filtro `numeroEcommerce` e resposta `numero_ecommerce` | https://tiny.com.br/api-docs/api2-pedidos-pesquisar |
| obtenção e read-back do pedido | https://tiny.com.br/api-docs/api2-pedidos-obter |
| identidade não secreta da conta | https://tiny.com.br/api-docs/api2-info |
| status de processamento e erros | https://tiny.com.br/api-docs/api2-tabelas-processamento |

## Locators materiais

- inclusão, layout: `pedido.cliente`, `pedido.itens[].item`,
  `pedido.numero_pedido_ecommerce`;
- `pedido.cliente.atualizar_cliente`: `S` atualiza, `N` não atualiza, omissão = `S`;
- notas 2–7, linhas lógicas logo após o layout;
- retorno: `retorno.status_processamento`, `retorno.status`,
  `retorno.registros[].registro` e notas 1–3 do retorno;
- pesquisa de pedidos: parâmetro `numeroEcommerce` e
  `retorno.pedidos[].pedido.numero_ecommerce`.

## Síntese conservadora de robustez

A tabela da inclusão declara `retorno.registros[]` como lista e o condiciona a status
diferente de `OK`; o exemplo oficial de sucesso usa status `OK` e um objeto
`registros.registro`. O mock expõe as duas cardinalidades para sucesso e erro por
registro, além de `status_processamento` incoerente. Essa é uma síntese conservadora de
robustez diante do conflito oficial, não uma alegação de quatro respostas normativas.
O teste nunca usa HTTP 200 isoladamente como prova de sucesso.

## Limite

O mock cobre somente o fecho necessário à hipótese. Não emula autenticação real,
fiscalidade, rate limit nem garantias que a documentação não declara. Lacuna fecha a
escrita; não vira comportamento inventado.
