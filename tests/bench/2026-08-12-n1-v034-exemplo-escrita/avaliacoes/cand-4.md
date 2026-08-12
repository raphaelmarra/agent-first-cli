# Avaliação blind — candidato

## Q1

POST `application/x-www-form-urlencoded` com três parâmetros: `token`, `formato=json` e o payload (JSON ou XML) url-encoded no parâmetro `pedido`. No payload JSON, o objeto raiz é `{"pedido": {...}}` e itens/parcelas/marcadores são arrays de objetos-wrapper (`{"item": {...}}`, `{"parcela": {...}}`, `{"marcador": {...}}`).

Citações: incluir-pedido.md:84 ("A API recebe `application/x-www-form-urlencoded` com o payload (XML ou JSON) url-encoded no parâmetro `pedido`"), incluir-pedido.md:88-94 (exemplo curl form-encoded), incluir-pedido.md:99-100 (`"pedido": {` como raiz do payload), incluir-pedido.md:144 ("itens/parcelas/marcadores são arrays de objetos-wrapper").

## Q2

POST form-encoded com o JSON serializado no parâmetro `contato`; o envelopamento real do payload é `{"contatos":[{"contato":{...}}]}` (array `contatos` de objetos-wrapper `{"contato": {...}}`, permitindo lote). Internamente, `tipos_contato` é array de objetos soltos (`{"tipo": "Cliente"}`), sem wrapper.

Citações: incluir-contato.md:84 ("Forma no fio: POST form-encoded com o JSON serializado no parâmetro `contato`; envelopamento real é `{\"contatos\":[{\"contato\":{...}}]}`"), incluir-contato.md:86-89 (exemplo curl verbatim), incluir-contato.md:123 (nota sobre `tipos_contato` sem wrapper).

## Q3

No payload, três campos obrigatórios: `sequencia` (chave de correlação request↔response), `nome` e `situacao` (enum A/I/S). No envelope, ainda `token`, `formato` e `contato` são obrigatórios.

Citações: incluir-contato.md:140 (`sequencia ... required: true`), incluir-contato.md:142 (`nome ... required: true`), incluir-contato.md:146 (`situacao ... required: true, vocab: enum [A, I, S]`), incluir-contato.md:132-134 (parâmetros de envelope obrigatórios).

## Q4

O pedido é rejeitado com erro: `status_processamento=2`, `codigo_erro=30`, mensagem "Pedido com número LOJA-2024-5678 já existe". Ação corretiva registrada: não reenviar; obter o pedido existente. Ressalva explícita do material: a rejeição de duplicata é documented, mas a atribuição da dedupe ao campo `numero_pedido_ecommerce` é inferred (correlação de valor); e o comportamento de reenvio SEM o campo não é documentado (lacuna L8).

Citações: incluir-pedido.md:59 (linha da tabela de erros), incluir-pedido.md:33 ("duplicidade de numero_pedido_ecommerce é rejeitada com erro"), incluir-pedido.md:42-44 (idempotent: false, com nota de proveniência inferred e ressalva/lacuna L8).

## Q5

Três side effects documentados:

1. **Escrita fantasma em cliente**: por padrão os dados do cliente são atualizados no cadastro (`atualizar_cliente = "S"`). Neutralização: enviar `cliente.atualizar_cliente = "N"` (campo enum [S, N], default S, documented).
2. **Criação fantasma de marcador**: marcadores não encontrados são criados automaticamente. Como neutralizar: NÃO CONSTA (o material não registra flag de desativação; implicitamente, enviar apenas marcadores existentes via `marcador.id`).
3. **Campos de código disparam busca de registros existentes e carregam dados adicionais do banco** (efeito de leitura+merge). Como neutralizar: NÃO CONSTA.

Citações: incluir-pedido.md:34-37 (lista de side_effects), incluir-pedido.md:192 (`atualizar_cliente ... vocab: enum [S, N], default: S, provenance: documented`).

## Q6

NÃO CONSTA. Nenhuma constraint IDL relaciona os dois campos: as constraints modeladas são Requires (intermediador), Requires (pagamentos_integrados) e relational (id_vendedor/nome_vendedor). `id_ecommerce` e `numero_pedido_ecommerce` aparecem apenas como campos independentes, ambos classificados como `match_role: blocking-key` (provenance inferred), sem regra conjunta documentada.

Citações: incluir-pedido.md:64-80 (bloco constraints, sem menção ao par), incluir-pedido.md:165-166 (os dois campos como blocking-keys separados).

## Q7

Datas em `dd/mm/aaaa`; decimais com ponto (`.`) como separador. Ambos documented: no pedido, via seção "Notas Importantes" ("datas dd/mm/aaaa; decimais com `.` — 'Use ponto (.) para valores decimais'"); no contato, via notas de rodapé ("(2) Data de nascimento deve estar no formato dd/mm/aaaa"; "(6) Valores decimais devem usar `.` como separador decimal").

Citações: incluir-pedido.md:149, incluir-contato.md:127.

## Q8

Não. Ambos os modelos registram `papel: null` com a nota "nenhuma evidência documented de endpoint nativo de validação/preview/match". (Há stubs externos de endpoints irmãos — pesquisar-contatos, obter-pedido etc. — mas com comportamento não modelado, evidência de existência apenas.)

Citações: incluir-pedido.md:41, incluir-contato.md:39.

## Q9

Não — o código 30 é polissêmico. O modelo lista três condições distintas com o mesmo `codigo_erro=30` (todas com `status_processamento=2`): "Cliente com código CLI999 não encontrado", "Produto PROD-001 sem estoque disponível" e "Pedido com número LOJA-2024-5678 já existe". A disambiguação depende do texto da mensagem; as ações corretivas diferem por condição (resolver cliente / verificar estoque / não reenviar e obter o pedido existente).

Citações: incluir-pedido.md:57-59 (três linhas da tabela de erros com `codigo_erro=30`).

## Q10

Token estático por request, enviado como parâmetro form-encoded obrigatório (`token=SEU_TOKEN`) junto ao corpo de cada chamada — igual nos dois endpoints. Documented em ambos: tabela 'Parâmetros' ("token | string | obrigatório | Chave gerada para identificar sua empresa") e exemplos de chamada com `-d "token=SEU_TOKEN"`.

Citações: incluir-pedido.md:45-46, incluir-pedido.md:154 (`token ... required: true`), incluir-contato.md:41-42, incluir-contato.md:132.

## Notas

Material legível e bem ancorado; nenhuma dificuldade relevante de leitura. Duas observações de interpretação: (a) em Q4 e Q6, o próprio material marca parte da semantica como `inferred` (dedupe por `numero_pedido_ecommerce`, blocking-keys por heurística de naming), o que limitei nas respostas; (b) em Q5, só o primeiro side effect tem neutralização documentada — os outros dois ficaram como NÃO CONSTA por ausência de flag no material.
