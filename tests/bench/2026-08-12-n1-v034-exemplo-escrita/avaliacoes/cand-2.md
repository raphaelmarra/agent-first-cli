# Avaliação blind — cand-2

## Q1

POST `application/x-www-form-urlencoded` para `https://api.tiny.com.br/api2/pedido.incluir.php`, com três parâmetros: `token`, `formato=json` e o payload (XML ou JSON) url-encoded no parâmetro `pedido`. O payload JSON é um objeto `{"pedido": {...}}`, e arrays internos usam objetos-wrapper (`{"item": {...}}`, `{"parcela": {...}}`, `{"marcador": {...}}`).

Citações: `incluir-pedido.md:84` ("A API recebe `application/x-www-form-urlencoded` com o payload (XML ou JSON) url-encoded no parâmetro `pedido`"); `incluir-pedido.md:89-94` (forma no fio em curl: `-d "token=SEU_TOKEN" -d "formato=json" --data-urlencode "pedido=<JSON do pedido>"`); `incluir-pedido.md:144` (notas de envelopamento dos arrays wrapper).

## Q2

POST form-encoded para `https://api.tiny.com.br/api2/contato.incluir.php` com o JSON serializado no parâmetro `contato`; o envelopamento real é `{"contatos":[{"contato":{...}}]}` (array `contatos` de objetos-wrapper `{"contato": ...}`). `tipos_contato`, por sua vez, é array de objetos soltos `{"tipo": ...}`.

Citações: `incluir-contato.md:84` ("Forma no fio: POST form-encoded com o JSON serializado no parâmetro `contato`; envelopamento real é `{"contatos":[{"contato":{...}}]}`"); `incluir-contato.md:87-88` (exemplo curl verbatim); `incluir-contato.md:123` (nota sobre `tipos_contato`).

## Q3

Três campos obrigatórios: `sequencia` (int, chave de correlação request↔response), `nome` (string, tam. 50) e `situacao` (enum A/I/S). Além dos parâmetros de envelope (`token`, `contato`, `formato`).

Citações: `incluir-contato.md:140` (`sequencia ... required: true`), `incluir-contato.md:142` (`nome ... required: true`), `incluir-contato.md:146` (`situacao ... required: true`); envelope em `incluir-contato.md:132-134`.

## Q4

O pedido é rejeitado com erro: `status_processamento=2`, `codigo_erro=30`, mensagem "Pedido com número LOJA-2024-5678 já existe"; ação corretiva: não reenviar, obter o pedido existente. O modelo registra que a rejeição de duplicata é documentada, mas a atribuição da dedupe ao campo `numero_pedido_ecommerce` é inferida (correlação de valor); reenvio sem o campo tem comportamento não documentado (lacuna L8).

Citações: `incluir-pedido.md:59` (linha da tabela de erros); `incluir-pedido.md:42-44` (`idempotent: false` com nota de proveniência e ressalva → lacuna L8); `incluir-pedido.md:33` ("duplicidade de numero_pedido_ecommerce é rejeitada com erro").

## Q5

Três side effects: (1) escrita fantasma no cadastro do cliente — por padrão os dados do cliente são atualizados (`atualizar_cliente = "S"`); (2) criação fantasma de marcador — marcadores não encontrados são criados automaticamente; (3) campos de código (`cliente.codigo`, `item.codigo` etc.) disparam busca de registros existentes e carregam dados do banco (efeito leitura+merge).

Neutralização: apenas para o efeito (1) há mecanismo documentado — enviar `cliente.atualizar_cliente = "N"` (default "S"). Para (2) e (3), NÃO CONSTA mecanismo de neutralização no material.

Citações: `incluir-pedido.md:34-37` (lista de side_effects); `incluir-pedido.md:192` (`atualizar_cliente ... enum [S, N], default: S`).

## Q6

NÃO CONSTA. A seção de Constraints (IDL) do modelo não traz nenhuma constraint entre `id_ecommerce` e `numero_pedido_ecommerce` — há apenas Requires (intermediador, pagamentos integrados) e relational (id_vendedor/nome_vendedor). Ambos os campos aparecem individualmente classificados como `match_role: blocking-key` (proveniência inferred), sem relação declarada entre eles.

Citações: `incluir-pedido.md:63-80` (constraints: nenhuma envolve os dois campos); `incluir-pedido.md:165-166` (classificação individual dos campos).

## Q7

Datas em `dd/mm/aaaa` (ex.: `data_pedido`, `data_prevista`, `parcela.data`, `data_nascimento`); decimais com `.` como separador ("Use ponto (.) para valores decimais"), incluindo quantidades.

Citações: `incluir-pedido.md:149` ("Formatos globais (documented, seção 'Notas Importantes'): datas `dd/mm/aaaa`; decimais com `.`"); `incluir-contato.md:127` (notas de rodapé (2) e (6) com os mesmos formatos).

## Q8

Não. Ambos os modelos registram `papel: null` com a nota "nenhuma evidência documented de endpoint nativo de validação/preview/match". Os irmãos citados (stubs externos: pesquisar-contatos, pesquisar-produtos, pesquisar-vendedores, obter-pedido, obter-contato, alterar-contato, tabelas-*) são endpoints de pesquisa/escrita/tabelas auxiliares, com existência evidenciada por link de navegação apenas — nenhum descrito como validação/preview/match.

Citações: `incluir-pedido.md:41`, `incluir-contato.md:39`; stubs em `incluir-pedido.md:312-323` e `incluir-contato.md:242-249`.

## Q9

Não. No modelo de `incluir-pedido`, o `codigo_erro=30` (sempre com `status_processamento=2`) aparece com três condições distintas: "Cliente com código CLI999 não encontrado", "Produto PROD-001 sem estoque disponível" e "Pedido com número LOJA-2024-5678 já existe". A tabela completa de códigos de erro não está documentada (lacuna L6; existe stub `codigos-erros`).

Citações: `incluir-pedido.md:57-59` (três linhas com `codigo_erro=30`); `incluir-pedido.md:334` (L6 — tabela de códigos ausente).

## Q10

Token estático por request, enviado como parâmetro form-encoded obrigatório `token` em cada chamada (junto com `formato=json`); descrito como "Chave gerada para identificar sua empresa". Igual nos dois endpoints.

Citações: `incluir-pedido.md:45-46` ("token estático por request, parâmetro form-encoded obrigatório", com evidence da tabela 'Parâmetros' e dos exemplos `-d "token=SEU_TOKEN"`); `incluir-contato.md:41-42` (idem, exemplo `-d "token=SEU_TOKEN&formato=json&contato=..."`).

## Notas

Material legível e bem ancorado. Dois pontos exigiram leitura cruzada cuidadosa: (a) em Q5, o modelo lista três side effects mas só documenta neutralização para um deles — os demais ficam sem contramedida registrada; (b) em Q4/Q9, o mesmo código de erro 30 cobre três condições, e a dedupe por `numero_pedido_ecommerce` é marcada como inferred (não documented), o que impede afirmar com proveniência plena qual campo dispara a rejeição. Q6 não tem resposta no material: nenhuma constraint liga `id_ecommerce` a `numero_pedido_ecommerce`.
