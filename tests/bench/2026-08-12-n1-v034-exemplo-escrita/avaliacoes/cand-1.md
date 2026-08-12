# Avaliação — cand-1

Material avaliado: `candidato-v034/incluir-pedido.md` e `candidato-v034/incluir-contato.md`. Citações no formato `arquivo:linha`.

## Q1 — Forma serializada exata do request de `incluir-pedido`

POST `https://api.tiny.com.br/api2/pedido.incluir.php` com body `application/x-www-form-urlencoded`; o payload (XML ou JSON) vai url-encoded no parâmetro form `pedido`, junto de `token` e `formato=json`. Forma no fio (incluir-pedido.md:86-94):

```bash
curl -X POST https://api.tiny.com.br/api2/pedido.incluir.php \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "token=SEU_TOKEN" \
  -d "formato=json" \
  --data-urlencode "pedido=<JSON do pedido>"
```

Envelopamento do payload: objeto raiz `{"pedido": {...}}`; arrays internos usam objetos-wrapper por elemento — `{"item": {...}}`, `{"parcela": {...}}`, `{"marcador": {...}}` (incluir-pedido.md:144). Todos os valores do exemplo são strings, inclusive numéricos e datas (incluir-pedido.md:98-142). "A API recebe `application/x-www-form-urlencoded` com o payload (XML ou JSON) url-encoded no parâmetro `pedido`" (incluir-pedido.md:84).

## Q2 — Forma serializada exata do request de `incluir-contato`

POST form-encoded com o JSON serializado no parâmetro form `contato`; envelopamento real `{"contatos":[{"contato":{...}}]}` (lote). Forma no fio verbatim (incluir-contato.md:84-89):

```bash
curl -X POST https://api.tiny.com.br/api2/contato.incluir.php \
  -d "token=SEU_TOKEN&formato=json&contato={\"contatos\":[{\"contato\":{\"sequencia\":\"1\",\"nome\":\"Contato Teste\",\"situacao\":\"A\"}}]}"
```

Ressalva de envelopamento documentada: `tipos_contato` dentro do contato é array de objetos soltos (`{"tipo": ...}`), sem o wrapper `{"contato": ...}` do nível raiz (incluir-contato.md:123). Lacuna L7 registra que suporte a XML neste endpoint não é documentado (todos os exemplos são JSON; incluir-contato.md:261).

## Q3 — Campos mínimos para cadastrar um contato

Três campos com `required: true` no objeto contato:

- `sequencia` (int) — "obrigatório para identificar cada contato no retorno" (incluir-contato.md:140);
- `nome` (string) — confirmado também pelo erro `codigo_erro=6` "Campo obrigatório não informado: nome" (incluir-contato.md:142, 52);
- `situacao` (enum A/I/S) (incluir-contato.md:146).

Além disso, no envelope: `token`, `contato` e `formato` são obrigatórios (incluir-contato.md:131-135). Todos os demais campos do contato constam como `required: false` ou `condicional`.

## Q4 — `numero_pedido_ecommerce` duplicado

O request é rejeitado (não deduplicado silenciosamente): retorno com `status_processamento=2`, `codigo_erro=30`, mensagem "Pedido com número LOJA-2024-5678 já existe"; ação corretiva sugerida: "Não reenviar; obter o pedido existente" (incluir-pedido.md:59). O modelo marca `idempotent: false` — "reenvio com mesmo numero_pedido_ecommerce é REJEITADO" (incluir-pedido.md:42). Ressalva registrada: a rejeição de duplicata é documented, mas a atribuição do mecanismo de dedupe ao campo `numero_pedido_ecommerce` é inferred (correlação de valor), e o comportamento de reenvio SEM o campo não é documentado (lacuna L8) (incluir-pedido.md:43-44).

## Q5 — Side effects de `incluir-pedido` e neutralização

Três side effects documentados (incluir-pedido.md:34-37):

1. **Escrita fantasma em cliente** — por padrão os dados do cliente são atualizados no cadastro (`atualizar_cliente = "S"`). Neutralização consta no material: enviar `cliente.atualizar_cliente = "N"` (enum [S, N], default S, documented; incluir-pedido.md:192).
2. **Criação fantasma de marcador** — marcadores não encontrados são criados automaticamente (incluir-pedido.md:36). Neutralização explícita: NÃO CONSTA (implicitamente, não enviar `marcador.descricao` inexistente; o campo `marcador.id` referencia marcador existente — incluir-pedido.md:230-231).
3. **Leitura+merge via campos de código** — `cliente.codigo`, `item.codigo` etc. disparam busca de registros existentes e carregam dados adicionais do banco (incluir-pedido.md:37). Neutralização documentada: NÃO CONSTA.

## Q6 — Constraint entre `id_ecommerce` e `numero_pedido_ecommerce`

NÃO CONSTA uma constraint explícita entre os dois campos. A seção Constraints lista apenas: Requires de `intermediador`, Requires de `pagamentos_integrados` e relational `id_vendedor`/`nome_vendedor` (incluir-pedido.md:63-80). Os dois campos aparecem individualmente como `slot: informable, match_role: blocking-key` (provenance inferred; incluir-pedido.md:165-166) e são mencionados juntos apenas em `when_to_use`: "Criar um pedido de venda novo (inclusive vindo de e-commerce, via numero_pedido_ecommerce/id_ecommerce)" (incluir-pedido.md:32) — sem regra de co-obrigatoriedade ou exclusividade documentada.

## Q7 — Formatos de data e decimal

- Datas: `dd/mm/aaaa` — "Formatos globais (documented, seção 'Notas Importantes'): datas `dd/mm/aaaa`" (incluir-pedido.md:149); em contato, `data_nascimento` em `dd/mm/aaaa` por nota de rodapé "(2)" (incluir-contato.md:127).
- Decimais: ponto (`.`) como separador — "decimais com `.` ('Use ponto (.) para valores decimais')" (incluir-pedido.md:149); em contato, nota "(6) Valores decimais devem usar `.` como separador decimal" (incluir-contato.md:127). Ex.: `quantidade` "usa `.` como separador" (incluir-pedido.md:221).

## Q8 — Validação/preview/match nativo

Não nos dois endpoints modelados: `papel: null` em ambos, com o comentário "nenhuma evidência documented de endpoint nativo de validação/preview/match" (incluir-pedido.md:41; incluir-contato.md:39). Entre os irmãos (stubs externos, evidência de existência apenas) há endpoints de **pesquisa** que os modelos usam como pré-resolução — `pesquisar-contatos`, `pesquisar-produtos`, `pesquisar-vendedores` (incluir-pedido.md:299-307; incluir-contato.md:234-236) — e endpoints de tabelas (`lista-municipios`, `lista-paises`, `codigos-erros`; incluir-pedido.md:318-322), mas nenhum endpoint de validação/preview do payload em si consta.

## Q9 — Código de erro 30: significado único?

Não. No modelo de incluir-pedido, `codigo_erro=30` (sempre com `status_processamento=2`) aparece com **três** condições distintas documentadas (incluir-pedido.md:57-59):

- "Cliente com código CLI999 não encontrado";
- "Produto PROD-001 sem estoque disponível";
- "Pedido com número LOJA-2024-5678 já existe".

Ou seja, o código 30 é genérico (erro de negócio/validação por registro); a discriminação fica na mensagem. Adicionalmente, a tabela completa de códigos não está nas fontes — lacuna L6 (incluir-pedido.md:334). Em incluir-contato o código 30 não aparece (lá: 2 = token inválido, 6 = campo obrigatório; incluir-contato.md:51-52).

## Q10 — Autenticação em cada chamada

Token estático enviado a cada request como parâmetro form-encoded obrigatório:

- incluir-pedido: "token estático por request, parâmetro form-encoded obrigatório" — evidence: tabela 'Parâmetros' ("token | string | obrigatório | Chave gerada para identificar sua empresa") e exemplos com `-d "token=SEU_TOKEN"` (incluir-pedido.md:45-46; campo em incluir-pedido.md:154).
- incluir-contato: idem — exemplo `-d "token=SEU_TOKEN&formato=json&contato=..."` (incluir-contato.md:41-42; campo em incluir-contato.md:132).

Token inválido retorna `status_processamento=1`, `codigo_erro=2`, "token invalido" (incluir-pedido.md:55; incluir-contato.md:51). Não consta header de autorização nem outro esquema (OAuth, assinatura etc.).

## Notas

Material legível e bem ancorado: quase toda afirmação carrega provenance + evidence com âncora literal, o que facilita a verificação. Dois pontos de atenção na leitura: (a) em incluir-pedido há divergência intra-fonte registrada (`telefone` nos exemplos vs `fone` na tabela — lacuna L7) sem variante escolhida, então o nome do campo de telefone fica ambíguo; (b) várias respostas dependem de distinguir o que é `documented` do que é `inferred` (ex.: atribuição da dedupe a `numero_pedido_ecommerce`), distinção que o material faz explicitamente, mas que exige leitura dos comentários de proveniência.
