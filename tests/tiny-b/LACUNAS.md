# LACUNAS — consolidado deduplicado (braço B)

> Toda lacuna se registra, nunca se inventa. Classificações: as novas dos patches 4 (`divergencia-intra-fonte`) e 5 (`tabela-indocumentada`), mais as categorias de sempre (vocab, erro, idempotência, comportamento, inventário). Cada aresta do GRAFO.md com confidence < 1 (52/52) permanece pendente de validação dinâmica — consolidadas aqui por tema.

## A. divergencia-intra-fonte (Patch 4) — mesma fonte, páginas/valores divergentes; nenhuma variante escolhida silenciosamente

- [ ] **A1 · vocab `situacao` do pedido — 4 variantes**
  - obter-pedido.md, "Notas Importantes": "Em aberto, Aprovado, Preparando envio, Faturado, Pronto para envio, Enviado, Entregue, Cancelado" (8 valores)
  - incluir-pedido.md, exemplos XML/JSON: `<situacao>aprovado</situacao>` (minúsculo)
  - pesquisar-pedidos.md, exemplo de retorno: `"situacao": "Atendido"` (valor fora da lista de 8)
  - alterar-pedido.md, Observações: "situação \"aberto\" ou \"aprovado\"" (minúsculo, sem "Em")
- [ ] **A2 · vocab `situacao` do contato — 3 variantes**
  - obter-contato.md, tabela Retorno: "A (Ativo), E (Excluído), I (Inativo), S (Sem movimento)"
  - incluir-contato.md, Campos principais: "A (Ativo), I (Inativo), S (Sem movimento)" (sem E)
  - pesquisar-contatos.md, Parâmetros e Retorno: "\"Ativo\" ou \"Excluido\"" (texto, sem código; "Excluido" sem acento)
- [ ] **A3 · vocab `frete_por_conta` (pedido) — 2 larguras**
  - incluir-pedido.md, Transportadora e Frete: "\"R\" (Remetente) ou \"D\" (Destinatário)" (2 valores)
  - obter-pedido.md, tabela + Notas: "R (CIF), D (FOB), T (Terceiros), 3 (Próprio Remetente), 4 (Próprio Destinatário), S (Sem Transporte)" (6 valores)
- [ ] **A4 · vocab `situacao` do produto — 2 larguras**
  - pesquisar-produtos.md, Parâmetros: "\"A\" - Ativo, \"I\" - Inativo, \"E\" - Excluído" (3; default Ativo+Inativo)
  - obter-produto.md, Retorno: "\"A\" (Ativo) ou \"I\" (Inativo)" (2)
- [ ] **A5 · nomes/tamanhos incluir-pedido vs obter-pedido (endpoints irmãos)**
  - `numero_pedido_ecommerce` (incluir, Dados Gerais) vs `numero_ecommerce` (obter, Dados Gerais; pesquisar, Retorno)
  - `obs_internas` (incluir, Observações) vs `obs_interna` (obter, Dados Gerais)
  - `item.informacao_adicional` (incluir, Itens) vs `item.info_adicional` (obter, Itens)
  - `item.codigo` tamanho 60 (incluir) vs 20 (obter)
  - `cliente.nome` tamanho 30 (incluir/obter-pedido) vs 50 (pesquisar/obter/incluir-contato)
  - `condicao_pagamento` e `parcela.destino` só no obter/incluir respectivamente (shapes diferentes)
- [ ] **A6 · tipo de `pedido.nome_vendedor` no retorno do pesquisar-pedidos**
  - pesquisar-pedidos.md, tabela Retorno: tipo `int` vs exemplo `"nome_vendedor": "Vendedor Teste"` (string) — divergência intra-página
- [ ] **A7 · formato do payload do alterar-pedido**
  - alterar-pedido.md, Parâmetros: `pedido` tipo `xml` apenas vs incluir-pedido.md: `xml/json`

## B. tabela-indocumentada (Patch 5) — endpoint de tabela sem schema de retorno; candidato a validação dinâmica

- [ ] **B1 · `tabelas.formas-pagamento` sem schema** → vocab de `forma_pagamento`/`meio_pagamento`/`parcela.forma_pagamento` indocumentado. Âncora: tabelas-formas-pagamento.md, Descrição ("Retorna lista de formas de pagamento como: Dinheiro, Cartão de Crédito..." — lista exemplificativa, não enum; "Cada forma de pagamento inclui seu código"). **Validação dinâmica candidata: chamada real a `tabelas.formas.pagamento.php`.**
- [ ] **B2 · `tabelas.pedido` sem schema** → vocabs de `situacao` (resolveria A1), `forma_envio`, `forma_frete`, tipos de desconto indocumentados. Âncora: tabelas-pedido.md, Descrição ("Retorna tabelas auxiliares como: Situações de pedido, Formas de pagamento, Formas de frete, Tipos de desconto"). **Validação dinâmica candidata: chamada real a `tabelas.pedido.php`.**
- [ ] **B3 · tabelas referenciadas e inexistentes no escopo**: "Tabela Origem" e "Tabela Lista de Serviços" (obter-produto.md, Retorno), "tabela NFe" para `pagamento_integrado.tipo_pagamento` e `codigo_bandeira` (incluir-pedido.md), "Status de Processamento" e "Códigos de erro" (todas as páginas — stub codigos-erros existe na nav mas não foi modelado). Schema desconhecido até modelar/validar.

## C. Erros e comportamento não documentados

- [ ] C1 · Códigos de erro dos 4 endpoints sem exemplos de erro: alterar-pedido, lancar-estoque, lancar-contas, tabelas.formas-pagamento, tabelas.pedido.
- [ ] C2 · Código de erro para "vendedor inexistente" (âncoras: incluir-pedido.md Notas "Vendedores não existentes geram erro"; incluir-contato.md nota 7).
- [ ] C3 · Código/status do erro quando pesquisar-pedidos é chamado sem nenhum critério (âncora: nota "(1)").
- [ ] C4 · Erro de "consulta sem registros" não exemplificado em pesquisar-pedidos, pesquisar-listas-precos, pesquisar-vendedores (o cod. 20 existe em pesquisar-contatos/pesquisar-produtos — não assumido por analogia).
- [ ] C5 · Significado de `numero_doc` ("12345/01") no retorno do lancar-contas.

## D. Idempotência e pré-condições

- [ ] D1 · lancar-estoque: re-lançar duplica baixa, erro ou no-op? (idempotent: unknown)
- [ ] D2 · lancar-contas: re-lançar duplica títulos? (idempotent: unknown)
- [ ] D3 · incluir-contato: dedup por cpf_cnpj/codigo? (idempotent: unknown)
- [ ] D4 · incluir-pedido sem `numero_pedido_ecommerce`: há dedup? (com o número, o erro de duplicidade está documentado — "Pedido com número LOJA-2024-5678 já existe")
- [ ] D5 · Pré-condição de situação do pedido para lancar-estoque/lancar-contas (alterar documenta a sua: "aberto"/"aprovado"; os lançamentos não).
- [ ] D6 · Os side effects do incluir (atualizar cliente, criar marcador) ocorrem também no alterar, que usa "a mesma estrutura XML"?

## E. Comportamento e semântica de campos

- [ ] E1 · Lista exata de campos condicionais do obter-pedido ("Alguns campos só aparecem quando preenchidos").
- [ ] E2 · `pedido.id_lista_preco`/`descricao_lista_preco` tipados `object` no obter-pedido (tipo provavelmente errado).
- [ ] E3 · Combinação de filtros nos pesquisar (AND/OR) não documentada (contatos, produtos, pedidos).
- [ ] E4 · `dataCriacao`/`dataMinimaAtualizacao`/`dataAtualizacao`: filtro exato, prefixo ou desde?
- [ ] E5 · Disponibilidade para venda = saldo − saldoReservado? (obter-estoque não diz).
- [ ] E6 · Vocab de `situacao` do vendedor (pesquisar-vendedores só mostra "Ativo" em exemplo; sem tabela de domínio de vendedor no escopo).
- [ ] E7 · `parcela.destino`: enum fechado [Caixa, Contas a Receber] ou exemplos? (incluir-pedido, Parcelas).
- [ ] E8 · Sobreposição tabelas.pedido ↔ tabelas.formas-pagamento (ambas cobrem formas de pagamento).
- [ ] E9 · Formato do header Developer-Id (obter-produto só diz "requer Developer-Id").
- [ ] E10 · Tamanho máximo do lote `contatos[]` (incluir-contato) e do payload do incluir-pedido.
- [ ] E11 · "Tamanho 3" de `saldo`/`saldoReservado` no obter-estoque (3 casas decimais?).
- [ ] E12 · `situacaoOcorrencia` e semântica de "ocorrência" no pesquisar-pedidos.

## F. Inventário (Etapa 0)

- [ ] F1 · Rate limits: doc v2 congelada não contém página de limites no escopo (nav lista `/api-v2/limites`, não baixada).
- [ ] F2 · Webhooks: existem na nav (`/api-v2/webhooks/*`), fora de escopo — relevantes para acompanhar pedido pós-criação.
- [ ] F3 · llms.txt oficial cobre apenas a **API v3** — nenhum dos 16 endpoints v2 alvo está no índice (Patch 2 — ver RELATORIO.md). Não há superfície agent-first para o v2 além dos renders .md por página.
- [ ] F4 · Spec OpenAI baixável para v2 não consta nas fontes congeladas (llms.txt anuncia specs v3: swagger-mintlify.json e openapi.json).

## G. Grafo (arestas a validar dinamicamente)

- [ ] G1 · 52/52 arestas com confidence < 1.0 pendentes de validação dinâmica (ver GRAFO.md). Blocos: 13 schema-match (0.85), 21 naming-heuristic (0.7), 18 doc-note (0.5).
- [ ] G2 · Constraint AtLeastOne do incluir-pedido (`item.id_produto` ⊕ `item.codigo`) é `inferred` de prosa ("Campos de código buscam registros existentes") — doc não a declara explicitamente.
- [ ] G3 · Aresta potencial para endpoint de depósitos (`id_deposito`) sem nó: nav v2 sem endpoint de depósitos.

**Auditoria adversarial: pendente externa** (dispara o orquestrador; este braço não se auto-audita além da estabilidade Patch 6 e da amostragem — ver RELATORIO.md).
