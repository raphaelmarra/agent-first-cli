# Inventário reconciliado — Tiny/Olist API V2

Escopo: fecho necessário à tarefa `cadastrar pedido`. A raiz oficial foi tratada como catálogo de descoberta; os oito serviços abaixo foram abertos e modelados porque produzem, consomem ou verificam dados do pedido.

| ID estável | Método | Path | Domínio | Fonte | Confiança |
|---|---:|---|---|---|---:|
| `pedidos.incluir` | POST | `/pedido.incluir.php` | pedidos | `api2-pedidos-incluir` | 1.0 |
| `pedidos.pesquisar` | POST | `/pedidos.pesquisa.php` | pedidos | `api2-pedidos-pesquisar` | 1.0 |
| `pedidos.obter` | POST | `/pedido.obter.php` | pedidos | `api2-pedidos-obter` | 1.0 |
| `contatos.pesquisar` | POST | `/contatos.pesquisa.php` | contatos | `api2-contatos-pesquisar` | 1.0 |
| `produtos.pesquisar` | POST | `/produtos.pesquisa.php` | produtos | `api2-produtos-pesquisar` | 1.0 |
| `vendedores.pesquisar` | POST | `/vendedores.pesquisa.php` | vendedores | `api2-vendedores-pesquisar` | 1.0 |
| `listas_precos.pesquisar` | POST | `/listas.precos.pesquisa.php` | listas de preços | `api2-listas-precos-pesquisar` | 1.0 |
| `formas_envio.pesquisar` | GET | `/formas.envio.pesquisa.php` | expedição | `api2-expedicao-pesquisar-formas-envio` | 1.0 |

Nós de referência no fecho: situações de pedido; formas e meios de pagamento; formas de envio; países; municípios; processamento e erros.

Superfície agent-first: não foi localizado MCP oficial, spec indexada ou render Markdown oficial. Os probes `llms.txt`, `api.md` e `api2-pedidos-incluir.md` retornaram HTTP 404. A extração usou HTML oficial; o exemplo JSON foi recuperado do `JSON.stringify` embutido na própria página.

Lacunas de inventário: não há documentação de webhooks necessária ao ato de incluir; a raiz contém webhooks, mas eles ficaram fora do fecho estrito. Limites e depreciação foram documentados. O catálogo completo da raiz não foi promovido ao ODG porque não é necessário à tarefa focal.
