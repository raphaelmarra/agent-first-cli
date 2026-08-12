# Avaliação — questionário fixo (2 artefatos de modelo)

## Q1

`POST https://api.tiny.com.br/api2/pedido.incluir.php`, com três parâmetros de envelope fora do payload: `token`, `formato` (enum `[json]`) e `pedido`, que aceita "xml/json". O summary descreve "payload XML ou JSON form-encoded". A forma serializada byte a byte (ex.: corpo form-encoded com o XML/JSON escapado no campo `pedido`) não é reproduzida no material — só referenciada ("Exemplo de Parâmetro XML/JSON Simplificado e Completo; Exemplo de Chamada com XML/REST com JSON").

Citações: `tests/tiny/modelos/incluir-pedido.md:12`, `:17`, `:26-28`, `:182`.

## Q2

`POST https://api.tiny.com.br/api2/contato.incluir.php`, com envelope `token` / `formato` / `contato`. O material afirma que "na prática" o payload serializado é `{"contatos":[{"contato":{...}}]}`, citando "exemplos curl/PHP da fonte".

Citações: `tests/tiny/modelos/incluir-contato.md:12`, `:24-25`.

## Q3

Três campos obrigatórios: `sequencia` (int, "identificar cada contato" no retorno), `nome` (string 50) e `situacao` (string 1, enum `[A, I, S]`). Confirmado também na constraint Requires `[sequencia, nome, situacao]` com evidência `ocorrência "obrigatório"`.

Citações: `tests/tiny/modelos/incluir-contato.md:31`, `:71-73`.

## Q4

O pedido é rejeitado: `retorno.codigo_erro = 30` com a condição "pedido duplicado (numero_pedido_ecommerce já existe)"; evidência: mensagem `"Pedido com número LOJA-2024-5678 já existe"`. Ação recomendada: "obter o pedido existente em vez de re-incluir; não retentar com o mesmo número". O campo também está marcado nas notas da tabela: "duplicata rejeitada (ver errors)".

Citações: `tests/tiny/modelos/incluir-pedido.md:43`, `:164-167`.

## Q5

Três side effects documentados:

1. "Atualiza cadastro do cliente por padrão (`atualizar_cliente` padrão \"S\")" — neutralizável: enviar `cliente.atualizar_cliente = "N"` (enum `[S, N]`, default "S" na tabela Cliente).
2. "Cria marcador automaticamente se descrição inexistente" ("(cria novo se não existir)"). Como neutralizar: NÃO CONSTA — o material não indica flag para desligar a criação automática de marcador.
3. "Campos de código (cliente.codigo, item.codigo) buscam registros existentes e carregam dados adicionais do banco" — efeito de leitura/enriquecimento, não de escrita; neutralização não se aplica e não é discutida.

Citações: `tests/tiny/modelos/incluir-pedido.md:61`, `:140-143`, `:199-200`.

## Q6

Nenhuma constraint documentada relaciona os dois campos. O material registra explicitamente a lacuna L-INC-1: "efeito de `id_ecommerce`/`ecommerce`/`numero_pedido_ecommerce` em combinação (dedupe? acoplamento?) não documentado nesta página; só a rejeição de duplicata por `numero_pedido_ecommerce` é evidenciada". `id_ecommerce` consta com "efeito não documentado".

Citações: `tests/tiny/modelos/incluir-pedido.md:44`, `:204`.

## Q7

- Data: `dd/mm/aaaa` — `data_pedido` consta como `string(10)`, "format: data dd/mm/aaaa"; em contato, `data_nascimento` idem ("dd/mm/aaaa, nota 2").
- Decimal: ponto (`.`) como separador — `item.quantidade`: `decimal ... ("." como separador)`; em contato, `limite_credito`: `decimal, "." separador, nota 6`.

Citações: `tests/tiny/modelos/incluir-pedido.md:40`, `:76`; `tests/tiny/modelos/incluir-contato.md:32`, `:36`.

## Q8

Não consta nenhum endpoint de validação/preview/dry-run nativo nos dois artefatos. O que existe: (a) comportamento de match implícito dentro do próprio `incluir-pedido` — "Campos de código buscam registros existentes; registros encontrados carregam dados adicionais do banco" (`cliente.codigo`, `item.codigo` com match_role `blocking-key`); (b) endpoints irmãos de pesquisa/consulta citados como ação corretiva nas tabelas de erro: `contato.pesquisa.php`, `produto.obter.estoque.php`, `vendedor.pesquisa.php` — mas são consultas, não validação/preview da escrita.

Citações: `tests/tiny/modelos/incluir-pedido.md:54`, `:143`, `:158`, `:162`; `tests/tiny/modelos/incluir-contato.md:68`.

## Q9

Não. No material do `incluir-pedido`, `codigo_erro = 30` aparece com três condições distintas:

1. "cliente não encontrado pelo código" — evidência `"Cliente com código CLI999 não encontrado"`;
2. "produto sem estoque disponível" — evidência `"Produto PROD-001 sem estoque disponível"`;
3. "pedido duplicado (numero_pedido_ecommerce já existe)" — evidência `"Pedido com número LOJA-2024-5678 já existe"`.

Ou seja, o código 30 é genérico e o significado real vem da mensagem em `erros[].erro`. O artefato de contato não exemplifica código 30, mas registra aresta para tabela externa de códigos de erro e a lacuna L-INC-3 ("códigos de erro completos" sem endpoint na doc).

Citações: `tests/tiny/modelos/incluir-pedido.md:156-167`, `:206`; `tests/tiny/modelos/incluir-contato.md:100`.

## Q10

Token estático enviado como parâmetro form-encoded em toda chamada, fora do payload, junto com `formato`. Pedido: `auth: "token estático como parâmetro form-encoded em toda chamada" — documented (tabela Parâmetros)`; a tabela de envelope lista `token | string | sim | — (auth)`. Contato: `auth: "token estático form-encoded" — documented`, com `token / formato` na tabela de envelope. Token inválido resulta em `codigo_erro = 2` (`status_processamento 1`) em ambos.

Citações: `tests/tiny/modelos/incluir-pedido.md:26`, `:146`, `:148-151`; `tests/tiny/modelos/incluir-contato.md:24`, `:56`, `:58-61`.

## Notas

- O material nunca reproduz o corpo serializado completo de nenhuma chamada (só referencia exemplos da fonte por nome de âncora), então Q1/Q2 ficam no nível do envelopamento, não do exemplo literal.
- Em Q5, a neutralização do side effect de marcador não é coberta pelo material (só a do cliente, via `atualizar_cliente="N"`).
