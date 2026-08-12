# Avaliação — braço base

## Q1

O request vai form-encoded com 3 parâmetros de envelope fora do payload: `token` (string, obrigatório), `formato` (enum `[json]`, obrigatório) e `pedido` (xml/json, obrigatório) — ou seja, o payload (pedido em XML ou JSON) é serializado como valor de um parâmetro form-encoded chamado `pedido`. Citação: `tests/tiny/modelos/incluir-pedido.md:26-28` e summary `incluir-pedido.md:17` ("payload XML ou JSON form-encoded"). A forma serializada literal (exemplo completo da chamada) NÃO CONSTA no modelo — o modelo só referencia que existem exemplos na fonte (`incluir-pedido.md:182`), sem reproduzi-los.

## Q2

Envelope form-encoded com `token` e `formato` mais o parâmetro `contato`; o objeto serializado do parâmetro `contato` é, na prática, `{"contatos":[{"contato":{...}}]}` — um array de lotes `contatos[]`, cada item embrulhado em `contato`. Citação: `tests/tiny/modelos/incluir-contato.md:24-25`.

## Q3

Três campos obrigatórios: `sequencia` (int, identifica o contato no retorno), `nome` (string 50) e `situacao` (string 1, enum `[A, I, S]`). Citação: `tests/tiny/modelos/incluir-contato.md:31` (campos marcados como obrigatórios) e constraint Requires em `incluir-contato.md:71-73`.

## Q4

A duplicata é rejeitada com erro: `codigo_erro = 30`, mensagem exemplificada "Pedido com número LOJA-2024-5678 já existe"; ação recomendada: obter o pedido existente em vez de re-incluir, não retentar com o mesmo número. Citação: `tests/tiny/modelos/incluir-pedido.md:164-167`; também anotado no campo em `incluir-pedido.md:43` ("duplicata rejeitada (ver errors)").

## Q5

Três side effects documentados (`tests/tiny/modelos/incluir-pedido.md:140-143`):

1. Atualiza o cadastro do cliente por padrão, porque `atualizar_cliente` tem default "S" — neutralizável enviando `cliente.atualizar_cliente = "N"` (`incluir-pedido.md:61`).
2. Cria marcador automaticamente se a descrição não existir ("cria novo se não existir") — o modelo não documenta forma de neutralizar; não consta flag de desativação.
3. Campos de código (`cliente.codigo`, `item.codigo`) buscam registros existentes e carregam dados adicionais do banco — comportamento de leitura/enriquecimento; o modelo não documenta como neutralizá-lo.

## Q6

NÃO CONSTA. O modelo registra explicitamente como lacuna L-INC-1: o efeito de `id_ecommerce`/`ecommerce`/`numero_pedido_ecommerce` em combinação (dedupe? acoplamento?) não é documentado na página; só a rejeição de duplicata por `numero_pedido_ecommerce` tem evidência. Citação: `tests/tiny/modelos/incluir-pedido.md:204`; ver também `incluir-pedido.md:44` ("efeito não documentado").

## Q7

- Datas: `dd/mm/aaaa` — `data_pedido` é "string(10)... format: data dd/mm/aaaa" (`tests/tiny/modelos/incluir-pedido.md:40`); em contato, `data_nascimento` "dd/mm/aaaa, nota 2" (`tests/tiny/modelos/incluir-contato.md:32`).
- Decimais: "." como separador — `item.quantidade` "decimal... ('.' como separador)" (`incluir-pedido.md:76`); `limite_credito` "decimal, '.' separador, nota 6" (`incluir-contato.md:36`).

## Q8

NÃO CONSTA. Nenhum dos dois modelos menciona endpoint ou modo nativo de validação/preview/match (dry-run, simulação, homologação ou endpoint de match). As arestas listadas (`incluir-pedido.md:187-200`, `incluir-contato.md:92-101`) cobrem obter/alterar/pesquisar/lançar-estoque/lançar-contas, mas nada de validação ou preview.

## Q9

Não — no `incluir-pedido` o código 30 tem pelo menos três significados distintos, diferenciados apenas pela mensagem:

- cliente não encontrado pelo código ("Cliente com código CLI999 não encontrado");
- produto sem estoque disponível ("Produto PROD-001 sem estoque disponível");
- pedido duplicado (`numero_pedido_ecommerce` já existe).

Citação: `tests/tiny/modelos/incluir-pedido.md:156-167`. No `incluir-contato`, o código 30 não aparece; os códigos exemplificados são 2 (token) e 6 por registro (campo obrigatório) — `tests/tiny/modelos/incluir-contato.md:58-65`.

## Q10

Token estático enviado como parâmetro form-encoded em toda chamada (parâmetro de envelope `token`, obrigatório). Citação: `tests/tiny/modelos/incluir-pedido.md:146` (auth: "token estático como parâmetro form-encoded em toda chamada") e `incluir-pedido.md:26`; em contato, `tests/tiny/modelos/incluir-contato.md:56` (auth: "token estático form-encoded") e `incluir-contato.md:24`.

## Notas

Material legível e bem ancorado. Principal fricção: Q1/Q2 — a serialização literal do request não é reproduzida no modelo (só descrita e referenciada aos exemplos da fonte), então a resposta fica no nível do envelope, não do corpo exato da chamada.
