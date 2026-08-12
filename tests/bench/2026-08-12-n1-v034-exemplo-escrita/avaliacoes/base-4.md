# Avaliação — base-4

## Q1

O request é um POST form-encoded para `https://api.tiny.com.br/api2/pedido.incluir.php` com três parâmetros de envelope fora do payload: `token` (string), `formato` (enum `[json]`) e `pedido` (o payload em si, "xml/json"). O payload `pedido` pode ser serializado em XML ou JSON — o material descreve o endpoint como "payload XML ou JSON form-encoded" —, mas a string serializada exata (byte a byte, ex.: `token=...&formato=json&pedido={...}`) NÃO CONSTA no modelo; ele apenas referencia exemplos reais da fonte ("Exemplo de Parâmetro XML/JSON...; Exemplo de Chamada com XML/REST com JSON") sem reproduzi-los.

Citações: `tests/tiny/modelos/incluir-pedido.md:12` (method/path), `:17` ("payload XML ou JSON form-encoded"), `:22-28` (tabela Parâmetros de envelope: token/formato/pedido), `:181-183` (examples por referência).

## Q2

POST form-encoded para `https://api.tiny.com.br/api2/contato.incluir.php` com envelope `token` e `formato` e um parâmetro `contato` (object) cujo conteúdo é, na prática, a estrutura aninhada `{"contatos":[{"contato":{...}}]}` — suportando lote via array `contatos[]`. O modelo afirma essa forma com base nos "exemplos curl/PHP da fonte", mas não reproduz a string serializada literal; além dessa forma geral, a serialização exata NÃO CONSTA.

Citações: `tests/tiny/modelos/incluir-contato.md:11-12` (method/path), `:20-25` (tabela Parâmetros de envelope, nota "na prática `{"contatos":[{"contato":{...}}]}`"), `:15` ("em lote via array contatos[]").

## Q3

Três campos obrigatórios: `sequencia` (int — "identificar cada contato" no retorno), `nome` (string 50) e `situacao` (string 1, enum `[A, I, S]`). O material também formaliza isso como constraint `Requires` com esses três campos.

Citações: `tests/tiny/modelos/incluir-contato.md:31` ("**sequencia** (int, **obrigatório**...)", "**nome** (string 50, **obrigatório**)", "**situacao** (string 1, **obrigatório**, enum [A, I, S])"), `:71-73` (constraint Requires `[sequencia, nome, situacao]`, evidência 'ocorrência "obrigatório"').

## Q4

O pedido é rejeitado com erro: `codigo_erro = 30`, condição "pedido duplicado (numero_pedido_ecommerce já existe)", mensagem exemplificada "Pedido com número LOJA-2024-5678 já existe". A ação recomendada é obter o pedido existente em vez de re-incluir — não retentar com o mesmo número. O campo está marcado na tabela com a nota "duplicata rejeitada (ver errors)". Idempotência formal do endpoint, porém, é declarada `unknown` (lacuna L-INC-5).

Citações: `tests/tiny/modelos/incluir-pedido.md:43` (nota do campo), `:164-167` (erro codigo_erro 30, condition, action, evidence), `:145` (idempotent: unknown / L-INC-5).

## Q5

Três side effects documentados:

1. **Atualiza o cadastro do cliente por padrão** — `cliente.atualizar_cliente` tem default "S" ("Por padrão, os dados do cliente são atualizados"). Neutralização: enviar `atualizar_cliente = "N"` (enum [S, N]).
2. **Cria marcador automaticamente** se a descrição não existir ("cria novo se não existir"). Como neutralizar: NÃO CONSTA — o material não documenta flag para desativar a criação automática de marcadores.
3. **Campos de código buscam registros existentes e carregam dados adicionais do banco** (`cliente.codigo`, `item.codigo`). Como neutralizar: NÃO CONSTA (não há parâmetro documentado para desligar a busca; implicitamente só se evita não informando os campos de código, mas o material não afirma isso).

Citações: `tests/tiny/modelos/incluir-pedido.md:140-143` (side_effects), `:61` (default "S" de atualizar_cliente), `:88` (nota do marcador), `:199-200` (arestas `writes` contato e marcador).

## Q6

NÃO CONSTA nenhuma constraint documentada entre `id_ecommerce` e `numero_pedido_ecommerce`. O material registra explicitamente isso como lacuna: "efeito de `id_ecommerce`/`ecommerce`/`numero_pedido_ecommerce` em combinação (dedupe? acoplamento?) não documentado nesta página; só a rejeição de duplicata por `numero_pedido_ecommerce` é evidenciada". O campo `id_ecommerce` tem nota "efeito não documentado → lacuna L-INC-1".

Citações: `tests/tiny/modelos/incluir-pedido.md:44` (nota de id_ecommerce), `:204` (L-INC-1).

## Q7

- **Data:** `dd/mm/aaaa` — `data_pedido` anotado como "format: data dd/mm/aaaa" (string(10)); em contato, `data_nascimento` é "dd/mm/aaaa" (nota 2).
- **Decimal:** ponto (`.`) como separador — `item.quantidade` anotado "'.' como separador"; em contato, `limite_credito` é "decimal, '.' separador" (nota 6).

Citações: `tests/tiny/modelos/incluir-pedido.md:40` (data_pedido), `:76` (item.quantidade), `tests/tiny/modelos/incluir-contato.md:32` (data_nascimento), `:36` (limite_credito).

## Q8

NÃO CONSTA. Nenhum dos dois modelos menciona endpoint ou modo nativo de validação, preview, dry-run ou match. O material apenas aponta endpoints irmãos de consulta/pesquisa (ex.: `contato.pesquisa.php` como ação recomendada antes de incluir, `produto.obter.estoque.php` para checar saldo) — que são consultas, não validação/preview da operação de escrita.

Citações (contexto das alternativas citadas, nenhuma de validação): `tests/tiny/modelos/incluir-pedido.md:157-163` (ações recomendadas via pesquisa/obter), `tests/tiny/modelos/incluir-contato.md:50-51` (when_to_use / when_not_to_use: "verificar antes via pesquisa por cpf_cnpj").

## Q9

Não. O código de erro 30 tem **três significados distintos** no modelo de `incluir-pedido`:

1. `codigo_erro = 30` — "cliente não encontrado pelo código" (ex.: "Cliente com código CLI999 não encontrado"); ação: pesquisar/incluir contato antes.
2. `codigo_erro = 30` — "produto sem estoque disponível" (ex.: "Produto PROD-001 sem estoque disponível"); ação: consultar saldo antes.
3. `codigo_erro = 30` — "pedido duplicado (numero_pedido_ecommerce já existe)" (ex.: "Pedido com número LOJA-2024-5678 já existe"); ação: obter o existente, não retentar.

Ou seja, o código sozinho não identifica a falha — é preciso ler a mensagem de erro. Adicionalmente, o material registra que a tabela completa de códigos de erro não consta na doc (L-INC-3).

Citações: `tests/tiny/modelos/incluir-pedido.md:156-167` (três entradas de erro com codigo_erro 30), `:206` (L-INC-3: "códigos de erro completos").

## Q10

Token estático enviado como parâmetro form-encoded em toda chamada, no envelope (fora do payload). Nos dois modelos: `incluir-pedido` — `auth: "token estático como parâmetro form-encoded em toda chamada"`, com `token` na tabela de Parâmetros ("Chave gerada para identificar sua empresa"); `incluir-contato` — `auth: "token estático form-encoded"`. Token inválido resulta em `codigo_erro = 2` com `status_processamento 1` ("token invalido").

Citações: `tests/tiny/modelos/incluir-pedido.md:146` (auth), `:26` (token no envelope), `:148-151` (erro de autenticação), `tests/tiny/modelos/incluir-contato.md:56` (auth), `:58-61` (erro token inválido).

## Notas

- Os modelos descrevem o envelopamento (parâmetros `token`/`formato`/`pedido` ou `contato`, form-encoded) mas não reproduzem a string serializada literal de nenhum request; os exemplos são citados apenas por referência à fonte ("Exemplo de Parâmetro XML/JSON...", "exemplos curl/PHP da fonte"). Q1/Q2 respondem com o nível de detalhe disponível.
- Para Q5, só o side effect de atualização de cliente tem neutralização documentada (flag `atualizar_cliente`); os demais não têm.
- Q6 e Q8 são respondidas como ausência registrada (lacuna explícita em Q6; silêncio total em Q8), não como suposição.
