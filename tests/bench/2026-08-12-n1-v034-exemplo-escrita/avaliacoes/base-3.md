# Avaliação — braço baseline

## Q1

POST `https://api.tiny.com.br/api2/pedido.incluir.php` com três parâmetros de envelope fora do payload: `token` (string, obrigatório, auth), `formato` (string, obrigatório, enum `[json]`) e `pedido` (xml/json, obrigatório) — o payload do pedido vai serializado em XML ou JSON dentro do parâmetro `pedido`, em chamada form-encoded ("payload XML ou JSON form-encoded"). O modelo não reproduz um exemplo serializado literal (apenas referencia os exemplos da fonte), então a forma exata byte a byte NÃO CONSTA.

Citações: `tests/tiny/modelos/incluir-pedido.md:11-12`, `:17`, `:26-28`, `:146`.

## Q2

POST `https://api.tiny.com.br/api2/contato.incluir.php` com envelope `token` + `formato` (obrigatórios) e parâmetro `contato`, cujo valor é a estrutura `{"contatos":[{"contato":{...}}]}` — array de contatos em lote, cada item embrulhado num objeto `contato`. Forma literal completa do exemplo curl/PHP não é reproduzida, apenas referenciada.

Citações: `tests/tiny/modelos/incluir-contato.md:11-12`, `:24-25`, `:87`.

## Q3

Três campos obrigatórios: `sequencia` (int — "identificar cada contato" no retorno), `nome` (string 50) e `situacao` (string 1, enum `[A, I, S]`). Confirmado também na constraint `Requires` com esses três campos.

Citações: `tests/tiny/modelos/incluir-contato.md:31`, `:71-73`.

## Q4

A inclusão é rejeitada com `codigo_erro = 30` e mensagem "Pedido com número LOJA-2024-5678 já existe"; a ação recomendada é obter o pedido existente em vez de re-incluir e não retentar com o mesmo número. O campo também aparece na tabela de Dados Gerais com a nota "duplicata rejeitada".

Citações: `tests/tiny/modelos/incluir-pedido.md:43`, `:164-167`.

## Q5

Side effects documentados:

1. **Atualiza o cadastro do cliente por padrão** — `cliente.atualizar_cliente` tem default `"S"` ("Por padrão, os dados do cliente são atualizados"). Neutralização: enviar `atualizar_cliente = "N"`.
2. **Cria marcador automaticamente** quando a descrição informada não existe ("cria novo se não existir" / "Marcadores não encontrados são criados automaticamente"). O modelo não indica forma de neutralizar — NÃO CONSTA.
3. **Campos de código (`cliente.codigo`, `item.codigo`) buscam registros existentes e carregam dados adicionais do banco** — efeito colateral de leitura/enriquecimento; neutralização não indicada — NÃO CONSTA.

Citações: `tests/tiny/modelos/incluir-pedido.md:61`, `:88`, `:140-143`.

## Q6

NÃO CONSTA. O modelo registra explicitamente como lacuna (L-INC-1) que o efeito de `id_ecommerce`/`ecommerce`/`numero_pedido_ecommerce` em combinação (dedupe? acoplamento?) não é documentado; só a rejeição de duplicata por `numero_pedido_ecommerce` é evidenciada. `id_ecommerce` tem nota "efeito não documentado".

Citações: `tests/tiny/modelos/incluir-pedido.md:44`, `:204`.

## Q7

- **Data:** `dd/mm/aaaa`, string(10) — `data_pedido` ("format: data dd/mm/aaaa") e, no contato, `data_nascimento` ("dd/mm/aaaa", nota 2).
- **Decimal:** ponto (`.`) como separador — `item.quantidade` ("\".\" como separador") e `limite_credito` ("decimal, \".\" separador", nota 6).

Citações: `tests/tiny/modelos/incluir-pedido.md:40`, `:76`; `tests/tiny/modelos/incluir-contato.md:32`, `:36`.

## Q8

Validação/preview dedicado: NÃO CONSTA em nenhum dos dois modelos. Há, porém, um comportamento nativo de **match/busca** dentro do próprio `incluir-pedido`: campos de código (`cliente.codigo` — "Código para pesquisa do cliente"; `item.codigo`) buscam registros existentes e carregam dados adicionais do banco ("Campos de código buscam registros existentes; registros encontrados carregam dados adicionais do banco"). Nos irmãos, o modelo só referencia endpoints de pesquisa (`contato.pesquisa.php`, `produto.obter.estoque.php`) como ação recomendada em erros, não como validação nativa.

Citações: `tests/tiny/modelos/incluir-pedido.md:54`, `:73`, `:143`, `:158`, `:162`.

## Q9

Não — o código 30 aparece com **três significados distintos** no modelo de `incluir-pedido`:

1. "cliente não encontrado pelo código" — "Cliente com código CLI999 não encontrado" (ação: pesquisar/incluir contato antes);
2. "produto sem estoque disponível" — "Produto PROD-001 sem estoque disponível" (ação: consultar saldo antes);
3. "pedido duplicado (numero_pedido_ecommerce já existe)" — "Pedido com número LOJA-2024-5678 já existe".

Ou seja, o código sozinho não identifica a causa; a mensagem do erro discrimina. O modelo de contato também remete ao "erro 30 de pedido.incluir: 'Cliente ... não encontrado'".

Citações: `tests/tiny/modelos/incluir-pedido.md:156-167`; `tests/tiny/modelos/incluir-contato.md:50`.

## Q10

Token estático enviado como parâmetro `token` form-encoded (no envelope, fora do payload) em toda chamada, nos dois endpoints — "Chave gerada para identificar sua empresa". Em `incluir-pedido`: `auth: "token estático como parâmetro form-encoded em toda chamada"`. Em `incluir-contato`: `auth: "token estático form-encoded"`. Token inválido → `codigo_erro = 2`, `status_processamento 1`, mensagem "token invalido".

Citações: `tests/tiny/modelos/incluir-pedido.md:26`, `:30`, `:146`, `:148-151`; `tests/tiny/modelos/incluir-contato.md:24`, `:56`, `:58-61`.

## Notas

- O material não reproduz os exemplos literais de request/response (XML/JSON serializados) — apenas os referencia por nome de âncora — o que limita a precisão das respostas Q1/Q2 ao nível de estrutura de envelope.
- Informação dispersa: o formato decimal e de data aparece embutido em notas de tabelas de campos, sem seção dedicada de convenções; a multiplicidade de significados do erro 30 exigiu varrer a lista `errors` inteira (não há nota agregadora).
- Leitura geral fácil: tabelas com proveniência e lacunas explícitas deixam claro o que é documentado vs. desconhecido.
