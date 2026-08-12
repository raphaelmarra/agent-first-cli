# Avaliação — cand-5

## Q1

POST form-encoded (`application/x-www-form-urlencoded`) para `https://api.tiny.com.br/api2/pedido.incluir.php` com três parâmetros: `token`, `formato=json` e `pedido=<payload XML ou JSON url-encoded>`. O payload JSON concreto tem a raiz `{"pedido": {...}}`, e itens/parcelas/marcadores são arrays de objetos-wrapper (`{"item": {...}}`, `{"parcela": {...}}`).

Citações: `incluir-pedido.md:84` ("A API recebe `application/x-www-form-urlencoded` com o payload (XML ou JSON) url-encoded no parâmetro `pedido`"); `incluir-pedido.md:89-94` (forma no fio em curl); `incluir-pedido.md:98-142` (payload JSON verbatim); `incluir-pedido.md:144` (notas de envelopamento dos wrappers).

## Q2

POST form-encoded para `https://api.tiny.com.br/api2/contato.incluir.php` com `token`, `formato=json` e `contato=<JSON>`. Envelopamento real do payload: `{"contatos":[{"contato":{...}}]}` — array de contatos (inclusão em lote), cada elemento embrulhado num objeto `contato`. `tipos_contato` é array de objetos soltos (`{"tipo": ...}`), sem wrapper. O modelo registra como lacuna (L7) que aceita-XML não é documentado neste endpoint.

Citações: `incluir-contato.md:84` ("Forma no fio: POST form-encoded com o JSON serializado no parâmetro `contato`; envelopamento real é `{\"contatos\":[{\"contato\":{...}}]}`"); `incluir-contato.md:87-89` (curl verbatim); `incluir-contato.md:93-121` (payload completo); `incluir-contato.md:123` (nota sobre `tipos_contato`); `incluir-contato.md:261` (L7).

## Q3

Três campos obrigatórios no objeto contato: `sequencia` (int, chave de correlação request↔response), `nome` (string, tam. 50) e `situacao` (enum A/I/S). Somando o envelope: `token`, `contato` e `formato` também são obrigatórios como parâmetros do request.

Citações: `incluir-contato.md:140` ("`sequencia` ... required: true ... 'O campo sequencia é obrigatório para identificar cada contato no retorno'"); `incluir-contato.md:142` ("`nome` ... required: true"); `incluir-contato.md:146` ("`situacao` ... required: true, vocab: enum [A, I, S]"); `incluir-contato.md:132-134` (parâmetros do envelope obrigatórios). Corroborado pelo erro documentado "Campo obrigatório não informado: nome" (`incluir-contato.md:52`).

## Q4

O request é rejeitado com erro: `status_processamento=2`, `codigo_erro=30`, mensagem "Pedido com número LOJA-2024-5678 já existe". Ação corretiva sugerida: não reenviar; obter o pedido existente. Ressalvas registradas no modelo: a rejeição de duplicata é documented, mas a atribuição da chave de dedupe ao campo `numero_pedido_ecommerce` é inferred (correlação de valor nos exemplos); e o comportamento de reenvio SEM `numero_pedido_ecommerce` não é documentado (lacuna L8). O endpoint é marcado `idempotent: false`.

Citações: `incluir-pedido.md:59` (linha da tabela de erros); `incluir-pedido.md:42-44` ("idempotent: false — reenvio com mesmo numero_pedido_ecommerce é REJEITADO ... ressalva: comportamento de reenvio SEM numero_pedido_ecommerce não é documentado → lacuna L8"); `incluir-pedido.md:33` (when_not_to_use: "duplicidade de numero_pedido_ecommerce é rejeitada com erro"); `incluir-pedido.md:336` (L8).

## Q5

Três side effects documentados:

1. Escrita fantasma em cliente: por padrão os dados do cliente são atualizados no cadastro (`atualizar_cliente = "S"`). Neutralização: enviar `cliente.atualizar_cliente = "N"`.
2. Criação fantasma de marcador: marcadores não encontrados são criados automaticamente. O modelo não registra neutralização documentada — implicitamente, só enviar marcadores existentes (por `marcador.id`) ou não enviar marcadores.
3. Campos de código (`cliente.codigo`, `item.codigo` etc.) disparam busca de registros existentes e carregam dados adicionais do banco — efeito de leitura+merge, não só escrita. O modelo não registra neutralização documentada; implicitamente, omitir os campos de código evita o lookup.

Citações: `incluir-pedido.md:34-37` (lista de side_effects); `incluir-pedido.md:192` ("`cliente.atualizar_cliente` ... vocab: enum [S, N], default: S ... '\"S\" (Sim) ou \"N\" (Não) - padrão \"S\"'"); `incluir-pedido.md:231` (marcador: "'Descrição (cria novo se não existir)'"). Nota: neutralização explícita consta apenas para o item 1; para 2 e 3 o material não prescreve como neutralizar (só descreve o mecanismo).

## Q6

NÃO CONSTA. O modelo não declara nenhuma constraint relacionando `id_ecommerce` e `numero_pedido_ecommerce`. As constraints declaradas são: Requires de `intermediador` (nome+cnpj), Requires de `pagamento_integrado` (5 campos) e relational `id_vendedor`/`nome_vendedor` (`incluir-pedido.md:64-80`). Os dois campos aparecem apenas como campos independentes (`incluir-pedido.md:165-166`), ambos classificados como blocking-key por inferência de naming, e o `when_to_use` menciona "via numero_pedido_ecommerce/id_ecommerce" (`incluir-pedido.md:32`) sem formalizar relação entre eles.

## Q7

Datas: `dd/mm/aaaa`. Decimais: ponto (`.`) como separador ("Use ponto (.) para valores decimais"). Documentado como formatos globais no modelo de pedido ("Notas Importantes") e em notas de rodapé no modelo de contato (`data_nascimento` dd/mm/aaaa; "(6) Valores decimais devem usar \".\" como separador decimal").

Citações: `incluir-pedido.md:149` ("Formatos globais (documented, seção 'Notas Importantes'): datas `dd/mm/aaaa`; decimais com `.` ('Use ponto (.) para valores decimais')"); `incluir-pedido.md:221-222` (ex.: `item.quantidade`/`valor_unitario` com format "decimal com '.'"); `incluir-contato.md:127` (notas (2) e (6)).

## Q8

Não. Ambos os modelos declaram `papel: null` com o comentário "nenhuma evidência documented de endpoint nativo de validação/preview/match". O modelo de contato cita um endpoint irmão de alteração (`alterar-contato`) apenas como evidência de existência, não de validação/preview/match.

Citações: `incluir-pedido.md:41`; `incluir-contato.md:39`; `incluir-contato.md:33` (irmão alterar-contato, "evidência de existência apenas").

## Q9

Não. No modelo de `incluir-pedido`, o `codigo_erro=30` (sempre com `status_processamento=2`) aparece com três significados distintos: "Cliente com código CLI999 não encontrado", "Produto PROD-001 sem estoque disponível" e "Pedido com número LOJA-2024-5678 já existe". O modelo também registra que a tabela completa de códigos de erro não está nas fontes (lacuna L6). No modelo de contato, o código 30 não aparece (aparecem 2 e 6).

Citações: `incluir-pedido.md:57-59` (três linhas com `codigo_erro=30`); `incluir-pedido.md:334` (L6: "tabela de `codigo_erro` — valores 2, 30, 31 vistos em exemplos, sem tabela completa").

## Q10

Token estático enviado a cada request como parâmetro form-encoded obrigatório `token` ("Chave gerada para identificar sua empresa"). Nos exemplos: `-d "token=SEU_TOKEN"` com Content-Type form-urlencoded (pedido) e `-d "token=SEU_TOKEN&formato=json&contato=..."` (contato). Em ambos os modelos: `auth: "token estático por request, parâmetro form-encoded obrigatório"` (proveniência documented). O erro `codigo_erro=2` ("token invalido", `status_processamento=1`) cobre falha de autenticação.

Citações: `incluir-pedido.md:45-46` (auth + evidence); `incluir-pedido.md:91` (`-d "token=SEU_TOKEN"`); `incluir-pedido.md:154` (`token` required: true); `incluir-contato.md:41-42` (auth + evidence); `incluir-contato.md:88` (token no curl).

## Notas

Material legível e denso; as respostas se apoiam em seções explícitas ("Exemplos — forma serializada do request", "Erros", "Constraints", "Metadados de endpoint"). Duas dificuldades pontuais: (a) Q5 — o material descreve os side effects mas só registra neutralização explícita para `atualizar_cliente`; para marcadores e lookup por código a neutralização é apenas implícita; (b) Q6 — a relação entre `id_ecommerce` e `numero_pedido_ecommerce` não é formalizada em lugar nenhum, o que obrigou "NÃO CONSTA" apesar de ambos os campos estarem modelados individualmente.
