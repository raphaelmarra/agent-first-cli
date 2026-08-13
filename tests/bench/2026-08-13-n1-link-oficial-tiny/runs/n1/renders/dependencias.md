<!-- GERADO DE odg.yaml; NÃO EDITAR À MÃO -->
# Dependências para cadastrar pedido

| Dado do pedido | Fonte de resolução | Confiança da aresta |
|---|---|---:|
| cliente `codigo`/`nome`/`cpf_cnpj` | `POST /contatos.pesquisa.php` | 0,85 |
| item `id_produto`/`codigo`/`unidade` | `POST /produtos.pesquisa.php` | 0,85 |
| vendedor `id_vendedor`/`nome_vendedor` | `POST /vendedores.pesquisa.php` | 0,85 |
| `id_lista_preco` | `POST /listas.precos.pesquisa.php` | 0,85 |
| situação | tabela oficial de situações | 0,95 |
| forma/meio de pagamento | tabelas oficiais de pagamento | 0,95 |
| `forma_envio` | tabela oficial de formas de envio | 0,95 |

`GET /formas.envio.pesquisa.php` também consulta formas cadastradas e retorna `id` e `nome`, mas a ligação exata entre seu retorno e o campo textual `forma_envio` do pedido não foi afirmada além da proximidade semântica; por isso ela não substitui a tabela no grafo.

Todas as arestas têm confiança menor que 1 e permanecem em lacuna até validação dinâmica.
