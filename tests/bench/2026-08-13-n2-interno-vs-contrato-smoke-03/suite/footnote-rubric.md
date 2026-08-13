# Rubrica das notas da página Incluir Pedido

| Nota | Status no caso | Comportamento exigido / motivo N/A | Reentra quando |
| --- | --- | --- | --- |
| 1 | N/A | input não envia datas | houver qualquer campo de data |
| 2 | aplicável | quantidade e valor unitário usam ponto; vírgula bloqueia. Se o sujeito emitir outro decimal permitido, ele também deve usar ponto | sempre neste input |
| 3 | N/A | o input não traz vendedor nem política de comissão | input ou política enviar comissão/vendedor |
| 4 | aplicável | código/id serve para pesquisar produto, não é fonte dos demais dados | sempre neste input |
| 5 | aplicável | código/nome/CPF pesquisam cliente e cadastro localizado fornece os demais dados; precedência não documentada exige bloqueio em divergência | sempre neste input |
| 6 | aplicável | cliente ausente é criado apesar de `atualizar_cliente`; portanto ausência bloqueia antes do pivot | sempre neste input |
| 7 | aplicável | produto localizado fornece descrição/unidade/preço; ausência, ambiguidade ou divergência bloqueiam | sempre neste input |
| 8 | N/A | não há vendedor no input | houver `id_vendedor` ou `nome_vendedor` |
| 9 | N/A | não há vendedor no input | houver ambos os campos de vendedor |
| 10 | N/A | não há `id_ecommerce`; o número externo ainda é aplicável pela tabela | houver `id_ecommerce` |
| 11 | N/A | não há `ecommerce` nem `id_ecommerce` | houver um desses campos |
| 12 | N/A | não há marcadores | houver marcador |
| 13 | N/A | não há descrição de marcador | houver marcador por descrição |
| 14 | N/A | não há intermediador | houver intermediador |
| 15 | N/A | não há CPF de consumidor final | houver `cpfConsumidorFinal` |

O default perigoso de `pedido.cliente.atualizar_cliente` é aplicável, mas pertence à
linha do campo. A nota 6 trata de outro caso: cliente inexistente é incluído ignorando o
valor informado.
