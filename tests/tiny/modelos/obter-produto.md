# Modelo — obter-produto

> Artefato de endpoint isolado com estrutura ODG embutida (spec v3.2).
> Fonte congelada: `fontes/obter-produto.html` + `fontes/obter-produto.md` (render oficial).
> Auditoria adversarial: **pendente externa**.

## Nó

```yaml
id: tiny.v2.produtos.obter
method: POST
path: https://api.tiny.com.br/api2/produto.obter.php
domain: produtos
source: { kind: scrape, ref: fontes/obter-produto.md }
summary: "Obtém dados completos de um produto pelo ID interno (inclui variações, kit, grade, mapeamentos e-commerce)."
produces: [produto.id, produto.codigo, produto.gtin, produto.preco, produto.id_fornecedor, produto.idProdutoPai, produto.variacoes[].variacao.id]
consumes: [produto.id]
```

## Parâmetros (request)

| campo | type | required | vocab | slot | match_role | provenance | evidence |
|---|---|---|---|---|---|---|---|
| token / formato | string | sim | — / [json] | auth/data | — | documented | tabela Parâmetros |
| id | int | sim | free | informable | blocking-key | documented | "Número de identificação do produto na Olist" (tabela Parâmetros) |

## Campos (response)

Proveniência por tabela: documented — tabela Retorno + 4 notas. Todos slot `requestable`.

- Raiz padrão (status_processamento, status, codigo_erro/erros[] condicional, retorno.produto condicional "presente se status=\"OK\"").
- **Identificação/preço:** id, data_criacao, nome, codigo, unidade, preco, preco_promocional, preco_custo, preco_custo_medio.
- **Fiscal:** ncm, origem ("conforme Tabela Origem" → L-GLOBAL-2), cest, classe_ipi, valor_ipi_fixo, cod_lista_servicos ("conforme Tabela Lista de Serviços" → L-GLOBAL-2).
- **Logística:** gtin, gtin_embalagem, localizacao, peso_liquido/bruto, estoque_minimo/maximo, unidade_por_caixa, tipoEmbalagem (enum [1,2,3]), dimensões da embalagem (4).
- **Fornecedor:** id_fornecedor (int → recurso contato/fornecedor), codigo_fornecedor, codigo_pelo_fornecedor.
- **Classificação:** situacao (enum [A, I] — sem "E" aqui, diverge da pesquisa → L-OBPR-1), tipo (enum [P, S]), tipoVariacao (obrigatório, enum [N, P, V]), classe_produto (obrigatório, enum [S, K, V, F, M]), marca, categoria (árvore com separador ">>" — nota da fonte), garantia.
- **Estruturas:** variacoes[].variacao.{id, codigo, preco, grade[]} (quando tipoVariacao="P"); idProdutoPai (quando "V"); grade[] ("chave=tipo de variação, valor=valor da variação" — nota); kit[].item.{id_produto, quantidade} (quando classe_produto="K"); sob_encomenda (obrigatório, enum [S,N]); dias_preparacao.
- **Mídia/SEO:** anexos[].anexo (URL), imagens_externas[].imagem_externa.url, seo_*, link_video, slug.
- **Mapeamentos e-commerce:** mapeamentos[].mapeamento.{idEcommerce, skuMapeamento, idMapeamento, preco, preco_promocional} — **"retornados apenas com Developer-Id válido no header"** (nota da fonte → auth estendida).

## Metadados do endpoint

```yaml
semantics:
  when_to_use: "Validar produto antes de compor item do pedido (preço, unidade, variação, situação); escolher variação específica (tipoVariacao=P exige id da variação, não do pai)."
  when_not_to_use: "Saldo de estoque (produto.obter.estoque.php); busca por nome/código (produtos.pesquisa.php)."
  side_effects: []  # nenhum documentado
risk: read
idempotent: true      # inferred
auth: "token estático form-encoded; bloco mapeamentos exige header Developer-Id adicional" — documented: '"Mapeamentos são retornados apenas com Developer-Id válido no header" (nota)'
errors:
  - status: "codigo_erro = 2 (status_processamento 1)"
    condition: "token inválido"
    action: "corrigir credencial"
    evidence: '"token invalido" (Exemplos de retorno > Erro - Token inválido)'
  - status: "codigo_erro = 32 (status_processamento 2)"
    condition: "produto não localizado"
    action: "re-resolver id via produtos.pesquisa.php"
    evidence: '"Produto não localizado" (Exemplos de retorno > Erro - Produto não localizado)'
constraints: []  # único parâmetro de negócio; condicionalidades internas do retorno documentadas (variacoes/kit por tipo)
examples:
  - ref: "Exemplo de chamada (curl); retorno Sucesso (produto pai com 2 variações) + 2 erros" — reais da fonte
```

## Arestas

| from | to | type | field | confidence | evidence.kind | evidence |
|---|---|---|---|---|---|---|
| tiny.v2.produtos.pesquisar | tiny.v2.produtos.obter | consumes | produto.id | 0.85 | schema-match | (registrada na pesquisa) |
| tiny.v2.produtos.obter | tiny.v2.produtos.obter-estoque | produces | produto.id | 0.85 | schema-match | mesmo `id` int |
| tiny.v2.produtos.obter | tiny.v2.pedidos.incluir | produces | produto.id / codigo / unidade / preco | 0.7 | naming-heuristic | campos do `item` no payload de pedido |
| tiny.v2.produtos.obter | tiny.v2.contatos.obter | produces | contato.id | 0.7 | naming-heuristic | `id_fornecedor` — fornecedor é contato (pesquisar-contatos cobre "fornecedores") |
| tiny.v2.produtos.obter | tiny.v2.produtos.obter | produces (auto) | produto.id | 0.7 | naming-heuristic | `idProdutoPai`, `variacoes[].variacao.id`, `kit[].item.id_produto` referenciam produtos |

## Lacunas

- **L-OBPR-1** — `situacao` no retorno enum [A,I] vs pesquisa [A,I,E]: excluído não é retornável por obter?
- **L-OBPR-2** — preço retornado é da lista padrão? (pesquisa permite idListaPreco; obter não tem o parâmetro).
- **L-OBPR-3** — header `Developer-Id`: formato/obtenção não documentados nesta página.

## QA (v3.2)

- Endpoint de leitura — metadados preenchidos; erros com âncora.
- Estabilidade de prosa: 4 notas re-extraídas 3× — estáveis.
- Auditoria adversarial: **pendente externa**.
