# Modelo — tiny.v2.produtos.obter

> Artefato ODG de endpoint isolado (spec v3.2). Fonte: `tests/tiny/fontes/obter-produto.md`. Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.produtos.obter
method: POST
path: https://api.tiny.com.br/api2/produto.obter.php
domain: produtos
source:
  kind: scrape
  ref: tests/tiny/fontes/obter-produto.md
summary: "Obtém os dados completos do produto pelo ID (variações, kit, embalagem, mapeamentos e-commerce)"
produces: [produto.id, produto.codigo, produto.nome, produto.preco, produto.unidade, produto.situacao, produto.variacoes[], produto.kit[], produto.mapeamentos[]]
consumes: [produto.id]
```

## Arestas

| de → para | tipo | campo | confidence | evidence |
|---|---|---|---|---|
| tiny.v2.produtos.pesquisar → tiny.v2.produtos.obter | consumes | `produto.id` → param `id` | 0.85 | schema-match: "id — Número de identificação do produto na Olist" (Parâmetros) |
| tiny.v2.produtos.obter → tiny.v2.produtos.obter | sequence (self) | `kit[].item.id_produto` → param `id` | 0.7 | naming-heuristic: "ID do produto no kit" — itens de kit são produtos |
| tiny.v2.produtos.obter → tiny.v2.produtos.obter | sequence (self) | `idProdutoPai` → param `id` | 0.7 | naming-heuristic: "ID do produto pai (quando tipoVariacao=\"V\")" |
| tiny.v2.produtos.obter → tiny.v2.contatos.obter | sequence | `id_fornecedor` → contato | 0.7 | naming-heuristic: "id_fornecedor — ID do fornecedor na Olist" — fornecedores são contatos (pesquisar-contatos cobre "fornecedores") |
| tiny.v2.produtos.obter → tiny.v2.pedidos.incluir | produces | `produto.codigo/nome/unidade/preco` → `item.*` | 0.7 | naming-heuristic + doc-note do incluir-pedido |
| tiny.v2.produtos.obter → tiny.v2.tabelas.tabelas-produto (stub external) | consumes | `origem`, `cod_lista_servicos` | 0.5 | doc-note: "Código conforme Tabela Origem" / "conforme Tabela Lista de Serviços"; existência: nav-v2.txt `/api-v2/tabelas/tabelas-produto` |

## Metadados por campo

### Request — documented

| campo | type | required | vocab | slot | match_role |
|---|---|---|---|---|---|
| token / formato | string | sim | [json] | informable | none |
| id | int | sim | free | informable | blocking-key |

### Response — documented (~60 campos; grupos; todos requestable)

- Identificação/preço: id, data_criacao, nome(120), codigo(30), unidade(3), preco, preco_promocional, preco_custo, preco_custo_medio.
- Fiscal: ncm(10), origem ("conforme Tabela Origem" → tabela externa), classe_ipi, valor_ipi_fixo, cod_lista_servicos, cest.
- Estoque/logística: localizacao, peso_liquido/bruto, estoque_minimo/maximo, unidade_por_caixa, embalagem (tipoEmbalagem [1,2,3], dimensões).
- Classificação: situacao [A, I] — **diverge** de pesquisar-produtos ([A,I,E]) → `divergencia-intra-fonte`; tipo [P, S]; classe_produto [S, K, V, F, M]; tipoVariacao [N, P, V]; marca; garantia.
- Estruturas: variacoes[] (quando P) com grade chave-valor ("chave=tipo de variação, valor=valor" — nota); idProdutoPai (quando V); kit[] (quando K) com item.{id_produto, quantidade}; categoria (árvore com separador ">>" — nota); anexos[]; imagens_externas[].
- SEO: seo_title, seo_keywords, seo_description, link_video, slug.
- mapeamentos[] (e-commerce): **"retornados apenas com Developer-Id válido no header"** (nota) — requisito de auth adicional.
- sob_encomenda [S,N] (obrigatório), dias_preparacao.

## Metadados de endpoint

```yaml
semantics:
  when_to_use: "Ler cadastro completo do produto (preço, unidade, variações) para montar item de pedido ou validar GTIN/NCM."
  when_not_to_use: "Para saldo de estoque — usar tiny.v2.produtos.obter-estoque (obter não retorna saldo)."
  side_effects: []
risk: read
idempotent: true   # inferred: consulta
auth: "token estático por request (form-encoded); header Developer-Id para mapeamentos (documented)"
errors:
  - {status: "codigo_erro=2", condition: "token invalido", action: "corrigir token", evidence: "Erro - Token inválido"}
  - {status: "codigo_erro=32", condition: "\"Produto não localizado\"", action: "resolver id via tiny.v2.produtos.pesquisar", evidence: "Erro - Produto não localizado"}
constraints: []   # 1 param de negócio
examples:
  - "curl; Sucesso - Produto com variações (grade Tamanho/Cor); Erros (reais da fonte)"
```

## Lacunas locais

- [ ] Divergência de vocab `situacao` vs pesquisar-produtos → `divergencia-intra-fonte`.
- [ ] "Tabela Origem" e "Tabela Lista de Serviços" referenciadas sem valores → tabelas externas (stub tabelas-produto); schema não verificado → `tabela-indocumentada` potencial.
- [ ] Formato exato do header Developer-Id não documentado nesta página.
