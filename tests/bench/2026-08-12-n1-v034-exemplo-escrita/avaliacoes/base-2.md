# Avaliação — questionário

## Q1

O request de `incluir-pedido` é um POST form-encoded para `https://api.tiny.com.br/api2/pedido.incluir.php` com três parâmetros de envelope fora do payload: `token` (string), `formato` (enum, valor `json`) e `pedido` (payload XML ou JSON serializado como campo do form). O material afirma: summary "Inclui novos pedidos de venda no sistema (payload XML ou JSON form-encoded)" (`tests/tiny/modelos/incluir-pedido.md:17`) e a tabela de envelope lista `token`, `formato` (`enum: [json]`) e `pedido` (`xml/json`), todos obrigatórios (`tests/tiny/modelos/incluir-pedido.md:26-28`). A serialização exata byte-a-byte do corpo (ex.: chaves do form) não é transcrita; o material apenas referencia os exemplos reais da fonte: "Exemplo de Parâmetro XML/JSON Simplificado e Completo; Exemplo de Chamada com XML/REST com JSON" (`tests/tiny/modelos/incluir-pedido.md:182`).

## Q2

POST form-encoded para `https://api.tiny.com.br/api2/contato.incluir.php` com envelope `token` + `formato` + parâmetro `contato`, cujo valor serializado na prática é a estrutura aninhada `{"contatos":[{"contato":{...}}]}` — ou seja, um array de lote `contatos[]` em que cada elemento envolve o objeto sob a chave `contato`. Citações: tabela de envelope (`tests/tiny/modelos/incluir-contato.md:24-25`): "`contato` | object | sim | 'Estrutura de dados do contato conforme layout' — na prática `{"contatos":[{"contato":{...}}]}` (exemplos curl/PHP da fonte)"; path do endpoint (`tests/tiny/modelos/incluir-contato.md:12`); auth "token estático form-encoded" (`tests/tiny/modelos/incluir-contato.md:56`). O material não reproduz o corpo literal do exemplo curl/PHP, só o referencia (`tests/tiny/modelos/incluir-contato.md:87`).

## Q3

Três campos obrigatórios: `sequencia` (int — "identificar cada contato" no retorno), `nome` (string 50) e `situacao` (string 1, enum [A, I, S]). Citações: lista de campos principais marca os três como **obrigatório** (`tests/tiny/modelos/incluir-contato.md:31`); constraint Requires: "fields: [sequencia, nome, situacao], evidence: ocorrência 'obrigatório' (tabela Campos principais)" (`tests/tiny/modelos/incluir-contato.md:71-73`).

## Q4

O pedido é rejeitado com erro de duplicata: `codigo_erro = 30`, com mensagem do tipo "Pedido com número LOJA-2024-5678 já existe"; a ação recomendada é obter o pedido existente em vez de re-incluir e não retentar com o mesmo número. Citações: nota do campo "duplicata rejeitada (ver errors)" (`tests/tiny/modelos/incluir-pedido.md:43`); entrada de erro "codigo_erro = 30 — pedido duplicado (numero_pedido_ecommerce já existe) — action: obter o pedido existente em vez de re-incluir; não retentar com o mesmo número" (`tests/tiny/modelos/incluir-pedido.md:164-167`).

## Q5

O material lista três side effects documentados (`tests/tiny/modelos/incluir-pedido.md:140-143`):

1. **Atualiza o cadastro do cliente por padrão** (`atualizar_cliente` padrão "S" — "Por padrão, os dados do cliente são atualizados"). Neutralização documentada: enviar `cliente.atualizar_cliente = "N"` (enum [S, N], default "S" — `tests/tiny/modelos/incluir-pedido.md:61`).
2. **Cria marcador automaticamente se a descrição não existir** ("(cria novo se não existir)"). Neutralização: NÃO CONSTA — o material não indica flag para desligar; a única mitigação implícita é não enviar `marcadores[]` ou usar apenas `marcador.id` de marcador existente (`tests/tiny/modelos/incluir-pedido.md:87-88`), mas isso não está afirmado como neutralização.
3. **Campos de código (`cliente.codigo`, `item.codigo`) buscam registros existentes e carregam dados adicionais do banco**. Neutralização: NÃO CONSTA de forma explícita; implicitamente, não informar os campos de código evita o efeito, mas o material não o afirma.

## Q6

NÃO CONSTA. O material registra explicitamente como lacuna: "L-INC-1 — efeito de `id_ecommerce`/`ecommerce`/`numero_pedido_ecommerce` em combinação (dedupe? acoplamento?) não documentado nesta página; só a rejeição de duplicata por `numero_pedido_ecommerce` é evidenciada" (`tests/tiny/modelos/incluir-pedido.md:204`). O campo `id_ecommerce` tem nota "efeito não documentado → lacuna L-INC-1" (`tests/tiny/modelos/incluir-pedido.md:44`).

## Q7

- **Datas:** formato `dd/mm/aaaa`. Em incluir-pedido: `data_pedido` "format: data dd/mm/aaaa" (`tests/tiny/modelos/incluir-pedido.md:40`); demais datas marcadas apenas "(data)". Em incluir-contato: `data_nascimento` "(dd/mm/aaaa, nota 2)" (`tests/tiny/modelos/incluir-contato.md:32`).
- **Decimais:** ponto (".") como separador decimal. Em incluir-pedido: `item.quantidade` "decimal ... ('.' como separador)" (`tests/tiny/modelos/incluir-pedido.md:76`). Em incluir-contato: `limite_credito` "decimal, '.' separador, nota 6" (`tests/tiny/modelos/incluir-contato.md:36`).

## Q8

NÃO CONSTA. Nenhum dos dois artefatos menciona endpoint ou modo de validação/preview/match nativo (dry-run, simulação, homologação). Os irmãos citados são operacionais (obter, alterar, pesquisa, lancar-estoque, lancar-contas — arestas em `tests/tiny/modelos/incluir-pedido.md:189-200` e `tests/tiny/modelos/incluir-contato.md:94-101`), sem função de validação.

## Q9

Não — o código 30 tem múltiplos significados, distinguíveis apenas pela mensagem de texto. O material lista três condições distintas com `codigo_erro = 30` em `incluir-pedido` (`tests/tiny/modelos/incluir-pedido.md:156-167`): (a) "cliente não encontrado pelo código" (evidência "Cliente com código CLI999 não encontrado"); (b) "produto sem estoque disponível" (evidência "Produto PROD-001 sem estoque disponível"); (c) "pedido duplicado (numero_pedido_ecommerce já existe)" (evidência "Pedido com número LOJA-2024-5678 já existe"). A tabela completa de códigos de erro está fora da doc — lacuna L-INC-3 (`tests/tiny/modelos/incluir-pedido.md:206`).

## Q10

Token estático enviado como parâmetro `token` do próprio request form-encoded (mesmo envelope dos dados), em toda chamada. Em incluir-pedido: "`token` | string | sim | ... (auth)" na tabela de envelope (`tests/tiny/modelos/incluir-pedido.md:26`) e metadado `auth: "token estático como parâmetro form-encoded em toda chamada" — documented (tabela Parâmetros)` (`tests/tiny/modelos/incluir-pedido.md:146`); a descrição do token é "Chave gerada para identificar sua empresa" (`tests/tiny/modelos/incluir-pedido.md:30`). Em incluir-contato: `token / formato` obrigatórios no envelope (`tests/tiny/modelos/incluir-contato.md:24`) e `auth: "token estático form-encoded" — documented` (`tests/tiny/modelos/incluir-contato.md:56`). Token inválido gera `codigo_erro = 2` / "token invalido" em ambos (`tests/tiny/modelos/incluir-pedido.md:148-151`, `tests/tiny/modelos/incluir-contato.md:58-61`).

## Notas

- A serialização exata dos requests (Q1/Q2) é dada apenas por referência a exemplos da fonte ("reais da fonte"), sem transcrição do corpo literal; a estrutura do envelope e, no caso de contato, o aninhamento `contatos[].contato`, estão claros.
- Q5 ficou parcial: o material documenta os side effects, mas neutralização explícita só existe para o de atualização de cliente.
- Q8: respondi NÃO CONSTA porque o material não menciona validação/preview; não descartei a possibilidade de existir em endpoints fora do material fornecido.
