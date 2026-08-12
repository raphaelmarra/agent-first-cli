# Avaliação blind — braço candidato (cand-3)

## Q1

POST `https://api.tiny.com.br/api2/pedido.incluir.php` com corpo `application/x-www-form-urlencoded`: parâmetros `token=SEU_TOKEN`, `formato=json` e o payload (JSON ou XML) **url-encoded no parâmetro `pedido`**, na forma `--data-urlencode "pedido=<JSON do pedido>"`. O payload JSON é envelopado num objeto raiz `{"pedido": {...}}`; dentro dele, itens/parcelas/marcadores são arrays de objetos-wrapper (`{"item": {...}}`, `{"parcela": {...}}`, `{"marcador": {...}}`).

Citação: `incluir-pedido.md:84` ("A API recebe `application/x-www-form-urlencoded` com o payload (XML ou JSON) url-encoded no parâmetro `pedido`"), exemplo curl em `incluir-pedido.md:88-94`, payload verbatim em `incluir-pedido.md:98-142`, nota de envelopamento em `incluir-pedido.md:144`.

## Q2

POST `https://api.tiny.com.br/api2/contato.incluir.php` form-encoded com parâmetros `token`, `formato=json` e o JSON serializado **no parâmetro `contato`**; o envelopamento real é `{"contatos":[{"contato":{...}}]}` (array `contatos` de wrappers `{"contato": {...}}`, suportando lote). Detalhe: `tipos_contato`, dentro do contato, é array de objetos soltos `{"tipo": ...}`, sem wrapper.

Citação: `incluir-contato.md:84` ("Forma no fio: POST form-encoded com o JSON serializado no parâmetro `contato`; envelopamento real é `{"contatos":[{"contato":{...}}]}`"), exemplo curl verbatim em `incluir-contato.md:87-89`, nota sobre `tipos_contato` em `incluir-contato.md:123`.

## Q3

Três campos obrigatórios no objeto contato: `sequencia` (int — "chave de correlação request↔response"), `nome` (string, 50) e `situacao` (enum A/I/S). Todos os demais (codigo, fantasia, tipo_pessoa, cpf_cnpj, endereços etc.) são opcionais. No envelope, `token`, `contato` e `formato` também são obrigatórios.

Citação: `incluir-contato.md:140` (`sequencia ... required: true`), `incluir-contato.md:142` (`nome ... required: true`), `incluir-contato.md:146` (`situacao ... required: true`), envelope em `incluir-contato.md:131-135`. Corroborado pelo erro "Campo obrigatório não informado: nome" em `incluir-contato.md:52`.

## Q4

O envio é **rejeitado** com erro: `status_processamento=2`, `codigo_erro=30`, mensagem "Pedido com número LOJA-2024-5678 já existe"; ação corretiva sugerida: não reenviar e obter o pedido existente. Ressalva registrada no próprio modelo: a rejeição de duplicata é documented, mas a atribuição do mecanismo de dedupe ao campo `numero_pedido_ecommerce` é **inferred** (correlação de valor nos exemplos) — a fonte não declara a chave de dedupe.

Citação: `incluir-pedido.md:33` ("duplicidade de numero_pedido_ecommerce é rejeitada com erro"), `incluir-pedido.md:59` (linha da tabela de erros), `incluir-pedido.md:42-43` (idempotent: false + nota de proveniência inferred).

## Q5

Três side effects documentados:

- **Escrita fantasma em cliente**: por padrão os dados do cliente são atualizados no cadastro (`atualizar_cliente = "S"`). Neutralização: enviar `cliente.atualizar_cliente = "N"` (campo enum S/N, default S documentado).
- **Criação fantasma de marcador**: marcadores não encontrados são criados automaticamente. Como neutralizar: NÃO CONSTA.
- **Leitura+merge via campos de código**: `cliente.codigo`, `item.codigo` etc. disparam busca de registros existentes e carregam dados adicionais do banco. Como neutralizar: NÃO CONSTA.

Citação: `incluir-pedido.md:34-37` (lista de side_effects), `incluir-pedido.md:192` (`cliente.atualizar_cliente ... default: S` com evidence "'\"S\" (Sim) ou \"N\" (Não) - padrão \"S\"'").

## Q6

NÃO CONSTA. As constraints modeladas no endpoint são: Requires (intermediador → nome+cnpj), Requires (pagamento_integrado → 5 campos) e relational (id_vendedor/nome_vendedor) — nenhuma envolve `id_ecommerce` e `numero_pedido_ecommerce`. Os dois campos aparecem apenas como campos independentes (ambos opcionais, classificados como blocking-key por inferência de naming), sem constraint entre eles.

Citação: `incluir-pedido.md:64-80` (lista completa de constraints), `incluir-pedido.md:165-166` (os dois campos, sem relação declarada).

## Q7

Datas em `dd/mm/aaaa`; decimais com ponto (`.`) como separador. Em incluir-pedido: "Formatos globais (documented, seção 'Notas Importantes'): datas `dd/mm/aaaa`; decimais com `.`" — e formatos repetidos por campo (`data_pedido`, `parcela.data`, `item.quantidade`, `valor_unitario` etc.). Em incluir-contato: `data_nascimento` em `dd/mm/aaaa` (nota "(2)") e "Valores decimais devem usar `.` como separador decimal" (nota "(6)", ex.: `limite_credito`).

Citação: `incluir-pedido.md:149`, `incluir-pedido.md:221-222`, `incluir-pedido.md:240-241`; `incluir-contato.md:127`, `incluir-contato.md:158`, `incluir-contato.md:197`.

## Q8

Não. Ambos os endpoints declaram `papel: null` com a nota "nenhuma evidência documented de endpoint nativo de validação/preview/match". Entre os irmãos referenciados (stubs externos) também não há nenhum endpoint de validação/preview/match modelado — há apenas stubs de pesquisa (pesquisar-contatos, pesquisar-produtos, pesquisar-vendedores), obtenção e tabelas, todos com evidência de existência apenas.

Citação: `incluir-pedido.md:41`, `incluir-contato.md:39`, stubs em `incluir-pedido.md:312-323` e `incluir-contato.md:242-249`.

## Q9

Não. O código 30 aparece com **pelo menos três significados distintos** na tabela de erros, todos com `status_processamento=2`: "Cliente com código CLI999 não encontrado", "Produto PROD-001 sem estoque disponível" e "Pedido com número LOJA-2024-5678 já existe" — ou seja, é um código genérico de erro de negócio/validação por registro; o significado específico vem na mensagem. A tabela completa de códigos não está documentada (lacuna L6).

Citação: `incluir-pedido.md:57-59` (três linhas com `codigo_erro=30`), `incluir-pedido.md:334` (L6: "valores 2, 30, 31 vistos em exemplos, sem tabela completa").

## Q10

Token estático enviado **a cada request** como parâmetro form-encoded obrigatório `token` (junto de `formato` e do payload). Evidence idêntica nos dois modelos: tabela 'Parâmetros' ("token | string | obrigatório | Chave gerada para identificar sua empresa") e exemplos de chamada com `-d "token=SEU_TOKEN"` e Content-Type `application/x-www-form-urlencoded`. Não há header de autorização — a auth vai no corpo form-encoded.

Citação: `incluir-pedido.md:45-46` (auth + provenance), `incluir-pedido.md:154` (campo `token` required), `incluir-pedido.md:89-93` (exemplo curl); `incluir-contato.md:41-42`, `incluir-contato.md:132`, `incluir-contato.md:87-89`.

## Notas

Material legível e autossuficiente: ambos os arquivos trazem exemplos serializados verbatim, tabelas de erros e campos com proveniência por item, o que permitiu responder 9 das 10 perguntas com âncora direta. Única ausência real: constraint entre `id_ecommerce` e `numero_pedido_ecommerce` (Q6) — os campos existem mas nenhuma relação entre eles é declarada. Pontos que exigiram leitura atenta: (a) a distinção documented/inferred na atribuição da dedupe a `numero_pedido_ecommerce` (Q4) está em comentários yaml longos; (b) os três significados do código 30 (Q9) estão em linhas separadas da tabela de erros, fáceis de ler como redundância; (c) em Q5, só um dos três side effects tem neutralização documentada — os outros dois ficam sem resposta no material.
