# Registro auditável de consultas oficiais

Data da consulta: 2026-08-13. Regra aplicada: somente páginas sob `tiny.com.br/api-docs/`, descobertas a partir da raiz ou de links internos dessas páginas. Não foi usada busca web.

## URLs abertas

1. `https://tiny.com.br/api-docs/api` — raiz, versão, autenticação, limites, fluxos e catálogo.
2. `https://tiny.com.br/api-docs/api2-pedidos-incluir` — endpoint focal, layout, notas, resposta e exemplo.
3. `https://tiny.com.br/api-docs/api2-pedidos-pesquisar` — filtro `numeroEcommerce`, retorno e path REST.
4. `https://tiny.com.br/api-docs/api2-pedidos-obter` — consumo do ID retornado pela inclusão.
5. `https://tiny.com.br/api-docs/api2-contatos-pesquisar` — resolução de cliente.
6. `https://tiny.com.br/api-docs/api2-produtos-pesquisar` — resolução de produto.
7. `https://tiny.com.br/api-docs/api2-vendedores-pesquisar` — resolução de vendedor.
8. `https://tiny.com.br/api-docs/api2-listas-precos-pesquisar` — resolução de lista de preços.
9. `https://tiny.com.br/api-docs/api2-expedicao-pesquisar-formas-envio` — consulta de formas de envio.
10. `https://tiny.com.br/api-docs/api2-tabelas-pedidos` — situações.
11. `https://tiny.com.br/api-docs/api2-tabelas-meios-pagamento` — formas e meios de pagamento.
12. `https://tiny.com.br/api-docs/api2-tabelas-formaenvio` — códigos de forma de envio.
13. `https://tiny.com.br/api-docs/api2-tabelas-paises` — países.
14. `https://tiny.com.br/api-docs/api2-tabelas-municipios` — municípios; somente remissão ao IBGE.
15. `https://tiny.com.br/api-docs/api2-tabelas-processamento` — status, erros e HTTP.
16. `https://tiny.com.br/api-docs/api2-limites-api` — limites por plano e header.
17. `https://tiny.com.br/api-docs/api-fluxo-sugerido` — fluxo oficial iniciado por cadastrar pedido.

## Probes de superfície

| URL | Resultado |
|---|---|
| `https://tiny.com.br/api-docs/llms.txt` | HTTP 404 |
| `https://tiny.com.br/api-docs/api.md` | HTTP 404 |
| `https://tiny.com.br/api-docs/api2-pedidos-incluir.md` | HTTP 404 |

## Evidência das buscas antes de declarar ausências

| Ausência | Onde foi procurado | Evidência observada |
|---|---|---|
| idempotência/deduplicação | incluir, pesquisar pedidos, obter pedido, processamento | há filtro `numeroEcommerce` e erro genérico de duplicidade, mas nenhuma promessa de unicidade/idempotência |
| ações corretivas | processamento, incluir, limites | tabela contém descrições dos códigos; nenhuma coluna/ seção de ação corretiva |
| município local | incluir, tabela de municípios, contatos, vendedores | todas as referências convergem para a página que diz apenas “Consulte a lista de cidades no site do IBGE” |
| `forma_frete` | incluir, tabela de forma de envio, pesquisa de formas de envio | apenas `forma_envio` tem tabela/consulta; `forma_frete` é “de acordo com o cadastro na Olist” |
| resoluções restantes | raiz, incluir, pesquisar/obter pedido | nenhum link direto no campo para e-commerce, natureza, depósito, marcador ou intermediador |
| spec/MCP/Markdown | raiz e probes oficiais | nenhum link de spec/MCP; três probes retornaram 404 |

## Âncoras de prosa relidas em três rodadas

- Cliente: “Caso o cliente não esteja cadastrado na Olist, o mesmo será incluído desconsiderando o valor informado.”
- Marcador: “Se a descrição informada não existir, será criado um novo marcador.”
- Intermediador: “Será realizada uma busca pelo nome e cnpj, em conjunto. Caso não existir, o intermediador será criado.”
- Acoplamento: “Para esse campo ser considerado, o campo numero_pedido_ecommerce deve ser enviado.”

As formulações permaneceram semanticamente estáveis nas três releituras. Classificação: `inferred`, ainda não `validated`.
